"""
measurements.py
===============

Measurement utilities for GridFormingPI_v2.

This module computes electrical quantities from the
plant state.

No filtering is performed here.

Author:
GridFormingPI_v2
"""

from dataclasses import dataclass
import numpy as np

from transforms import (
    abc_to_dq0,
    dq_magnitude,
    rad_to_hz
)


# ==========================================================
# Measurement State
# ==========================================================

@dataclass
class MeasurementState:

    P: float
    Q: float

    frequency: float

    voltage: float
    current: float

    vd: float
    vq: float

    id: float
    iq: float

    vabc: np.ndarray
    iabc: np.ndarray


# ==========================================================
# Active / Reactive Power
# ==========================================================

def calculate_power(vabc, iabc, theta):
    """
    Calculate instantaneous active and reactive power.

    Parameters
    ----------
    vabc : ndarray
        Three-phase voltage.

    iabc : ndarray
        Three-phase current.

    theta : float
        Electrical angle.

    Returns
    -------
    P, Q
    """

    vdq = abc_to_dq0(vabc, theta)
    idq = abc_to_dq0(iabc, theta)

    vd = vdq[0]
    vq = vdq[1]

    id_ = idq[0]
    iq = idq[1]

    P = 1.5 * (vd * id_ + vq * iq)

    Q = 1.5 * (vq * id_ - vd * iq)

    return P, Q


# ==========================================================
# Voltage Magnitude
# ==========================================================

def voltage_magnitude(vd, vq):

    return dq_magnitude(vd, vq)


# ==========================================================
# Current Magnitude
# ==========================================================

def current_magnitude(id_, iq):

    return dq_magnitude(id_, iq)


# ==========================================================
# Main Measurement Function
# ==========================================================

def measure(
    state,
    omega
):
    """
    Generate all measurements from the current plant state.

    Parameters
    ----------
    state : PlantState

    omega : float
        Electrical angular frequency.

    Returns
    -------
    MeasurementState
    """

    P, Q = calculate_power(
        state.vabc,
        state.iabc,
        state.theta
    )

    return MeasurementState(

        P=P,
        Q=Q,

        frequency=rad_to_hz(omega),

        voltage=voltage_magnitude(
            state.vd,
            state.vq
        ),

        current=current_magnitude(
            state.id,
            state.iq
        ),

        vd=state.vd,
        vq=state.vq,

        id=state.id,
        iq=state.iq,

        vabc=state.vabc,
        iabc=state.iabc
    )