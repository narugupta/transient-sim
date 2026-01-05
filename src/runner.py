import os
import json
import logging
import numpy as np

from .dataset import generate_dataset
from .evaluate import evaluate_dataset
from .signals import gaussian_pulse
from .utils import time_axis

# Ensure logs directory exists
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/experiments.log",
    level=logging.INFO,
    format="%(asctime)s | %(message)s"
)

def run_experiment(config, detector_fn, output_dir):
    logging.info(f"Started experiment {config['experiment']['name']}")

    os.makedirs(output_dir, exist_ok=True)

    fs = config["data"]["fs"]
    duration = config["data"]["duration"]
    n_samples = config["data"]["n_samples"]
    seed = config["experiment"]["seed"]

    t = time_axis(duration, fs)

    def signal_param_sampler(rng):
        sigma_min, sigma_max = config["signal"]["sigma_range"]
        return {
            "sigma": rng.uniform(sigma_min, sigma_max),
            "amp": 1.0
        }

    def snr_sampler(rng):
        return rng.choice(config["snr"]["values"])

    dataset = generate_dataset(
        n_samples=n_samples,
        t=t,
        signal_fn=gaussian_pulse,
        signal_param_sampler=signal_param_sampler,
        snr_sampler=snr_sampler,
        noise_type=config["noise"]["type"],
        noise_params={"alpha": config["noise"]["alpha"]},
        seed=seed
    )

    results = evaluate_dataset(
        dataset,
        detector_fn,
        fs,
        tol=config["evaluation"]["tolerance"]
    )

    with open(os.path.join(output_dir, "config.json"), "w") as f:
        json.dump(config, f, indent=2)

    with open(os.path.join(output_dir, "results.json"), "w") as f:
        json.dump(results, f, indent=2)

    logging.info(f"Finished experiment {config['experiment']['name']}")

    return results
