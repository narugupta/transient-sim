import numpy as np
from src.signals import gaussian_pulse
from src.dataset import generate_dataset
from src.utils import time_axis
import os

# -----------------------
# Configuration
# -----------------------
fs = 1024
duration = 2.0
n_samples = 100
seed = 42

t = time_axis(duration, fs)

def signal_param_sampler(rng):
    return {
        "sigma": rng.uniform(0.02, 0.05),
        "amp": 1.0
    }



def snr_sampler(rng):
    return rng.choice([2, 5, 10])

# -----------------------
# Generate dataset
# -----------------------
dataset = generate_dataset(
    n_samples=n_samples,
    t=t,
    signal_fn=gaussian_pulse,
    signal_param_sampler=signal_param_sampler,
    snr_sampler=snr_sampler,
    noise_type="colored",
    noise_params={"alpha": 1.0},
    seed=seed
)

# -----------------------
# Save
# -----------------------
# os.makedirs("data/datasets", exist_ok=True)

np.savez(
    "data/datasets/week2_gaussian_colored.npz",
    samples=dataset
)

print(f"Saved {len(dataset)} samples")
