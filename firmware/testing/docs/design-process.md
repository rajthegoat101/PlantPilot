# PlantPilot — Engineering Design Process

## 1. Identifying the Problem

Plants require consistent watering, but manually checking soil moisture can be inconvenient and inconsistent.

I wanted to develop a system that could monitor soil conditions and automatically provide water when needed.

The goal was to create a functional prototype using a microcontroller, a moisture sensor, and a water pump.

## 2. Initial Design

I selected the Raspberry Pi Pico 2 W as the main controller because it supports MicroPython and provides analog input capabilities.

The initial design consisted of four main parts:

- A soil moisture sensor to collect information about soil conditions.
- A Raspberry Pi Pico 2 W to process sensor readings.
- A relay module to control the pump.
- A separately powered water pump to deliver water.

## 3. Hardware Development

I assembled the circuit using a breadboard and jumper wires.

One important design decision was to power the water pump separately rather than directly from the Pico. The relay acts as a switch between the pump's power supply and the pump itself.

I tested the sensor and relay independently before combining them into the automatic watering system.

## 4. Programming and Implementation

I used MicroPython in the Thonny IDE to develop the system.

The program reads the analog soil moisture sensor through the Pico's ADC and compares the reading against a predefined threshold.

When the reading falls below the threshold, the Pico activates the relay, allowing the pump to operate for a specified duration.

The program then waits before checking the soil again.

## 5. Challenges and Problem-Solving

### Understanding Sensor Readings

One challenge was understanding how the soil moisture sensor responded under different conditions.

I experimented with the sensor in air, when touching its probes, and in soil with different moisture levels.

This demonstrated the importance of testing sensor behavior rather than assuming that a particular reading represents a specific moisture level.

### Controlling the Water Pump

Another challenge was controlling the pump without powering it directly through the Pico.

I used a relay module and a separate battery supply to switch the pump's power circuit.

I first tested the relay independently and then connected it to the pump.

### Integrating Hardware and Software

After testing the individual components, I combined the sensor readings and relay control into one program.

This allowed the system to make watering decisions based on sensor input rather than relying on manual activation.

## 6. Current Limitations

The current prototype successfully demonstrates automatic watering, but several improvements are still needed.

- The moisture threshold requires more consistent calibration.
- The system needs additional safeguards against repeated watering.
- Longer-term reliability testing has not yet been completed.
- An LCD display has been identified as a potential addition but is not yet integrated.

## 7. Future Development

Future development will focus on improving the system's reliability and functionality.

Planned improvements include:

- Calibrating the moisture sensor using controlled dry and wet soil conditions.
- Adding safeguards for pump operation.
- Integrating an LCD to display soil moisture and system status.
- Exploring a mobile application concept called PlantPilot that could allow users to monitor their plants remotely.

## 8. Engineering Skills Developed

Through this project, I have gained practical experience with:

- Microcontroller programming using MicroPython.
- Analog sensors and data collection.
- Basic electronics and breadboard circuit assembly.
- Relay-based control systems.
- Troubleshooting hardware and software.
- Testing and improving an engineering prototype.
