"""
main.py
========
Entry point for GridFormingPI_v2

Responsibilities
----------------
1. Load configuration
2. Run simulation
3. Plot results
4. Save results
"""

from config import SimulationConfig
from simulation import Simulator
from plotting import plot_all
from validation import save_results


def main():
    """Run the base-case simulation."""

    # Load configuration
    cfg = SimulationConfig()

    print("=" * 60)
    print("GridFormingPI_v2")
    print("=" * 60)
    print(f"Simulation time : {cfg.t_final:.2f} s")
    print(f"Time step       : {cfg.dt:.6f} s")
    print(f"Base load       : {cfg.load_power / 1000:.1f} kW")
    print(f"DC Voltage      : {cfg.vdc:.1f} V")
    print("=" * 60)

    # Create simulator
    simulator = Simulator(cfg)

    # Run simulation
    print("Running simulation...")
    results = simulator.run()
    print("Simulation completed.")

    # Plot results
    plot_all(results)

    # Save results
    save_results(
        results,
        filename="results/base_case.csv"
    )

    print("Results saved.")
    print("Done.")


if __name__ == "__main__":
    main()