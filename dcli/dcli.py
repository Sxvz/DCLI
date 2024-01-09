
import os
import sys
if os.name == "posix":
	import readline # command history
import traceback
import itertools
	
from serial.tools import list_ports

from . import terminal_colors as tc
from . import utils as ut

from .command import Command

class DCLI:
	VERSION_MAJOR = 3
	VERSION_MINOR = 1
	VERSION = str(VERSION_MAJOR) + "." + str(VERSION_MINOR)

	def __init__(self, args=[]):
		self.args = args
		self.devices = {}
		self.commands = {}

		helpCommand = Command("help", self, self.showHelp, "Show help.")
		listCommandsCommand = Command("commands", self, self.showCommandList, "Show available commands.")
		exitCommand = Command("exit", self, self.disconnectDevices, "Disconnect all devices and close the program.")
		statusCommand = Command("status", self, self.status, "Show device statuses. Use 'status full' or 'status <device_name>' for more info.")
		connectCommand = Command("connect", self, self.connectDevice, "Connect a device with 'connect <device_name>'.")
		disconnectCommand = Command("disconnect", self, self.disconnectDevice, "Disconnect a device with 'disconnect <device_name>'.")
		serialListCommand = Command("ports", self, self.listSerialDevices, "Show a list of available serial ports.")
		loadCommand = Command("load", self, self.runCommandsFromFile, "Run commands from a file. One command per line.")

		self.addCommand(helpCommand)
		self.addCommand(listCommandsCommand)
		self.addCommand(exitCommand)
		self.addCommand(statusCommand)
		self.addCommand(connectCommand)
		self.addCommand(disconnectCommand)
		self.addCommand(serialListCommand)
		self.addCommand(loadCommand)

	def run(self):
		self.blurb()
		print()
		self.connectDevices()
		print()
		self.status()
		print()
		self.showHelp()
		print()

		while True:
			command = input("> ")
			if command == "exit":
				self.disconnectDevices()
				break
			else:
				self.handleCommand(command)
			print()
		print()

	def handleCommand(self, command):
		try:
			parts = command.split()
			cid = parts[0]
			params = parts[1:]
			try:
				command = self.commands[cid]
			except KeyError:
				print("Invalid command")
				return
			response = command.call(params)
			if response != None:
				print(response)
		except:
			traceback.print_exc()

	def blurb(self):
		print("DCLI - Version: " + self.VERSION)

	def status(self, *params):
		if len(self.devices) == 0:
			print("No connected devices")
		else:
			print("Status:")
			devices = list(self.devices.values())
			devices.sort(key=lambda e: e.getName())
			if len(params) == 0:
				for device in devices:
					msg = "["
					if device.isOnline():
						msg += " " + tc.getColoredString("OK", tc.OKGREEN) + " "
					else:
						msg += tc.getColoredString("FAIL", tc.FAIL)
					msg += "] " + device.getName()
					print(msg)
			if len(params) >= 1:
				if params[0] == "full":
					pass
				else:
					try:
						name = params[0]
						devices = [self.devices[name]]
					except KeyError:
						print("\nNo device with name: '" + str(name) + "'")
						return
				# deprecated
				#for device in devices:
				#	print()
				#	print(device.getStatusMessage())
				
				# collect statuses
				deviceNames = []
				statusHeaders = []
				statusValues = []
				for device in devices:
					deviceNames.append(device.getName())
					headers, values = device.getStatus()
					statusHeaders.append(headers)
					statusValues.append(values)
					
				# format and print
				allHeaders = list(itertools.chain.from_iterable(statusHeaders))
				maxLen = ut.getLongestStringLength(allHeaders)
				statusString = "\n"
				for i in range(len(deviceNames)):
					statusString += deviceNames[i] + "\n"
					headers = statusHeaders[i]
					values = statusValues[i]
					for j in range(len(headers)):
						statusString += headers[j] + ":\t" + str(values[j]) + "\n"
					statusString += "\n"
				print(statusString.rstrip().expandtabs(maxLen+2))

	def showHelp(self):
		print("Show all commands with 'commands'.")
		print("Disconnect all devices and close the program with 'exit'.")
		print("Arguments can be given after a command separated by whitespace.")
		print("Example: 'command [arg1] [arg2] ...'")

	def showCommandList(self):
		w = ut.getTerminalWidth()
		commands = list(self.commands.values())
		commands.sort(key=lambda e: e.cid)
		maxLen = ut.getLongestStringLength(self.commands.keys()) # get length of the longest cid
		for command in commands:
			s = str(command).expandtabs(maxLen+1)
			words = s.split(" ")
			out = ""
			for word in words:
				if len(out + word) + 1 > w:
					print(out)
					out = "\t".expandtabs(maxLen+3)
				elif out != "":
					out += " "
				out += word
			print(out)

	def addDevice(self, device):
		self.devices[device.getName()] = device
		for command in device.getCommands():
			self.addCommand(command)

	def addCommand(self, command):
		if command.cid in self.commands:
			print("Overwrote command: " + command.cid)
		self.commands[command.cid] = command

	def connectDevices(self):
		print("Connecting devices...")
		for device in self.devices.values():
			r = device.connect()
			if r != None:
				print(r)
		print("Done")

	def disconnectDevices(self):
		print("Disconnecting devices...")
		devices = self.devices.values()
		#devices.sort()
		for device in devices:
			print(device.getName(), end=" ")
			sys.stdout.flush()
			device.disconnect()
			tc.printColor("disconnected", tc.OKBLUE)
		print("Done")

	def connectDevice(self, name):
		try:
			device = self.devices[name]
		except KeyError:
			print("No device with name: '" + str(name) + "'")
			return
		device.connect()
		self.status((name))
		#print(device.getStatusMessage())

	def disconnectDevice(self, name):
		try:
			device = self.devices[name]
		except KeyError:
			print("No device with name: '" + str(name) + "'")
			return
		device.disconnect()
		self.status((name))
		#print(device.getStatusMessage())

	def listSerialDevices(self):
		ports = list_ports.comports()
		if len(ports) == 0:
			print("No available serial ports")
		else:
			for port in ports:
				print(port)

	def runCommandsFromFile(self, path):
		try:
			fil = open(path, "r")
			lines = fil.readlines()
			for line in lines:
				line = line.rstrip()
				print("Running '%s'" % line)
				self.handleCommand(line)
				print()
		except Exception as e:
			print("Error running commands from a file")
			print(e)
