import numpy as np
from scidata.calibration import fit_linear_calibration, estimate_concentration
from scidata.spectroscopy import detect_peaks
from scidata.statistics import rmse


def test_calibration_fit():
    x = np.array([0, 1, 2, 3], dtype=float)
    y = 2 * x + 1
    fit = fit_linear_calibration(x, y)
    assert abs(fit["slope"] - 2) < 1e-10
    assert abs(fit["intercept"] - 1) < 1e-10
    assert abs(fit["r_squared"] - 1) < 1e-10
    assert abs(estimate_concentration([5], 2, 1)[0] - 2) < 1e-10


def test_peak_detection():
    x = np.arange(7)
    y = np.array([0, 1, 0, 3, 0, 1, 0])
    peaks = detect_peaks(x, y, prominence=0.5)
    assert list(peaks["x"]) == [1, 3, 5]


def test_rmse():
    assert rmse([1, 2], [1, 3]) > 0
