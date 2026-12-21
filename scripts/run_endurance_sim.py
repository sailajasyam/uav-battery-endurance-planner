"""Simulate UAV battery SoC depletion and automatic RTL trigger."""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from uav_energy import BatteryEndurancePlanner


def main() -> None:
    planner = BatteryEndurancePlanner(capacity_wh=65.0, mass=1.4, reserve_soc=0.20)
    dt = 1.0
    home = np.zeros(3)
    pos = np.array([0.0, 0.0, 20.0])
    soc_hist, p_hist = [], []

    for step in range(900):
        if planner.needs_rtl(pos, home, cruise_speed=6.0):
            print(f"RTL triggered at t={step}s, SoC={planner.soc*100:.1f}%")
            break
        pos[0] += 6.0 * dt
        p_w, soc = planner.step(speed_xy=6.0, climb_vz=0.0, dt=dt)
        p_hist.append(p_w)
        soc_hist.append(soc * 100.0)

    plt.figure(figsize=(7, 4))
    plt.plot(soc_hist, linewidth=1.6)
    plt.xlabel("Time (s)")
    plt.ylabel("Battery SoC (%)")
    plt.title("UAV Energy-Aware Mission SoC Profile")
    plt.grid(True)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
