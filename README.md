# Process-Oriented Cybersecurity Model – Data & Code Package

This repository contains the **Minimal Reproducibility Package (MRP)** for the process-oriented methodology
of enterprise information security assessment based on an integral index **Q**.

## Contents

- `data/sample_events.csv` – anonymized sample of normalized event logs (hybrid dataset).
- `data/attack_scenarios_S1-S6.json` – synthetic attack scenarios S1–S6.
- `data/bp_parameters.json` – parameters of business processes BP1–BP3.
- `simulation/simulation_example.py` – minimal Python/SimPy-based simulator.
- `optimization/config_MILP_example.lp` – example MILP configuration.
- `pseudocode/Algorithm_Q_Estimation_and_Optimization.md` – pseudocode for the core algorithm.
- `pseudocode/Other_Algorithms.md` – pseudocode stubs for auxiliary procedures.
- `LICENSE` – MIT license.

The package is prepared as a **Minimal Reproducibility Package (MRP)** to support independent verification
and extension of the published results.

## How to use

1. Install Python 3.10+ and create a virtual environment (optional but recommended).
2. Install dependencies:
   ```bash
   pip install numpy pandas simpy pulp
   ```
3. Run the example simulator:
   ```bash
   python simulation/simulation_example.py
   ```

## Citation

If you use this repository in your research, please cite the corresponding article on
process-oriented information security assessment (Q-index model).
