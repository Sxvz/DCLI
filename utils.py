
import os

def getLongestStringLength(stringList):
	return len(max(stringList, key=len))
	
def enforceType(obj, kind):
	if not isinstance(obj, kind):
		raise TypeError(str(obj) + " is not an instance of " + str(kind))
		
def enforceSubclass(obj, kind):
	if not issubclass(obj.__class__, kind):
		raise TypeError(str(obj) + " does not inherit " + str(kind))
		
def askForConfirmation(msg):
	ans = raw_input(msg + " (y/n) ").lower()
	if ans == "y":
		return True
	return False

def getTerminalWidth():
	if os.name == "posix":
		_, terminalWidth = os.popen('stty size', 'r').read().split()
	else:
		terminalWidth = 80
	return int(terminalWidth)
