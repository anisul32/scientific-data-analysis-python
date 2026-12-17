"""Basic spectral processing and peak detection utilities."""
import numpy as np
from scipy.signal import find_peaks


def percentile_baseline(y, window=51, percentile=10):
    """Estimate a smooth local baseline using a rolling percentile.

    This simple implementation is intended for exploratory use. `window`
    should be odd. Validate the method for the spectrum and noise profile.
    """
    y = np.asarray(y, dtype=float)
    if y.ndim != 1 or len(y) == 0:
        raise ValueError("y must be a non-empty one-dimensional array")
    if window < 3 or window % 2 == 0:
        raise ValueError("window must be an odd integer >= 3")
    if not 0 <= percentile <= 100:
        raise ValueError("percentile must be between 0 and 100")

    half = window // 2
    padded = np.pad(y, (half, half), mode="edge")
    return np.array([
        np.percentile(padded[i:i + window], percentile)
        for i in range(len(y))
    ])


def correct_baseline(y, window=51, percentile=10):
    """Return baseline-corrected signal and estimated baseline."""
    y = np.asarray(y, dtype=float)
    baseline = percentile_baseline(y, window, percentile)
    return y - baseline, baseline


def detect_peaks(x, y, prominence=None, distance=None):
    """Detect local maxima and return their x positions and y intensities."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if x.ndim != 1 or y.ndim != 1 or len(x) != len(y):
        raise ValueError("x and y must be one-dimensional arrays of equal length")
    indices, properties = find_peaks(y, prominence=prominence, distance=distance)
    return {
        "indices": indices,
        "x": x[indices],
        "y": y[indices],
        "properties": properties,
    }
