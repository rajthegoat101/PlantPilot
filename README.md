# PlantPilot 🌱
### Automated Plant Watering System

## Overview
PlantPilot is an automated plant watering system designed to monitor soil moisture and activate a water pump when the soil becomes too dry.

The system uses a Raspberry Pi Pico 2 W programmed with MicroPython. A soil moisture sensor collects readings from the soil, and the Pico processes those readings to determine whether watering is needed. When the moisture reading falls below a set threshold, the Pico activates a relay that controls a separate-powered water pump.

The goal of this project is to develop a practical embedded system that combines hardware, programming, and sensor-based automation.

## Project Goals
- Monitor soil moisture using an analog sensor.
- Process sensor readings using a Raspberry Pi Pico 2 W.
- Automatically activate a water pump when the soil is below a set moisture threshold.
- Control the pump through a relay rather than powering it directly from a GPIO pin.
- Explore future improvements such as an LCD status display and a connected PlantPilot application.

## Hardware Components
- Raspberry Pi Pico 2 W
- Analog soil moisture sensor
- Single-channel relay module
- Mini DC water pump
- Two AA batteries and battery holder
- Breadboard and jumper wires
- Water tubing
- Plant and soil

## Software
- MicroPython
- Thonny IDE
- Raspberry Pi Pico 2 W

## How It Works
1. The soil moisture sensor measures the soil and sends an analog signal to the Pico.
2. The Pico reads the sensor value.
3. The program compares the reading against a predefined moisture threshold.
4. If the reading indicates dry soil, the Pico activates the relay.
5. The relay switches on the separately powered water pump.
6. The pump runs for a set duration before switching off.
7. The system waits before checking the soil again.

## Current Development Status

**Completed**
- Soil moisture sensor connected and tested.
- Analog readings successfully collected using MicroPython.
- Relay module connected and tested.
- Water pump successfully activated through the relay.
- Automatic watering program implemented and tested.

**In Progress**
- Improving soil moisture calibration.
- Adding an LCD display for system status.
- Refining watering intervals and reliability.

## Future Improvements
- Add an LCD display showing soil moisture and pump status.
- Improve sensor calibration using dry and wet soil measurements.
- Develop a mobile application concept that allows users to monitor their plant's moisture status.
- Add additional safeguards to improve watering reliability.

## Project Motivation
I developed PlantPilot to gain hands-on experience with embedded systems, electronics, and programming. This project has allowed me to apply engineering concepts to a practical problem while learning how hardware and software work together in an automated system.

---

**Project:** PlantPilot  
**Platform:** Raspberry Pi Pico 2 W  
**Programming Language:** MicroPython  
**Status:** Prototype development
:::
