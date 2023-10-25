
from . import terminal_colors as tc

class Device:

	def __init__(self):
		self.commands = []
		self.name = None
	
	def isOnline(self):
		raise NotImplementedError
	
	def getName(self):
		return self.name
	
	# deprecated
	def getStatusMessage(self):
		if self.name == None:
			raise NotImplementedError
			
		status = self.getName() + "\n"
		status += "Status:\t"
		if self.isOnline():
			status += tc.getColoredString("Connected", tc.OKGREEN)
		else:
			status += tc.getColoredString("Disconnected", tc.FAIL)
		return status
		
	def getStatus(self):
		if self.name == None:
			raise NotImplementedError
			
		headers = []
		values = []
		
		headers.append("Status")
		if self.isOnline():
			online = tc.getColoredString("Connected", tc.OKGREEN)
		else:
			online = tc.getColoredString("Disconnected", tc.FAIL)
		values.append(online)
			
		return headers, values
	
	def getCommands(self):
		return self.commands
	
	def connect(self):
		raise NotImplementedError
	
	def disconnect(self):
		raise NotImplementedError

