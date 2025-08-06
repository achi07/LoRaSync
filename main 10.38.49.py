from network import LoRa
import binascii
import struct
import datetime
import machine
from machine import Pin

lora = LoRa(mode=LoRa.LORAWAN, device_class=LoRa.CLASS_C, region=LoRa.EU868)

dev_addr = struct.unpack(">l", binascii.unhexlify('26011766'))[0]
nwk_swkey = binascii.unhexlify('75AF3E7F87C935319541BF66AD3AEC42')
app_swkey = binascii.unhexlify('B479B0C0F4C95B29111BCA393EE9CA08')

lora.join(activation=LoRa.ABP, auth=(dev_addr, nwk_swkey, app_swkey))

import socket
import time
import pycom

pycom.heartbeat(False)

def binaryToDecimal(binary):

    binary1 = binary
    decimal, i, n = 0, 0, 0
    while(binary != 0):
        dec = binary % 10
        decimal = decimal + dec * pow(2, i)
        binary = binary//10
        i += 1
    return decimal

while True:
    p_out = Pin('P9', mode=Pin.OUT)
    p_out.value(1) 
    #Interrupts
    s = socket.socket(socket.AF_LORA, socket.SOCK_RAW)
    s.setsockopt(socket.SOL_LORA, socket.SO_DR, 5)
    s.setblocking(False)
    s.send(bytes([1, 2, 3]))
    s.settimeout(60.0)
    pycom.rgbled(0x00000f)
    try:
       rx_pkt = s.recv(128)
       #Received packet format is in Hex 
       bin = binascii.hexlify(rx_pkt).decode('utf-8')
       e = binaryToDecimal(int(bin))
       #The date time library used to fill the time information 
       readable = datetime.datetime.fromtimestamp(e)
       #print(readable)
       value = str(readable)
       y = int(value[:4])
       m = int(value[5:7])
       d = int(value[8:10])
       hh = int(value[11:13])
       mm = int(value[14:16])
       ss = int(value[17:19])
       weekday = 0
       jday = 0
       rtc = machine.RTC()
       rtc.init((y, m, d, hh, mm, ss, weekday,jday))
       p_out = Pin('P9', mode=Pin.OUT)
       p_out.value(0)
       pycom.rgbled(0x7f7f00)
       time.sleep(60)
       print(p_out.value())
       file_path = '/flash/log'
       try:
           os.listdir('/flash/log')
           print('/flash/log file already exists.')
       except OSError:
           print('/flash/log file does not exist. Creating it ...')
           os.mkdir('/flash/log')
       name = '/DowlinkTime.log'
       with open(file_path + name, 'a') as f:
           f.write("RTC Time Now - {}\n".format(rtc.now()))
       with open(file_path + name, 'r') as f:
           print(f.readall())
    except socket.timeout:
      rtc = machine.RTC()
      file_path = '/flash/log'
      try:
          os.listdir('/flash/log')
          print('/flash/log file already exists.')
      except OSError:
          print('/flash/log file does not exist. Creating it ...')
          os.mkdir('/flash/log')
      name_t = '/Time_aftersetup.log'
      with open(file_path + name_t, 'a') as f:
          f.write("RTC Time Now - {}\n".format(rtc.now()))
      with open(file_path + name_t, 'r') as f:
          print(f.readall())
      print('Waiting to send new packet')
