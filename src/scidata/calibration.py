"""Calibration-curve fitting and analytical performance calculations."""
import numpy as np
from scipy.stats import linregress


def fit_linear_calibration(concentration, response):
    """Fit response = slope * concentration + intercept.

    Returns slope, intercept, r_squared, standard error, and a prediction
    function. Use only after verifying the calibration's valid linear range.
    """
    x = np.asarray(concentration, dtype=float)
    y = np.asarray(response, dtype=float)
    if x.ndim != 1 or y.ndim != 1 or len(x) != len(y) or len(x) < 3:
        raise ValueError("Provide equal-length 1D arrays with at least 3 points")
    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(y)):
        raise ValueError("Calibration data must contain finite values")
    result = linregress(x, y)

    def predict(values):
        return result.slope * np.asarray(values, dtype=float) + result.intercept

    return {
        "slope": result.slope,
        "intercept": result.intercept,
        "r_squared": result.rvalue ** 2,
        "standard_error": result.stderr,
        "predict": predict,
    }


def estimate_concentration(response, slope, intercept):
    """Back-calculate concentration from response for a linear calibration."""
    if slope == 0:
        raise ValueError("slope must be non-zero")
    return (np.asarray(response, dtype=float) - intercept) / slope
