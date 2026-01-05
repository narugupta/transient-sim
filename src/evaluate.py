import numpy as np
from .metrics import match_events

def evaluate_dataset(
    dataset,
    detector_fn,
    fs,
    detector_kwargs=None,
    tol=0.05
):
    """
    Evaluate detector performance on a dataset.
    """
    detector_kwargs = detector_kwargs or {}

    results = []

    for sample in dataset:
        x = sample["x"]
        meta = sample["metadata"]

        times, scores = detector_fn(x, fs, **detector_kwargs)

        detected_times = times.tolist()
        matched, latency = match_events(
            meta["t0"],
            detected_times,
            tol=tol
        )

        n_fp = len(detected_times) - (1 if matched else 0)

        results.append({
            "snr_db": meta["snr_db"],
            "matched": matched,
            "latency": latency,
            "false_positives": n_fp
        })

    return results
