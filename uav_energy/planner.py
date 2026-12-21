"""Aerodynamic power model, Coulomb-counting SoC, and RTL feasibility planner."""

import numpy as np


class BatteryEndurancePlanner:
    """Models quadrotor power draw, battery SoC, and safe Return-to-Launch (RTL)."""

    def __init__(self, capacity_wh: float = 65.0, mass: float = 1.4, reserve_soc: float = 0.20):
        self.capacity_ws = capacity_wh * 3600.0
        self.mass = mass
        self.reserve_soc = reserve_soc
        self.soc = 1.0

    def power_watts(self, speed_xy: float, climb_vz: float = 0.0) -> float:
        p_hover = 155.0 * (self.mass / 1.4) ** 1.5
        p_drag = 0.35 * (speed_xy**3)
        p_climb = max(0.0, self.mass * 9.81 * climb_vz / 0.65)
        return float(p_hover + p_drag + p_climb)

    def step(self, speed_xy: float, climb_vz: float, dt: float) -> tuple[float, float]:
        p_w = self.power_watts(speed_xy, climb_vz)
        self.soc = max(0.0, self.soc - (p_w * dt) / self.capacity_ws)
        return p_w, self.soc

    def needs_rtl(self, pos: np.ndarray, home: np.ndarray, cruise_speed: float = 6.0) -> bool:
        dist = float(np.linalg.norm(pos - home))
        t_home = dist / max(cruise_speed, 0.5)
        e_home = self.power_watts(cruise_speed, 0.0) * t_home
        soc_needed = e_home / self.capacity_ws
        return self.soc <= (soc_needed + self.reserve_soc)
