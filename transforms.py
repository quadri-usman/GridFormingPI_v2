"""
transforms.py
=============

Mathematical transformations for GridFormingPI_v2.

Contains only coordinate transformations and
mathematical utilities.

No controllers.
No measurements.
No plant equations.

Author:
GridFormingPI_v2
"""

import numpy as np


# ==========================================================
# Clarke Transformation
# ==========================================================

def abc_to_alpha_beta(vabc):
    """
    Clarke Transformation

    Parameters
    ----------
    vabc : ndarray
        [Va, Vb, Vc]

    Returns
    -------
    alpha, beta
    """

    a, b, c = vabc

    alpha = (2/3)*(a - 0.5*b - 0.5*c)

    beta = (2/3)*(np.sqrt(3)/2)*(b-c)

    return np.array([alpha, beta])


# ==========================================================
# Inverse Clarke
# ==========================================================

def alpha_beta_to_abc(vab):

    alpha, beta = vab

    a = alpha

    b = -0.5*alpha + np.sqrt(3)/2*beta

    c = -0.5*alpha - np.sqrt(3)/2*beta

    return np.array([a, b, c])


# ==========================================================
# Park Transformation
# ==========================================================

def abc_to_dq0(vabc, theta):
    """
    abc -> dq0

    Power invariant Park transformation.
    """

    a, b, c = vabc

    ct = np.cos(theta)
    st = np.sin(theta)

    ct1 = np.cos(theta - 2*np.pi/3)
    st1 = np.sin(theta - 2*np.pi/3)

    ct2 = np.cos(theta + 2*np.pi/3)
    st2 = np.sin(theta + 2*np.pi/3)

    vd = (2/3)*(a*ct + b*ct1 + c*ct2)

    vq = -(2/3)*(a*st + b*st1 + c*st2)

    v0 = (1/3)*(a+b+c)

    return np.array([vd, vq, v0])


# ==========================================================
# Inverse Park
# ==========================================================

def dq0_to_abc(vdq0, theta):

    vd, vq, v0 = vdq0

    a = vd*np.cos(theta) - vq*np.sin(theta) + v0

    b = vd*np.cos(theta-2*np.pi/3) \
        -vq*np.sin(theta-2*np.pi/3) + v0

    c = vd*np.cos(theta+2*np.pi/3) \
        -vq*np.sin(theta+2*np.pi/3) + v0

    return np.array([a, b, c])


# ==========================================================
# dq Magnitude
# ==========================================================

def dq_magnitude(vd, vq):

    return np.sqrt(vd**2 + vq**2)


# ==========================================================
# RMS
# ==========================================================

def rms(x):

    return np.sqrt(np.mean(np.square(x)))


# ==========================================================
# Angle Integrator
# ==========================================================

def update_theta(theta, omega, dt):

    theta += omega*dt

    theta = np.mod(theta, 2*np.pi)

    return theta


# ==========================================================
# Unit Conversion
# ==========================================================

def hz_to_rad(freq):

    return 2*np.pi*freq


def rad_to_hz(omega):

    return omega/(2*np.pi)


# ==========================================================
# Per Unit
# ==========================================================

def to_per_unit(value, base):

    return value/base


def from_per_unit(value_pu, base):

    return value_pu*base