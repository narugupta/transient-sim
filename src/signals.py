import numpy as np

def gaussian_pulse(t, t0, sigma, amp=1.0):
    """
    Gaussian transient pulse.
    """
    return amp * np.exp(-0.5 * ((t - t0) / sigma) ** 2)


def damped_sinusoid(t, t0, freq, decay, amp=1.0):
    """
    Exponentially damped sinusoid starting at t0.
    """
    x = np.zeros_like(t)
    idx = t >= t0
    tau = t[idx] - t0
    x[idx] = amp * np.exp(-decay * tau) * np.sin(2 * np.pi * freq * tau)
    return x


def linear_chirp(t, t0, f0, k, duration, amp=1.0):
    """
    Linear frequency chirp transient.
    """
    x = np.zeros_like(t)
    idx = (t >= t0) & (t <= t0 + duration)
    tau = t[idx] - t0
    phase = 2 * np.pi * (f0 * tau + 0.5 * k * tau**2)
    x[idx] = amp * np.sin(phase)
    return x
