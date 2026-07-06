from machine import Pin,I2C
from time import sleep
from lcd_api import LcdApi
from i2c_lcd import I2cLcd

i2c=I2C(0,sda=21,scl=22,freq=10000)
lcd=I2cLcd(i2c,0x27,2, 16)

lcd.putstr("KRISHTEC")
