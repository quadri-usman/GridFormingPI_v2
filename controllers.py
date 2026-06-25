"""
controllers.py
==============

Controllers for GridFormingPI_v2

Contains:

- FirstOrderLPF
- PIController
- DroopController
- VoltageController
- CurrentController
- GFMController

Author:
GridFormingPI_v2
"""

from dataclasses import dataclass
import numpy as np


# ==========================================================
# Controller Outputs
# ==========================================================

@dataclass
class ControllerState:

    omega: float

    vd_ref: float
    vq_ref: float

    id_ref: float
    iq_ref: float

    md: float
    mq: float


# ==========================================================
# First Order LPF
# ==========================================================

class FirstOrderLPF:

    def __init__(self, bandwidth, x0=0.0):

        self.bandwidth = bandwidth
        self.x = x0

    def update(self, u, dt):

        self.x += dt * self.bandwidth * (u - self.x)

        return self.x


# ==========================================================
# Generic PI Controller
# ==========================================================

class PIController:

    def __init__(self, kp, ki, limit=None):

        self.kp = kp
        self.ki = ki

        self.limit = limit

        self.integral = 0.0

    def reset(self):

        self.integral = 0.0

    def update(self, error, dt):

        self.integral += error * dt

        output = (
            self.kp * error
            + self.ki * self.integral
        )

        if self.limit is not None:

            output = np.clip(
                output,
                -self.limit,
                self.limit
            )

        return output


# ==========================================================
# Droop Controller
# ==========================================================

class DroopController:

    def __init__(self, cfg):

        self.cfg = cfg

        self.Pref = cfg.base_load_power

        self.Qref = 0.0

        self.Pfilter = FirstOrderLPF(
            cfg.droop_filter_bw
        )

        self.Qfilter = FirstOrderLPF(
            cfg.droop_filter_bw
        )

    def update(self, P, Q, dt):

        Pf = self.Pfilter.update(P, dt)

        Qf = self.Qfilter.update(Q, dt)

        omega = (
            self.cfg.omega_nominal
            - self.cfg.mp * (Pf - self.Pref)
        )

        vd_ref = (
            self.cfg.nominal_voltage_ll
            - self.cfg.nq * (Qf - self.Qref)
        )

        return omega, vd_ref


# ==========================================================
# Voltage Controller
# ==========================================================

class VoltageController:

    def __init__(self, cfg):

        self.d = PIController(
            cfg.voltage_kp,
            cfg.voltage_ki
        )

        self.q = PIController(
            cfg.voltage_kp,
            cfg.voltage_ki
        )

    def update(
        self,
        vd_ref,
        vq_ref,
        vd,
        vq,
        dt
    ):

        id_ref = self.d.update(
            vd_ref - vd,
            dt
        )

        iq_ref = self.q.update(
            vq_ref - vq,
            dt
        )

        return id_ref, iq_ref


# ==========================================================
# Current Controller
# ==========================================================

class CurrentController:

    def __init__(self, cfg):

        self.d = PIController(
            cfg.current_kp,
            cfg.current_ki,
            cfg.modulation_limit
        )

        self.q = PIController(
            cfg.current_kp,
            cfg.current_ki,
            cfg.modulation_limit
        )

    def update(
        self,
        id_ref,
        iq_ref,
        id_meas,
        iq_meas,
        dt
    ):

        md = self.d.update(
            id_ref - id_meas,
            dt
        )

        mq = self.q.update(
            iq_ref - iq_meas,
            dt
        )

        return md, mq


# ==========================================================
# Complete GFM Controller
# ==========================================================

class GFMController:

    def __init__(self, cfg):

        self.cfg = cfg

        self.droop = DroopController(cfg)

        self.voltage = VoltageController(cfg)

        self.current = CurrentController(cfg)

    def update(
        self,
        P,
        Q,
        vd,
        vq,
        id_meas,
        iq_meas,
        dt
    ):

        omega, vd_ref = self.droop.update(
            P,
            Q,
            dt
        )

        vq_ref = 0.0

        id_ref, iq_ref = self.voltage.update(
            vd_ref,
            vq_ref,
            vd,
            vq,
            dt
        )

        md, mq = self.current.update(
            id_ref,
            iq_ref,
            id_meas,
            iq_meas,
            dt
        )

        return ControllerState(

            omega=omega,

            vd_ref=vd_ref,
            vq_ref=vq_ref,

            id_ref=id_ref,
            iq_ref=iq_ref,

            md=md,
            mq=mq
        )