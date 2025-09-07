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

# LED states
state_red = 0
state_yellow = 0
state_green = 0

while True:
    # Red LED toggle
    if btn_red.value() == 0:   # button pressed
        state_red ^= 1         # flip state
        led_red.value(state_red)
        print("RED LED", "ON" if state_red else "OFF")
        time.sleep(0.3)        # debounce delay

    # Yellow LED toggle
    if btn_yellow.value() == 0:
        state_yellow ^= 1
        led_yellow.value(state_yellow)
        print("YELLOW LED", "ON" if state_yellow else "OFF")
        time.sleep(0.3)

    # Green LED toggle
    if btn_green.value() == 0:
        state_green ^= 1
        led_green.value(state_green)
        print("GREEN LED", "ON" if state_green else "OFF")
        time.sleep(0.3)

