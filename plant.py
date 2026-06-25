"""
plant.py
========

Electrical plant model for GridFormingPI_v2.

Contains the averaged model of

    Battery
    Voltage Source Inverter
    LC Filter
    Load

Future versions will include

    Transformer
    Grid
    Disturbances

Author:
GridFormingPI_v2
"""

from dataclasses import dataclass
import numpy as np

from transforms import (
    dq0_to_abc,
    update_theta
)


# ==========================================================
# Plant State
# ==========================================================

@dataclass
class PlantState:

    theta: float

    vd: float
    vq: float

    id: float
    iq: float

    vabc: np.ndarray
    iabc: np.ndarray


# ==========================================================
# Plant Model
# ==========================================================

class Plant:

    def __init__(self, cfg):

        self.cfg = cfg

        self.vdc = cfg.vdc

        self.state = PlantState(

            theta=cfg.theta0,

            vd=cfg.vd0,
            vq=cfg.vq0,

            id=cfg.id0,
            iq=cfg.iq0,

            vabc=np.zeros(3),
            iabc=np.zeros(3)
        )

    # ======================================================

    def update(
        self,
        controller_state,
        dt
    ):
        """
        Advance plant one simulation step.

        Parameters
        ----------
        controller_state

            Output of GFMController

        dt

            Simulation step
        """

        omega = controller_state.omega

        md = controller_state.md
        mq = controller_state.mq

        # --------------------------------------------------
        # Inverter
        # --------------------------------------------------

        vinv_d = 0.5*self.vdc*md
        vinv_q = 0.5*self.vdc*mq

        # --------------------------------------------------
        # Filter
        # --------------------------------------------------

        R = self.cfg.filter_r
        L = self.cfg.filter_l
        C = self.cfg.filter_c

        # --------------------------------------------------
        # Constant-Power Load
        # --------------------------------------------------

        Vmag = max(
            np.sqrt(
                self.state.vd**2 +
                self.state.vq**2
            ),
            1.0
        )

        # Dynamic equivalent resistance

        Rload = (
            Vmag**2 /
            self.cfg.base_load_power
        )

        iload_d = self.state.vd / Rload
        iload_q = self.state.vq / Rload

        # --------------------------------------------------
        # Current dynamics
        # --------------------------------------------------

        did = (

            vinv_d

            - self.state.vd

            - R*self.state.id

            + omega*L*self.state.iq

        ) / L

        diq = (

            vinv_q

            - self.state.vq

            - R*self.state.iq

            - omega*L*self.state.id

        ) / L

        # --------------------------------------------------
        # Capacitor dynamics
        # --------------------------------------------------

        dvd = (

            self.state.id

            - iload_d

            + omega*C*self.state.vq

        ) / C

        dvq = (

            self.state.iq

            - iload_q

            - omega*C*self.state.vd

        ) / C

        # --------------------------------------------------
        # Euler integration
        # --------------------------------------------------

        self.state.id += dt*did
        self.state.iq += dt*diq

        self.state.vd += dt*dvd
        self.state.vq += dt*dvq

        self.state.theta = update_theta(

            self.state.theta,

            omega,

            dt

        )

        # --------------------------------------------------
        # abc quantities
        # --------------------------------------------------

        self.state.vabc = dq0_to_abc(

            np.array([

                self.state.vd,

                self.state.vq,

                0.0

            ]),

            self.state.theta

        )

        self.state.iabc = dq0_to_abc(

            np.array([

                self.state.id,

                self.state.iq,

                0.0

            ]),

            self.state.theta

        )

        return self.state