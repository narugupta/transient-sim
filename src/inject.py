from .utils import normalize_to_snr

def inject_signal(
    t,
    signal_fn,
    signal_params,
    noise,
    snr_db,
    rng
):
    # ---- REMOVE non-signal parameters defensively ----
    signal_params = dict(signal_params)  # copy
    signal_params.pop("duration", None)  # <-- critical line

    # ---- Estimate effective duration (Gaussian: ±4σ) ----
    sigma = signal_params.get("sigma", 0.03)
    duration = 8 * sigma

    t_min = t[0] + duration
    t_max = t[-1] - duration
    t0 = rng.uniform(t_min, t_max)

    signal = signal_fn(t=t, t0=t0, **signal_params)
    signal = normalize_to_snr(signal, noise, snr_db)

    mixture = signal + noise

    metadata = {
        "t0": float(t0),
        "snr_db": float(snr_db),
        "signal_type": signal_fn.__name__,
        "signal_params": signal_params
    }

    return mixture, signal, noise, metadata
