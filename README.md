# UAV Battery SoC & Energy-Aware Mission Planner

A pure-Python (**NumPy + Matplotlib**) **aerodynamic power consumption, Lithium-Polymer State-of-Charge (SoC) model, and energy-aware Return-to-Launch (RTL) mission planner** for multi-rotor UAVs.

---

## 1. Module & I/O Specification

| Module | File | Method / Formulation | Inputs (`in`) | Outputs (`out`) |
| :--- | :--- | :--- | :--- | :--- |
| **Power & SoC Model** | `uav_energy/planner.py` | Momentum-theory hover + parasitic drag power | Speed $v$, climb $v_z$, $\Delta t$ | Power $P(W)$, $\text{SoC} \in [0, 1]$ |
| **RTL Feasibility** | `uav_energy/planner.py` | Energy-to-home vs reserve threshold | Pos $p$, home $p_0$, SoC | `rtl_required` flag |
| **Demo Script** | `scripts/run_endurance_sim.py` | Multi-waypoint flight with RTL trigger | — | SoC & power profile plots |
| **Unit Tests** | `tests/test_energy.py` | SoC depletion & RTL safety check | — | `unittest` pass/fail |

---

## 2. Run & Test Commands

```bash
pip install -r requirements.txt
python scripts/run_endurance_sim.py
python -m unittest discover -s tests -v
```

## License
MIT License — **Sailaja Kolluru** ([@sailajasyam](https://github.com/sailajasyam)).
