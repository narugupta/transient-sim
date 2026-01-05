import numpy as np
import matplotlib.pyplot as plt

from src.signals import gaussian_pulse
from src.noise import white_noise, colored_noise
from src.utils import time_axis, normalize_to_snr
from src.tf import compute_spectrogram

# -----------------------------
# Parameters
# -----------------------------
fs = 1024
duration = 2.0
snr_db = 5

t = time_axis(duration, fs)

# Signal
signal = gaussian_pulse(
    t=t,
    t0=1.0,
    sigma=0.03,
    amp=1.0
)

# Noise
noise = colored_noise(len(t), alpha=1.0)

# Normalize SNR
signal = normalize_to_snr(signal, noise, snr_db)

# Mixture
x = signal + noise

# Spectrogram
f, tt, Sxx = compute_spectrogram(x, fs)

# -----------------------------
# Plots
# -----------------------------
plt.figure(figsize=(10, 4))
plt.plot(t, x, label="Signal + Noise", alpha=0.7)
plt.plot(t, signal, label="True Signal", linewidth=2)
plt.axvline(1.0, color="r", linestyle="--", label="True Event Time")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.legend()
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 4))
plt.pcolormesh(tt, f, Sxx, shading="gouraud")
plt.colorbar(label="Magnitude")
plt.ylabel("Frequency (Hz)")
plt.xlabel("Time (s)")
plt.title("Spectrogram")
plt.tight_layout()
plt.show()
