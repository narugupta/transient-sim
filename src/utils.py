import numpy as np

def normalize_to_snr(signal, noise, snr_db):
    """
    Scale signal to achieve desired SNR (power-based).
    """
    ps = np.mean(signal ** 2)
    pn = np.mean(noise ** 2)
    scale = np.sqrt((pn * 10 ** (snr_db / 10)) / ps)
    return signal * scale


def time_axis(duration, fs):
    n = int(duration * fs)
    t = np.arange(n) / fs
    return t
