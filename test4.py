from PIL import Image
from xled_plus.effect_base import Effect
from xled_plus.ledcolor import image_to_led_rgb
from xled_plus.highcontrol import HighControlInterface
from xled.discover import discover
import sys

from xled_plus.xled_picture import *

file = "C:\\Users\\Zane\\Desktop\\Random\\Rocket_pfp.png"
discovered_device = discover()


ctr = HighControlInterface("192.168.137.47", discovered_device.hw_address)
image = PictureEffect(ctr, file).launch_movie()
# import serial
#
# serial_port = 'COM6'  # Update with your serial port name
# baud_rate = 9600  # Must match the Arduino's baud rate
# ser = serial.Serial(serial_port, baud_rate, timeout=1)
#
# try:
#     while True:
#         line = ser.readline()  # Read a line from the serial port
#         decoded_line = line.decode('utf-8').strip()  # Convert bytes to string
#         if decoded_line != "":
#             print(decoded_line)  # Print the received data
# except KeyboardInterrupt:
#     print("Serial reading stopped.")