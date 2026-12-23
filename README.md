# Solar Power Plant Monitoring

A Python solar power plant monitoring dashboard and generation simulator by **Sumant Kumar**, Electrical Engineer. This project is inspired by my solar plant internship experience with **BSPGCL** (Bihar State Power Generation Company Limited), where monitoring generation data and plant performance indicators was part of daily operations.

## Overview

In a real solar power plant, operators continuously monitor how much energy the plant generates and compare it against what it should generate for the available sunlight. The gap between actual and expected generation reveals problems such as soiling, inverter faults, shading, or equipment downtime.

This project simulates that monitoring workflow in pure Python (standard library only):

1. **Hourly generation simulation** using a clear-sky irradiance model (sine curve peaking at solar noon), with optional random cloud dips.
2. **Loss modelling** — inverter efficiency and system losses (soiling, wiring, mismatch) are applied to convert DC generation to AC output.
3. **Performance indicators** used in real plant monitoring:
   - **Performance Ratio (PR %)** = Actual generation / Theoretical generation x 100
   - **Capacity Utilisation Factor (CUF %)** = Daily generation / (Plant capacity x 24 h) x 100
   - **Specific yield** = kWh generated per kWp installed per day
4. **Text dashboard** showing hour-by-hour irradiance and generation with a bar chart, plus the daily summary indicators.

## How to Run

Requires Python 3. No external packages are needed.

```bash
python solar_monitor.py
```

You will be asked for the plant capacity (kWp) and a cloud factor (0 = clear sky, 1 = fully overcast). Example output for a 1000 kWp (1 MWp) plant:

```
========================================================
  SOLAR POWER PLANT MONITORING DASHBOARD
========================================================
  Plant capacity        : 1000.0 kWp
  Hour   Irradiance (W/m2)   Generation (kW)
  --------------------------------------------
  06:00        0.0              0.00
  09:00      707.1            603.90  ##################
  12:00      965.9            825.06  ########################
  15:00      707.1            603.90  ##################
  18:00        0.0              0.00
  --------------------------------------------
  Daily generation      : 5432.10 kWh (5.432 MWh)
  Performance Ratio     : 85.4 %
  CUF                   : 22.6 %
  Specific yield        : 5.43 kWh/kWp/day
========================================================
```

You can also import the `SolarPlant` class in your own code:

```python
from solar_monitor import SolarPlant

plant = SolarPlant(capacity_kwp=5000)  # 5 MWp plant
hourly = plant.simulate_day(cloud_factor=0.3, seed=7)
plant.dashboard(hourly)
print("PR:", plant.performance_ratio(hourly))
```

## Key Concepts Explained

| Indicator | Meaning | Typical healthy range |
|---|---|---|
| Performance Ratio (PR) | How efficiently the plant converts available sunlight into AC energy, after all losses | 75-85% |
| CUF | How much of the plant's maximum possible energy (capacity x 24 h) was actually generated | 19-25% for solar in India |
| Specific yield | Daily energy per unit capacity; useful for comparing plants of different sizes | 4-5.5 kWh/kWp/day |

## Roadmap

- Monthly and annual generation simulation with seasonal irradiance variation
- CSV export of hourly data for analysis in spreadsheets
- Inverter-level monitoring simulation (multiple inverters, fault alerts)
- Comparison of simulated vs actual meter readings for PR verification

## About the Author

**Sumant Kumar** — Electrical Engineer, Bihar, India, working in electrical maintenance and facility operations, with solar plant internship experience at BSPGCL. See also my [Electrical Maintenance Toolkit](https://github.com/sumant-kumar-eee/electrical-maintenance-toolkit) and [Arduino Underground Cable Fault Locator](https://github.com/sumant-kumar-eee/arduino-underground-cable-fault-locator).

- GitHub: https://github.com/sumant-kumar-eee
- LinkedIn: https://www.linkedin.com/in/sumant-kumar-8698633a0/

## License

Open source under the [MIT License](LICENSE). Contributions and suggestions are welcome — please open an issue or a pull request.
