# PlantPilot — Hardware Components

## 1. Microcontroller
**Raspberry Pi Pico 2 W**

The Raspberry Pi Pico 2 W serves as the main controller for PlantPilot. It reads sensor data, processes moisture readings, and controls the water pump through a relay module.

## 2. Soil Moisture Sensor
**Analog Soil Moisture Sensor**

The soil moisture sensor measures changes in soil moisture and sends an analog signal to the Pico.

- Signal (S): GP26
- VCC: 3.3V OUT
- GND: Ground

The Pico reads the sensor through its analog-to-digital converter (ADC).

## 3. Relay Module
**Single-Channel Relay Module**

The relay acts as an electrically controlled switch for the water pump.

- Signal (S): GP22
- Power (+): Pico VBUS
- Ground (-): Pico GND

The relay allows the Pico to control a separately powered pump without powering the pump directly through a GPIO pin.

## 4. Water Pump
**Mini DC Submersible Water Pump**

The pump moves water through tubing and delivers it to the plant.

The pump receives power from a separate battery supply consisting of two AA batteries. Its power circuit is switched through the relay.

## 5. Power and Connections
- Raspberry Pi Pico 2 W powered through USB during development.
- Relay powered through the Pico's VBUS connection.
- Water pump powered separately through the AA battery holder.
- Breadboard and jumper wires used for circuit connections.

## 6. Current Hardware Status
The soil moisture sensor, relay, and pump have each been tested. The automatic watering program has also been tested with the assembled prototype.

**Note:** The LCD display is a planned addition and is not yet part of the verified working system.
