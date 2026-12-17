# Scientific Data Analysis Using Python

A reproducible Python toolkit for processing, analyzing, and visualizing experimental data in chemistry, materials science, and chemical engineering.

## Scope

This starter repository contains workflows for:

- UV-Vis spectroscopy: baseline correction, peak detection, and Beer-Lambert calibration.
- FTIR spectroscopy: spectral visualization and peak detection.
- XRD: diffraction-pattern visualization and approximate peak detection.
- General analytical data: descriptive statistics, linear regression, and correlation analysis.

> **Data integrity note:** All CSV files included here are synthetic demonstration data. They are not experimental measurements and must not be presented as research findings.

## Quick start

```bash
git clone https://github.com/anisul32/scientific-data-analysis-python.git
cd scientific-data-analysis-python

python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
pip install -e .
```

Run the example:

```bash
python examples/run_uvvis_demo.py
```

Launch Jupyter:

```bash
jupyter notebook
```

Open `notebooks/01_uvvis_analysis.ipynb`.

## Project layout

```text
scientific-data-analysis-python/
├── data/sample/       # Synthetic example datasets
├── examples/          # Runnable demonstrations
├── notebooks/         # Interactive analysis notebooks
├── results/           # Example output figures
├── src/scidata/       # Reusable analysis functions
├── tests/             # Basic unit tests
├── LICENSE
├── pyproject.toml
└── requirements.txt
```

## Data formats

The examples use simple CSV files with descriptive column names:

- UV-Vis: `wavelength_nm`, `absorbance`
- FTIR: `wavenumber_cm-1`, `intensity`
- XRD: `two_theta_deg`, `intensity`
- Calibration: `concentration_mg_L`, `absorbance`

Replace the synthetic files with your own properly documented data. Preserve raw data separately and perform analysis on copies.

## Scientific methods and limitations

- Baseline correction uses a simple percentile-based rolling minimum approximation. It is intended for demonstration and should be validated for each spectrum.
- Peak detection uses `scipy.signal.find_peaks`; peak prominence and distance must be selected according to the instrument and sample.
- The calibration workflow uses ordinary least-squares linear regression. Check residuals, linear range, replicate variability, and heteroscedasticity before using a calibration model quantitatively.
- XRD peak positions alone do not establish phase identity. Phase assignment requires reference patterns and appropriate validation.
- FTIR peak positions are exploratory and should be interpreted with sample preparation, instrument resolution, and literature/reference spectra in mind.

## Reproducibility

Record instrument settings, sample preparation, units, preprocessing choices, and software versions when adding real datasets. Do not overwrite raw instrument exports.

## Roadmap

- [ ] Add replicate-aware calibration and uncertainty estimates
- [ ] Add Savitzky-Golay smoothing with parameter documentation
- [ ] Add XRD crystallite-size estimation with instrumental-broadening correction
- [ ] Add FTIR functional-group annotation workflow
- [ ] Add automated report generation

## Author

**Md Anisul Islam**  
Applied Chemistry and Chemical Engineering  
Research interests: heterogeneous catalysis, materials characterization, adsorption, and environmental remediation.
