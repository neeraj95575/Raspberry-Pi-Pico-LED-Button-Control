from machine import Pin
import time

# Define LEDs
led_green = Pin(13, Pin.OUT)   
led_yellow = Pin(14, Pin.OUT)
led_red = Pin(15, Pin.OUT)

# Define buttons with internal pull-ups
btn_red = Pin(10, Pin.IN, Pin.PULL_UP)      # button for red LED
btn_yellow = Pin(11, Pin.IN, Pin.PULL_UP)   # button for yellow LED
btn_green = Pin(12, Pin.IN, Pin.PULL_UP)    # button for green LED

while True:
    # Red LED control
    if btn_red.value() == 0:  # button pressed (LOW)
        led_red.value(1)
        print("RED LED ON")
    else:
        led_red.value(0)

    # Yellow LED control
    if btn_yellow.value() == 0:
        led_yellow.value(1)
        print("YELLOW LED ON")
    else:
        led_yellow.value(0)

    # Green LED control
    if btn_green.value() == 0:
        led_green.value(1)
        print("GREEN LED ON")
    else:
        led_green.value(0)

    time.sleep(0.01)  # small delay for debounce
