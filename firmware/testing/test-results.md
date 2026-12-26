# PlantPilot — Testing and Results

## 1. Soil Moisture Sensor Test

**Objective:** Verify that the soil moisture sensor can collect analog readings and communicate with the Raspberry Pi Pico 2 W.

**Method:**
- Connected the sensor to the Pico.
- Used MicroPython and the ADC function to collect readings.
- Observed how the readings changed under different conditions.

**Results:**

The sensor successfully returned analog readings through the Pico. Changes in the sensor's environment produced changes in the reported values.

**Conclusion:**

The sensor was successfully connected and read by the microcontroller. Further calibration is needed to establish reliable dry and wet soil ranges.

## 2. Relay Test

**Objective:** Verify that the Pico can control the relay module.

**Method:**
- Connected the relay signal to GP22.
- Used MicroPython to switch the relay on and off.
- Observed the relay's switching behavior.

**Results:**

The relay successfully responded to the Pico's control signal and switched between its on and off states.

**Conclusion:**

The relay can be controlled through the Pico and is suitable for switching the pump's separate power circuit.

## 3. Water Pump Test

**Objective:** Verify that the water pump can operate through the relay.

**Method:**
- Connected the pump to a separate battery supply.
- Connected the pump's power circuit through the relay.
- Ran a test program that repeatedly activated and deactivated the relay.

**Results:**

The pump successfully operated when the relay was activated and stopped when the relay was deactivated.

**Conclusion:**

The separate pump power circuit and relay control worked as intended during testing.

## 4. Automatic Watering Test

**Objective:** Combine the soil moisture sensor, microcontroller, relay, and pump into one automated system.

**Method:**

Developed a MicroPython program that:
1. Reads the soil moisture sensor.
2. Compares the reading against a threshold of 18,500.
3. Activates the pump when the reading is below the threshold.
4. Runs the pump for three seconds.
5. Waits 30 seconds before checking again.

**Results:**

The automatic watering program successfully read the sensor and controlled the pump through the relay.

**Conclusion:**

The main automatic watering functions were successfully implemented. The moisture threshold is still experimental and requires additional calibration.

## 5. Future Testing

Further testing will focus on:
- Collecting readings from consistently dry and wet soil.
- Establishing a reliable moisture threshold.
- Testing watering duration under different conditions.
- Preventing repeated watering if the sensor malfunctions.
- Evaluating the system over longer periods.

## Overall Result

The prototype successfully demonstrates sensor-based automatic watering using a Raspberry Pi Pico 2 W, MicroPython, a relay module, and a separately powered water pump.
