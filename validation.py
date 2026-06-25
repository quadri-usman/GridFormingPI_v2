"""
validation.py
=============

Validation utilities for GridFormingPI_v2.

Functions
---------
- save_results()
- load_results()
- calculate_rmse()
- settling_time()
- overshoot()
- frequency_nadir()
- steady_state_error()

Author:
GridFormingPI_v2
"""

import os
import numpy as np
import pandas as pd


# ==========================================================
# Save Results
# ==========================================================

def save_results(results, filename="results/results.csv"):

    os.makedirs(os.path.dirname(filename), exist_ok=True)

    df = pd.DataFrame(results)

    df.to_csv(filename, index=False)

    print(f"Results saved to: {filename}")


# ==========================================================
# Load Results
# ==========================================================

def load_results(filename):

    return pd.read_csv(filename)


# ==========================================================
# Root Mean Square Error
# ==========================================================

def calculate_rmse(reference, simulated):

    reference = np.asarray(reference)
    simulated = np.asarray(simulated)

    return np.sqrt(np.mean((reference - simulated) ** 2))


# ==========================================================
# Steady-State Error
# ==========================================================

def steady_state_error(reference, simulated):

    return simulated[-1] - reference[-1]


# ==========================================================
# Frequency Nadir
# ==========================================================

def frequency_nadir(frequency):

    return np.min(frequency)


# ==========================================================
# Maximum Overshoot
# ==========================================================

def overshoot(signal, reference):

    signal = np.asarray(signal)

    return np.max(signal) - reference


# ==========================================================
# Settling Time
# ==========================================================

def settling_time(
        time,
        signal,
        reference,
        tolerance=0.02
):

    """
    Settling time using ±2% criterion.
    """

    upper = reference * (1 + tolerance)
    lower = reference * (1 - tolerance)

    for i in range(len(signal)):

        inside = np.all(
            (signal[i:] >= lower) &
            (signal[i:] <= upper)
        )

        if inside:
            return time[i]

    return np.nan


# ==========================================================
# MATLAB vs Python Comparison
# ==========================================================

def compare_frequency(
        matlab_frequency,
        python_frequency,
        time
):

    metrics = {

        "RMSE":

            calculate_rmse(
                matlab_frequency,
                python_frequency
            ),

        "MATLAB Nadir":

            frequency_nadir(
                matlab_frequency
            ),

        "Python Nadir":

            frequency_nadir(
                python_frequency
            ),

        "MATLAB Overshoot":

            overshoot(
                matlab_frequency,
                60.0
            ),

        "Python Overshoot":

            overshoot(
                python_frequency,
                60.0
            ),

        "MATLAB Settling":

            settling_time(
                time,
                matlab_frequency,
                60.0
            ),

        "Python Settling":

            settling_time(
                time,
                python_frequency,
                60.0
            )
    }

    return metrics


# ==========================================================
# Print Metrics
# ==========================================================

def print_metrics(metrics):

    print()

    print("=" * 45)

    print("Validation Results")

    print("=" * 45)

    for key, value in metrics.items():

        print(f"{key:20s}: {value}")

    print("=" * 45)