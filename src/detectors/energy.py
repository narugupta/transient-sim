import numpy as np
from ..tf import compute_spectrogram

def energy_detector(
    x,
    fs,
    threshold_sigma=5.0,
    nperseg=256,
    noverlap=128
):
    """
    Energy-based transient detector using spectrogram power.
    """
    f, t, S = compute_spectrogram(
        x, fs, nperseg=nperseg, noverlap=noverlap
    )

    energy = np.sum(S**2, axis=0)

    mu = np.mean(energy)
    sigma = np.std(energy)

    detections = np.where(energy > mu + threshold_sigma * sigma)[0]

    scores = (energy[detections] - mu) / sigma

    return t[detections], scores
