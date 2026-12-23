"""
Solar Power Plant Monitoring Dashboard / Generation Simulator
Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT

Inspired by solar plant operations and monitoring work during my
internship experience with BSPGCL (Bihar State Power Generation
Company Limited) solar projects.

This script simulates hourly generation of a solar PV plant over a
day using a clear-sky irradiance model, then calculates the key
performance indicators used in real solar plant monitoring:

- Daily generation (kWh / MWh)
- Performance Ratio, PR (%) = Actual generation / Theoretical generation
- Capacity Utilisation Factor, CUF (%)
- Specific yield (kWh per kWp per day)

No external packages are required; only the Python standard library.
"""

import math
import random


class SolarPlant:
    """Represents a solar PV plant and its monitoring metrics."""

    def __init__(self, capacity_kwp, inverter_efficiency=0.97,
                 system_losses=0.12):
        self.capacity_kwp = capacity_kwp
        self.inverter_efficiency = inverter_efficiency
        self.system_losses = system_losses  # soiling, wiring, mismatch etc.

    def clear_sky_irradiance(self, hour, peak_irradiance=1000):
        """Approximate solar irradiance (W/m2) for a given hour (0-23).

        Uses a sine curve peaking at solar noon (13:00), with
        generation between 06:00 and 18:00.
        """
        if hour < 6 or hour > 18:
            return 0.0
        return peak_irradiance * math.sin(math.pi * (hour - 6) / 12)

    def simulate_day(self, peak_irradiance=1000, cloud_factor=0.0,
                     seed=None):
        """Simulate one day of hourly generation.

        cloud_factor: 0.0 = clear sky, 1.0 = fully overcast.
        Returns a list of (hour, irradiance, generation_kw) tuples.
        """
        rng = random.Random(seed)
        hourly = []
        for hour in range(24):
            irradiance = self.clear_sky_irradiance(hour, peak_irradiance)
            # Random cloud dips during daylight hours
            if irradiance > 0 and cloud_factor > 0:
                irradiance *= max(0.05, 1 - cloud_factor * rng.random())
            # DC power proportional to irradiance (1000 W/m2 = STC)
            dc_kw = self.capacity_kwp * irradiance / 1000.0
            ac_kw = dc_kw * self.inverter_efficiency * (1 - self.system_losses)
            hourly.append((hour, round(irradiance, 1), round(ac_kw, 2)))
        return hourly

    @staticmethod
    def daily_generation_kwh(hourly):
        """Total daily AC generation in kWh from hourly kW values."""
        return sum(kw for _, _, kw in hourly)

    def theoretical_generation_kwh(self, hourly):
        """Generation expected with no losses, from irradiance data."""
        return sum(self.capacity_kwp * irr / 1000.0
                   for _, irr, _ in hourly)

    def performance_ratio(self, hourly):
        """Performance Ratio (%) = Actual / Theoretical generation."""
        theoretical = self.theoretical_generation_kwh(hourly)
        if theoretical == 0:
            return 0.0
        return self.daily_generation_kwh(hourly) / theoretical * 100

    def capacity_utilisation_factor(self, daily_kwh):
        """CUF (%) = Actual generation / (Capacity x 24 hours)."""
        return daily_kwh / (self.capacity_kwp * 24) * 100

    def specific_yield(self, daily_kwh):
        """Specific yield in kWh generated per kWp installed per day."""
        return daily_kwh / self.capacity_kwp

    def dashboard(self, hourly):
        """Print a text monitoring dashboard for the simulated day."""
        daily = self.daily_generation_kwh(hourly)
        print("=" * 56)
        print("  SOLAR POWER PLANT MONITORING DASHBOARD")
        print("=" * 56)
        print(f"  Plant capacity        : {self.capacity_kwp} kWp")
        print("  Hour   Irradiance (W/m2)   Generation (kW)")
        print("  " + "-" * 44)
        for hour, irr, kw in hourly:
            if irr > 0:
                bar = "#" * int(kw / max(1, self.capacity_kwp) * 30)
                print(f"  {hour:02d}:00  {irr:8.1f}          {kw:8.2f}  {bar}")
        print("  " + "-" * 44)
        print(f"  Daily generation      : {daily:.2f} kWh "
              f"({daily / 1000:.3f} MWh)")
        print(f"  Performance Ratio     : {self.performance_ratio(hourly):.1f} %")
        print(f"  CUF                   : "
              f"{self.capacity_utilisation_factor(daily):.1f} %")
        print(f"  Specific yield        : {self.specific_yield(daily):.2f} "
              "kWh/kWp/day")
        print("=" * 56)


def main():
    print("=== Solar Power Plant Monitoring Simulator ===")
    capacity = float(input("Plant capacity (kWp) [1000]: ") or 1000)
    cloud = float(input("Cloud factor 0-1 [0.2]: ") or 0.2)
    plant = SolarPlant(capacity_kwp=capacity)
    hourly = plant.simulate_day(cloud_factor=cloud, seed=42)
    plant.dashboard(hourly)


if __name__ == "__main__":
    main()
