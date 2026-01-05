import numpy as np

def cluster_events(times, scores, window=0.05):
    """
    Merge nearby detections into single events.
    """
    if len(times) == 0:
        return []

    events = []
    current_times = [times[0]]
    current_scores = [scores[0]]

    for t, s in zip(times[1:], scores[1:]):
        if t - current_times[-1] <= window:
            current_times.append(t)
            current_scores.append(s)
        else:
            events.append({
                "time": float(np.mean(current_times)),
                "score": float(np.max(current_scores))
            })
            current_times = [t]
            current_scores = [s]

    events.append({
        "time": float(np.mean(current_times)),
        "score": float(np.max(current_scores))
    })

    return events
