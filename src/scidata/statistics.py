"""General-purpose statistical helpers."""
import numpy as np
import pandas as pd


def descriptive_summary(data):
    """Return count, mean, standard deviation, minimum, and maximum."""
    series = pd.Series(data, dtype="float64").dropna()
    return {
        "n": int(series.count()),
        "mean": float(series.mean()),
        "std": float(series.std(ddof=1)),
        "min": float(series.min()),
        "max": float(series.max()),
    }


def rmse(observed, predicted):
    """Calculate root mean squared error."""
    observed = np.asarray(observed, dtype=float)
    predicted = np.asarray(predicted, dtype=float)
    if observed.shape != predicted.shape:
        raise ValueError("observed and predicted must have the same shape")
    return float(np.sqrt(np.mean((observed - predicted) ** 2)))
