
from __future__ import print_function

import os
if os.name == "nt": # for Windows
	import colorama
	colorama.init()

HEADER = '\033[95m'
OKBLUE = '\033[94m'
OKGREEN = '\033[92m'
WARNING = '\033[93m'
FAIL = '\033[91m'
ENDC = '\033[0m'
BOLD = '\033[1m'
UNDERLINE = '\033[4m'

def printColor(msg, style):
	print(getColoredString(msg, style))

def getColoredString(msg, style):
	return style + msg + ENDC
