# Copyright (C) 2026 Olivér Pirger
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of version 3 of the GNU General Public License as published
# by the Free Software Foundation.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
# FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License along with this program.
# If not, see <https://www.gnu.org/licenses/>.

from adafruit_motor import servo
import adafruit_pca9685
import board
import busio

i2c = busio.I2C(board.GP5, board.GP4, frequency=400000)
pca9685 = adafruit_pca9685.PCA9685(i2c)

# settings for Tower Pro MG90S micro servo
pca9685.frequency = 50
servo0 = servo.Servo(pca9685.channels[0], actuation_range=180, min_pulse=475, max_pulse=2550) # type: ignore
servo1 = servo.Servo(pca9685.channels[1], actuation_range=180, min_pulse=475, max_pulse=2550) # type: ignore

servo0.angle = 0
servo1.angle = 0

