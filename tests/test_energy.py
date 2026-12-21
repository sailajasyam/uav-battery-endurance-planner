"""Unit tests for BatteryEndurancePlanner."""

import os
import sys
import unittest
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from uav_energy import BatteryEndurancePlanner


class TestBatteryPlanner(unittest.TestCase):
    def test_soc_decreases_and_rtl_triggers(self) -> None:
        planner = BatteryEndurancePlanner(capacity_wh=20.0, mass=1.4, reserve_soc=0.20)
        home = np.zeros(3)
        pos = np.array([300.0, 0.0, 20.0])
        triggered = False
        for _ in range(400):
            planner.step(speed_xy=6.0, climb_vz=0.0, dt=1.0)
            if planner.needs_rtl(pos, home, cruise_speed=6.0):
                triggered = True
                break
        self.assertTrue(triggered)
        self.assertGreater(planner.soc, 0.15)


if __name__ == "__main__":
    unittest.main()
