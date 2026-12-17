"""Run the synthetic UV-Vis example and save a figure."""
from pathlib import Path
import pandas as pd
from scidata.plotting import plot_spectrum
from scidata.spectroscopy import correct_baseline, detect_peaks

ROOT = Path(__file__).resolve().parents[1]
data = pd.read_csv(ROOT / "data/sample/uvvis_synthetic.csv")
x = data["wavelength_nm"].to_numpy()
y = data["absorbance"].to_numpy()

corrected, baseline = correct_baseline(y, window=41, percentile=15)
peaks = detect_peaks(x, corrected, prominence=0.025, distance=10)

fig, ax = plot_spectrum(
    x, corrected,
    xlabel="Wavelength (nm)",
    ylabel="Baseline-corrected absorbance (a.u.)",
    title="Synthetic UV-Vis spectrum",
    output_path=ROOT / "results/uvvis_synthetic_analysis.png",
)
ax.scatter(peaks["x"], peaks["y"], marker="x", label="Detected peaks")
ax.legend()
fig.savefig(ROOT / "results/uvvis_synthetic_analysis.png", dpi=300)
print("Detected peak positions (nm):", peaks["x"])
print("Figure saved in results/")
