import numpy as np

def white_noise(n, sigma=1.0):
    return np.random.normal(0, sigma, size=n)


def colored_noise(n, alpha=1.0):
    """
    Generate 1/f^alpha colored noise using FFT shaping.
    """
    freqs = np.fft.rfftfreq(n)
    spectrum = np.random.randn(len(freqs)) + 1j * np.random.randn(len(freqs))
    spectrum /= np.maximum(freqs, 1e-6) ** (alpha / 2)
    noise = np.fft.irfft(spectrum, n)
    return noise / np.std(noise)
