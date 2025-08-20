import xled

# Discover Twinkly lights on the network
discovered_device = xled.discover.discover()

# Print the IDs of all discovered devices
print(discovered_device)

# Select the first discovered device (you can adjust this if you have multiple devices)
if discovered_device:
    # Create the high control interface for the discovered device
    control1 = xled.HighControlInterface("192.168.137.47", discovered_device.hw_address)
    # control2 = xled.HighControlInterface("192.168.254.197", discovered_device.hw_address)

    # modes: movie (on), off
    mode = "movie"

    # Set the mode to movie
    control1.set_mode(mode)
    # control2.set_mode(mode)

    print("Light squares mode set to " + mode)
else:
    print("No Twinkly devices found on the network.")
