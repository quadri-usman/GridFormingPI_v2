"""
config.py
=========

Central configuration for GridFormingPI_v2.

This file contains ONLY system parameters.
No controllers or plant equations should appear here.

Author:
GridFormingPI_v2
"""

from dataclasses import dataclass
import numpy as np


@dataclass
class SimulationConfig:
    """
    Global simulation configuration.
    """

    # ======================================================
    # Simulation
    # ======================================================

    dt: float = 1e-4                  # Simulation step (s)
    t_final: float = 10.0             # Total simulation time (s)

    # ======================================================
    # Nominal System
    # ======================================================

    nominal_frequency: float = 60.0   # Hz
    nominal_voltage_ll: float = 380.0 # Line-line voltage (V)

    # ======================================================
    # Battery / DC Link
    # ======================================================

    vdc: float = 800.0                # DC link voltage (V)

    # ======================================================
    # Grid
    # ======================================================

    grid_voltage: float = 13800.0     # V
    grid_frequency: float = 60.0      # Hz

    grid_r: float = 0.8929            # Ohm
    grid_l: float = 16.58e-3          # H

    # ======================================================
    # Transformer
    # ======================================================

    transformer_power: float = 10000.0

    transformer_v1: float = 13800.0
    transformer_v2: float = 380.0

    transformer_r1_pu: float = 0.002
    transformer_x1_pu: float = 0.08

    transformer_r2_pu: float = 0.002
    transformer_x2_pu: float = 0.08

    transformer_rm: float = 500.0
    transformer_lm: float = 500.0

    # ======================================================
    # Filter
    # ======================================================

    filter_r: float = 0.02
    filter_l: float = 3.5e-3
    filter_c: float = 50e-6

    # ======================================================
    # Load
    # ======================================================

    base_load_power: float = 50000.0     # W

    load_type: str = "constant_power"

    load_power_factor: float = 1.0

    # ======================================================
    # Droop Controller
    # ======================================================

    mp: float = 5e-5
    nq: float = 3e-5

    droop_filter_bw: float = 20*np.pi

    # ======================================================
    # Voltage Controller
    # ======================================================

    voltage_kp: float = 2.0e-4
    voltage_ki: float = 2.0e-4

    # ======================================================
    # Current Controller
    # ======================================================

    current_kp: float = 1.75e-2
    current_ki: float = 1.75e-2

    # ======================================================
    # Initial Conditions
    # ======================================================

    theta0: float = 0.0

    vd0: float = 380.0
    vq0: float = 0.0

    id0: float = 0.0
    iq0: float = 0.0

    # ======================================================
    # Numerical Limits
    # ======================================================

    modulation_limit: float = 1.0

    # ======================================================
    # Results
    # ======================================================

    save_results: bool = True

    results_folder: str = "results"

    # ======================================================
    # Future Disturbances
    # ======================================================

    disturbance: str = "none"

    disturbance_start: float = 0.0
    disturbance_end: float = 0.0

    disturbance_value: float = 0.0

    # ======================================================
    # Helper Properties
    # ======================================================

    @property
    def omega_nominal(self):
        """Nominal electrical speed (rad/s)."""
        return 2 * np.pi * self.nominal_frequency

    @property
    def time_vector(self):
        """Simulation time vector."""
        return np.arange(
            0.0,
            self.t_final + self.dt,
            self.dt
        )