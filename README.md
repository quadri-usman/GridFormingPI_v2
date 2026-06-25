# GridFormingPI_v2

## Overview

**GridFormingPI_v2** is a modular Python implementation of a Grid-Forming (GFM) inverter based on a reduced-order model derived from a MATLAB/Simulink implementation.

The objective of this project is to reproduce the dynamic behaviour of the Simulink model while providing a flexible simulation framework that can be extended with different grid disturbance scenarios.

Unlike the original monolithic implementation, this project separates the electrical plant, controllers, measurements and disturbance models into independent modules.

---

# Project Objectives

* Reproduce the dynamic behaviour of the Simulink GFM model.
* Compare Python results with MATLAB/Simulink.
* Provide a modular simulation framework.
* Support different disturbance scenarios.
* Export results for further analysis.
* Provide a platform for future research.

---

# Current Status

**Milestone 1**

✔ Base-case framework

* Base load (50 kW)
* Grid-forming droop controller
* Voltage controller
* Current controller
* abc–dq transformations
* Frequency calculation

Future milestones will add:

* Load disturbances
* Islanding
* Voltage sag/swell
* Frequency disturbances
* Weak-grid operation
* Validation metrics

---

# Folder Structure

```text
GridFormingPI_v2/

main.py

config.py

controllers.py

transforms.py

measurements.py

plant.py

simulation.py

plotting.py

validation.py

results/

README.md
```

---

# Module Description

## main.py

Main entry point.

Responsibilities

* Load configuration
* Execute simulation
* Generate plots
* Save results

---

## config.py

Contains all system parameters.

Examples

* Battery
* Grid
* Transformer
* Controllers
* Load
* Simulation settings

---

## controllers.py

Contains

* Droop Controller
* Voltage Controller
* Current Controller
* PI Controller
* Low-pass filters

---

## transforms.py

Contains

* abc → dq0
* dq0 → abc
* Angle integration
* RMS calculations
* Unit conversions

---

## measurements.py

Contains

* Active power
* Reactive power
* Frequency
* Voltage magnitude
* Current magnitude

---

## plant.py

Contains the electrical model.

* Battery
* Inverter
* LC filter
* Transformer
* Grid
* Load

---

## simulation.py

Main simulation loop.

Responsible for

* Numerical integration
* Controller updates
* Plant updates
* Data logging

---

## plotting.py

Produces

* Frequency
* Voltage
* Current
* Power
* Combined plots

---

## validation.py

Compares Python results with MATLAB.

Future metrics

* RMSE
* Settling time
* Frequency nadir
* Overshoot
* ROCOF

---

# Running the Simulator

Run

```bash
python main.py
```

---

# Output

Simulation results are stored inside

```text
results/
```

Typical outputs include

* Frequency
* Voltage
* Current
* Active Power
* Reactive Power

CSV files can also be exported for MATLAB comparison.

---

# Planned Disturbance Scenarios

## Load Disturbances

* 20 kW load connection
* Load shedding
* Multiple load changes

## Grid Disturbances

* Voltage sag
* Voltage swell
* Frequency variation
* Phase-angle jump
* Weak grid
* Grid impedance change

## Islanding

* Grid-connected
* Islanded operation
* Grid reconnection

## DC-side Disturbances

* Battery voltage drop
* Battery disconnection
* State-of-charge limitation

---

# Validation Strategy

The Python implementation will be validated against the original Simulink model using:

* Frequency response
* Voltage response
* Active power
* Reactive power
* Settling time
* Frequency nadir
* Overshoot
* RMSE

---

# Software Requirements

Python 3.10+

Required packages

* numpy
* scipy
* matplotlib
* pandas

Install

```bash
pip install numpy scipy matplotlib pandas
```

---

# Development Roadmap

### Milestone 1

Base Case

✔ Modular framework

---

### Milestone 2

Load disturbance

---

### Milestone 3

Islanding

---

### Milestone 4

Grid disturbances

---

### Milestone 5

Validation tools

---

# Author

GridFormingPI_v2

Research project for Grid-Forming Inverter dynamic analysis using Python.
