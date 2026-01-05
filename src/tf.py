import numpy as np
from scipy.signal import stft

def compute_spectrogram(x, fs, nperseg=256, noverlap=128):
    f, t, Zxx = stft(
        x,
        fs=fs,
        nperseg=nperseg,
        noverlap=noverlap,
        boundary=None
    )
    return f, t, np.abs(Zxx)
