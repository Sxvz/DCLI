
import terminal_colors as tc

from device import Device
from command import Command

class DummyDevice(Device):

	def __init__(self, name):
		Device.__init__(self)
		self.name = name
		self.online = False
	
	def isOnline(self):
		return self.online
	
	def getName(self):
		return __name__ + "_" + self.name
	
	def connect(self):
		self.online = True
	
	def disconnect(self):
		self.online = False

