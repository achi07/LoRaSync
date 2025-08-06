import math
import time
import utime
from L76micropyGPS import L76micropyGPS
from micropyGPS import MicropyGPS
from pytrack import Pytrack
from machine import Pin
#from datetime import datetime
import gc
import pycom

#
# You will need the following lines
# The print statements can be removed - they are just here to debug
#

# enable GC
gc.enable()

#print("Free Mem: {}".format(gc.mem_free()))

# Start GPS, you need this line
py = Pytrack()

#print("Free Mem post pytrack instantiation: {}".format(gc.mem_free()))

# Start a microGPS object, you need this line
my_gps = MicropyGPS(location_formatting='dd')

#print("Free Mem post my_gps instantiation: {}".format(gc.mem_free()))

# Start the L76micropyGPS object, you need this line
L76micropyGPS = L76micropyGPS(my_gps, py)

# Start the thread, you need this line
gpsThread = L76micropyGPS.startGPSThread()

pycom.heartbeat(False)
#print("startGPSThread thread id is: {}".format(gpsThread))

#
# Do what you like now, examples below
# at some point you should want to read GPS/GNS data
# you need none of these lines, but I would assume
# at least one line doing something with my_gps object ...
#

#start rtc
rtc = machine.RTC()
#print("Free Mem post rtc instantiation: {}".format(gc.mem_free()))
start = utime.ticks_ms()
#print("RTC time : {}".format(rtc.now()))
#print('Aquiring GPS signal ', end='')
#try to get gps date to config rtc


# Just and example while thread to spit out
# GPS/GNS data to the console/uart
#
while (True):

    #print(p_out())
    #print("ok")
    pycom.rgbled(0x7f00ff)

    tStart = utime.ticks_ms()           # start cycle uptime

    latitude = my_gps.latitude[0]
    longitude = my_gps.longitude[0]
    altitude = my_gps.altitude
    #print ("Latitude = ", latitude)
    #print ("Longitude = ", longitude)
    #print ("Altitude = ", altitude)
    tmFix = my_gps.time_since_fix()
    print ("time since last fix: ", tmFix)
    time.sleep(1)
    # continue loop until fix
    p_out = Pin('P9', mode=Pin.OUT)
    p_out.value(0)
    print(p_out.value())

    OkCoord = True                      # int flag for gps position ok
    if tmFix <= 0:
        OkCoord = False
        continue


    #if (OkCoord):
    #    led.setLED('yellow')
    #print("my_gps.parsed_sentences: {}".format(my_gps.parsed_sentences))
    #print("my_gps.satellites_in_use: {}".format(my_gps.satellites_in_use))
    #print("my_gps.date: {}".format(my_gps.date))
    #print("my_gps.timestamp main: {}".format(my_gps.timestamp))
    datestamp = my_gps.date
    (day, month, year) = datestamp
    if year == 0 :
        year = '202' + str(year)
    elif year == 20:
        year = '20' + str(year)
    else:
        year = str(year)
    if month == 0:
        month = str(month) + '1'
    else:
        str(month)
    if day == 0:
        day = str(day) + '1'
    else:
        str(day)
    time_gps = my_gps.timestamp
    (hours, minutes, microseconds) = time_gps
    second = int(microseconds)
    #print(second)
    year_rtc = int(year)
    month_rtc = int(month)
    day_rtc = int(day)
    hours_rtc = int(hours)
    minutes_rtc = int(minutes)
    rtc.init((year_rtc, month_rtc, day_rtc, hours_rtc, minutes_rtc, second, 0, 0))
    print(rtc.now())
    p_out = Pin('P9', mode=Pin.OUT)
    p_out.value(1)
    print(p_out())
    pycom.rgbled(0x007f00)
    #print(p_out())

#rtc.init(y, m, d, 0, 0, 0)

#        print("Sending GPS position via LoRa")
#        s = socket.socket(socket.AF_LORA, socket.SOCK_RAW)
#        s.setsockopt(socket.SOL_LORA, socket.SO_DR, 5)
#        s.setblocking(False)
#        s.send(ttnData)                 # send data to TTN
#        s.settimeout(3.0) # configure a timeout value of 3 seconds
#        try:
#           rx_pkt = s.recv(64)   # get the packet received (if any)
#           print(rx_pkt)
#        except socket.timeout:
#          print('No packet received')
#        led.setLED('green')         # green: msg sent to TTN. OK

    # led lamp delay
    time.sleep(30)                   # delay 1 second
                   # led off

    tEnd = utime.ticks_ms()         # end cycle uptime
    #msecSleep = DelayLoopLogger - (tEnd - tStart)
    #print("start sleep ...{}msec".format(msecSleep))
    #if msecSleep <= 0:
    #    msecSleep = 500             # 500msec min sleep time

    # sleep
    # machine.deepsleep(msecSleep)  # go to deepsleep.
    #utime.sleep_ms(msecSleep)

# switch off heartbeat LED
#pycom.heartbeat(False)
#print('Going to kipp 2 secs in 1 sec')
#time.sleep(1)
#py.setup_sleep(2)
#py.go_to_sleep(gps=True)
