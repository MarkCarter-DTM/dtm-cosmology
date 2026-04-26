# Open Dimensional Transit Model (DTM) Cosmology Package

This repository contains the full implementation, configuration, and analysis pipeline for the **Open Dimensional Transit Model (DTM)** within the CLASS cosmological framework. 

The DTM is a dynamically evolving dark energy model that replaces the cosmological constant ($\Lambda$) with a coupled two-component system (kinetic reservoir + packing field) sustained by continuous external energy injection.

## 🚀 Overview

This package allows you to:
1. Patch the standard `class_public` codebase to support the Open DTM mechanism.
2. Run standard $\Lambda$CDM alongside the DTM using provided `.ini` configurations.
3. Compute expansion histories ($H(z)$) and power spectra.
4. Fit the models against observational Cosmic Chronometer data ($\chi^2$ analysis).
5. Reproduce the exact visualizations and results from the DTM validation sweeps.

## 📦 Installation

### 1. Clone CLASS
Clone the official CLASS repository (this patch is built against standard v3.2.0+ architecture):
```bash
git clone https://github.com/lesgourg/class_public.git
cd class_public
```

### 2. Apply the DTM Patch
Copy the `dtm_background.patch` file into the `class_public` directory and apply it:
```bash
git apply dtm_background.patch
```

### 3. Compile CLASS
Compile the C engine and the Python wrapper:
```bash
make class
pip install .
```

### 4. Install Analysis Dependencies
Install the required Python packages for the analysis pipeline:
```bash
pip install -r requirements.txt
```

## 🛠️ Usage & Reproducibility

### 1. Generating Expansion Histories
You can run the background solver and generate standard outputs using the provided configurations:
```bash
python analysis/run_class.py configs/lcdm.ini
python analysis/run_class.py configs/dtm_optimal.ini
python analysis/run_class.py configs/dtm_high_signal.ini
```

### 2. Validating Against Data ($\chi^2$)
To fit the models against the provided Cosmic Chronometer $H(z)$ dataset and compute $\chi^2$:
```bash
python analysis/hz_fit.py
```

### 3. Reproducing Visualizations
Generate the comparative $H(z)$ and residual plots:
```bash
python analysis/plot_results.py
```
Outputs will be saved directly into the `results/` directory.

## 📄 Documentation

For a full breakdown of the mathematical implementation, the 1D RK4 Transfer Matrix integration, and the physical parameter definitions, please see `docs/methodology.md`.
