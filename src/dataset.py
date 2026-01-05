import numpy as np
from .noise import white_noise, colored_noise
from .inject import inject_signal

def generate_dataset(
    n_samples,
    t,
    signal_fn,
    signal_param_sampler,
    snr_sampler,
    noise_type="white",
    noise_params=None,
    seed=0
):
    rng = np.random.default_rng(seed)
    data = []

    for i in range(n_samples):
        local_seed = rng.integers(1e9)
        local_rng = np.random.default_rng(local_seed)

        if noise_type == "white":
            noise = white_noise(len(t), **(noise_params or {}))
        elif noise_type == "colored":
            from .noise import colored_noise
            noise = colored_noise(len(t), **(noise_params or {}))
        else:
            raise ValueError("Unknown noise type")

        signal_params = signal_param_sampler(local_rng)
        snr_db = snr_sampler(local_rng)

        x, s, n, meta = inject_signal(
            t=t,
            signal_fn=signal_fn,
            signal_params=signal_params,
            noise=noise,
            snr_db=snr_db,
            rng=local_rng
        )

        meta["sample_id"] = i
        meta["seed"] = int(local_seed)

        data.append({
            "x": x,
            "signal": s,
            "noise": n,
            "metadata": meta
        })

    return data
