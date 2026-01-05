import numpy as np

def match_events(true_time, detected_times, tol=0.05):
    """
    Match detected events to ground truth.
    """
    if len(detected_times) == 0:
        return False, None

    detected_times = np.array(detected_times)
    diffs = np.abs(detected_times - true_time)
    idx = np.argmin(diffs)

    if diffs[idx] <= tol:
        return True, diffs[idx]

    return False, None
