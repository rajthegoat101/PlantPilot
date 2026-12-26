
from machine import ADC, Pin
from time import sleep

# Soil moisture sensor
soil = ADC(Pin(26))

# Water pump relay
relay = Pin(22, Pin.OUT)
relay.value(0)

# Settings
MOISTURE_THRESHOLD = 18500
WATERING_TIME = 3
COOLDOWN_TIME = 30

print("PlantPilot Automatic Watering System")
print("--------------------------------------")

while True:

    reading = soil.read_u16()

    print("Soil Moisture:", reading)

    if reading < MOISTURE_THRESHOLD:

        print("Soil is dry. Watering plant!")

        relay.value(1)
        sleep(WATERING_TIME)

        relay.value(0)

        print("Watering complete.")
        print("Waiting before next check...")

        sleep(COOLDOWN_TIME)

    else:

        relay.value(0)
        print("Soil moisture is sufficient.")

    sleep(2)
