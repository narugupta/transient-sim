import os
import numpy as np
from datetime import datetime

from src.config import load_config
from src.runner import run_experiment
from src.detectors.matched_filter import matched_filter
from src.signals import gaussian_pulse
from src.utils import time_axis

# -----------------------------
# Load config
# -----------------------------
config = load_config("configs/experiment.yaml")

# -----------------------------
# Detector wrapper
# -----------------------------
fs = config["data"]["fs"]
duration = config["data"]["duration"]
t = time_axis(duration, fs)

def detector_fn(x, fs):
    sigma = 0.03
    template = gaussian_pulse(t, t0=1.0, sigma=sigma)
    return matched_filter(
        x,
        template,
        fs,
        threshold_sigma=config["detector"]["threshold_sigma"]
    )

# -----------------------------
# Run
# -----------------------------
run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
output_dir = f"results/runs/{config['experiment']['name']}_{run_id}"

results = run_experiment(config, detector_fn, output_dir)

print(f"Experiment completed. Results saved to {output_dir}")
