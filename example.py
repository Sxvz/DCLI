# example code

from dcli.dcli import DCLI
from dcli.dummy_device import DummyDevice

print()

cli = DCLI()

# Add devices
# Dummies
dd1 = DummyDevice("1")
dd2 = DummyDevice("2")
cli.addDevice(dd1)
cli.addDevice(dd2)

cli.run()
