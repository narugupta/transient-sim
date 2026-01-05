Transient Signal Simulation & Detection Pipeline
Overview

This repository contains a modular Python pipeline for simulating short-duration transient signals embedded in noisy time-series data and evaluating how reliably such signals can be detected under varying conditions.

The project is designed to support controlled, reproducible experiments on detectability. It separates signal generation, noise modeling, injection, detection, and evaluation into well-defined components, making it easy to extend or adapt for different signal types, noise regimes, or detection strategies.

The emphasis is on clarity, correctness, and experimental discipline rather than model complexity.

Key Features

Synthetic generation of short-duration transient signals
White and colored noise models
Power-based SNR normalization
Randomized signal injection with ground truth metadata

Baseline detection algorithms:
Energy-based time–frequency detector
Time-domain matched filter

Quantitative evaluation of:
Detection efficiency
False positive rates
Detection latency
Fully reproducible, configuration-driven experiments
Clean separation between simulation, detection, and evaluation

Repository Structure
transient-sim/
├── src/
│   ├── signals.py        # Signal models
│   ├── noise.py          # Noise generators
│   ├── inject.py         # Signal injection logic
│   ├── dataset.py        # Dataset generation
│   ├── detectors/        # Detection algorithms
│   ├── metrics.py        # Matching and scoring utilities
│   ├── evaluate.py       # Performance evaluation
│   ├── runner.py         # Experiment runner
│   └── utils.py
├── scripts/
│   ├── generate.py       # Dataset generation entry point
│   └── run_experiment.py # End-to-end experiment execution
├── configs/
│   └── experiment.yaml   # Experiment configuration
├── data/
│   └── datasets/         # Generated datasets
├── results/
│   └── runs/             # Saved experiment outputs
├── logs/
│   └── experiments.log
└── README.md

Design Philosophy

This project follows a few guiding principles:
Separation of concerns
Simulation, injection, detection, and evaluation are independent modules.
Reproducibility first
Every experiment is driven by a configuration file and a fixed random seed.

Honest baselines
Simple, interpretable detectors are implemented before considering more complex methods.

Ground truth awareness
All injected signals carry explicit metadata, enabling meaningful performance analysis.

Getting Started
Requirements
Python 3.10 or newer
NumPy
SciPy
PyYAML
Matplotlib (for visualization)

Install dependencies:
pip install -r requirements.txt

Generating a Dataset
To generate a labeled synthetic dataset with injected transients:
python -m scripts.generate

This will create a dataset file under:
data/datasets/

Each sample includes:
The noisy time series
The injected signal
The noise realization
Ground truth metadata (event time, SNR, parameters)
Running an Experiment
Experiments are controlled via YAML configuration files.

To run the default experiment:
python -m scripts.run_experiment

This performs:
Dataset generation
Signal detection
Performance evaluation
Result serialization

Outputs are saved to:
results/runs/<experiment_name>_<timestamp>/

Each run directory contains:
config.json — exact configuration used
results.json — per-sample detection outcomes
Evaluation Metrics

The evaluation framework computes:

Detection efficiency
Fraction of injected signals successfully detected within a time tolerance.

False positive rate
Average number of spurious detections per sample.
Detection latency
Absolute time difference between detected and true event times.

These metrics can be aggregated across SNR regimes to study sensitivity and robustness.
