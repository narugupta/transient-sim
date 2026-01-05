import numpy as np
from scipy.signal import correlate

def matched_filter(
    x,
    template,
    fs,
    threshold_sigma=5.0
):
    """
    Matched filter detector.
    """
    template = template - np.mean(template)
    x = x - np.mean(x)

    corr = correlate(x, template, mode="same")
    corr /= np.linalg.norm(template)

    mu = np.mean(corr)
    sigma = np.std(corr)

    detections = np.where(corr > mu + threshold_sigma * sigma)[0]
    times = detections / fs
    scores = (corr[detections] - mu) / sigma

    return times, scores
