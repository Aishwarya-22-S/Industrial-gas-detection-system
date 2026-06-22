from machine import Pin
import time

mq2 = Pin(16, Pin.IN)
led  = Pin(15, Pin.OUT)

while True:
    gas = mq2.value()
    if gas == 1:
        print("Gas Detected!")
        for _ in range(5):
            led.value(1)
            time.sleep(0.2)
            led.value(0)
            time.sleep(0.2)
    else:
        print("Air is Safe")
        led.value(0)
    time.sleep(1)
