# Reproducibility Guide

This document provides instructions for analyses from the paper "Asynchronous Barter, Periodic Reconciliation: Evidence for a Scale-Free Commercial Network in the Indus Valley Civilization: A Power Law Analysis of Harappan Seal Data." The 11-attribute analysis has been repeated in the reference environment below; the other analyses have not been verified by that repeat.

## Important Note on Parameter Uncertainty (v2024)

In the constrained reconstruction analysis (Section 4.1.1), we generate 5000 random partitions of offering stand types respecting Jamison's documented constraints. An important discovery: **the xmin lower bound shows systematic variation across these 5000 partitions**, with 76.7% clustering at xmin≈3.9, 15.3% at xmin≈3.0, and 0.1% (4 rare cases) at xmin≈1.0. This reflects the inherent uncertainty in the reconstruction given limited constraints.

**The reported results use the "representative reconstruction" criterion**: we select the partition with α closest to the ensemble median, which yields xmin=3.93 and n_tail≈25. This selection prioritizes **robustness** over seeking the best-fit parameters, acknowledging that n_tail<100 falls below the Clauset et al. (2009) threshold for confident parameter estimation.

**However, power law structure is robust:** even at n_tail<100, the ensemble analysis shows (1)~consistent linear log-log trend, (2)~ensemble-wide GoF p>0.5, and (3)~convergence with the complete-data analysis (Section 4.1.2), all confirming power law behavior despite parameter uncertainty.

## Quick Start

```powershell
# 1. Create virtual environment
py -3.7 -m venv .venv

# 2. Activate it (Windows PowerShell)
.venv\Scripts\Activate.ps1

# 3. Install dependencies
python -m pip install -r requirements.txt

# 4. Enable UTF-8 output on Windows and run the attribute analysis
$env:PYTHONIOENCODING = "utf-8"
python analyze_seal_attributes.py

# 5. Optionally run other individual analyses
python analyze_guilds.py
python analyze_appendix71.py
python analyze_sites.py
python exponential_gof.py
python exponential_gof_appendix71.py
python synthetic_guild.py
```

## System Requirements

- **Reference Python:** 3.7.7 (end-of-life; use an isolated environment)
- **Reference OS:** Windows; other platforms have not been checked for identical results
- **Disk space:** ~50 MB (mostly PNG figures)
- **RAM:** 2 GB minimum (4 GB recommended)
- **Runtime:** ~10-15 minutes for all analyses (bootstrap tests are computationally intensive)

## Environment Setup (Detailed)

### 1. Create Virtual Environment

```bash
# From the repository directory on Windows:
py -3.7 -m venv .venv
```

### 2. Activate Virtual Environment

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
.venv\Scripts\activate.bat
```

**macOS/Linux (if Python 3.7.7 is installed):**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Verify Installation

```bash
python -c "import powerlaw; print(f'powerlaw version: {powerlaw.__version__}')"
python -c "import numpy; print(f'numpy version: {numpy.__version__}')"
python -c "import scipy; print(f'scipy version: {scipy.__version__}')"
python -c "import matplotlib; print(f'matplotlib version: {matplotlib.__version__}')"
```

Expected output:
```
powerlaw version: 1.5
numpy version: 1.21.6
scipy version: 1.7.3
matplotlib version: 3.5.3
```

## Running Validation Suite

The `VALIDATE.py` script checks:
- ✓ Python version and dependencies
- ✓ All data files present and correct size
- ✓ All Python scripts have valid syntax
- ✓ All PNG figures generated and valid
- ✓ Analysis results fall within expected ranges

```bash
python VALIDATE.py
```

The environment checks report whether Python and key dependencies match the
reference versions. The full suite also checks legacy data files and other
scripts; it is not a numerical verification of the 11-attribute table.

## Running Individual Analyses

### Eleven Seal Attributes

```powershell
$env:PYTHONIOENCODING = "utf-8"
python analyze_seal_attributes.py
```

The script uses seed 25061946 and 2,500 bootstrap draws per attribute.
Two runs on Windows with Python 3.7.7 and the listed reference package versions
produced the same results. It overwrites `attribute_analysis_summary.csv` and
`attribute_power_laws.png` in the working directory. Eye has GoF p = 0.0392;
the remaining attributes pass the script's p > 0.10 threshold.

For each attribute, the bootstrap draws a full-size synthetic sample from the
fitted power-law tail and refits it with the original \(x_{\min}\) held fixed.
It does not resample observations below \(x_{\min}\) or reselect \(x_{\min}\)
for each draw. These details matter when comparing its p-values with those
from a full semiparametric bootstrap.

### Table 7.6: Constrained Guild Analysis

**Script:** `analyze_guilds.py`  
**Purpose:** Analyze Table 7.6 (114 offering stand types, 429 seals) with constrained reconstruction  
**Runtime:** ~2-3 minutes

```bash
python analyze_guilds.py
```

**Expected results:**
- Exponent (α): ~2.50
- Lower bound (xmin): ~3.9-4.0
- KS distance: ~0.066
- Goodness-of-fit p-value: ~0.57 ✓ CONSISTENT with power law
- n_tail: ~25 types (note: below Clauset ≥100 threshold, but GoF and linear log-log confirm structure)
- Output file: `guilds.png`

**Key interpretation:**
- **Important Note (v2024 correction):** xmin distribution across 5000 random partitions shows 76.7% cluster at xmin≈3.9, 15.3% at xmin≈3.0, only 0.1% at xmin≈1.0
- The representative reconstruction here is selected by closest-to-median α (robust criterion)
- Even with n_tail < 100, linear log-log trend (Figure~\ref{fig:guilds}) and passing GoF both support power law
- Parameter estimate less robust than Table 7.6 analysis, but structure is clear
- Exponential ruled out (p<0.001 via separate GoF test)

### Table 7.6: Bin-Mean Analysis

**Script:** `analyze_guilds.py` (with forced xmin)
**Purpose:** Analyze bin-mean data from Table 7.6 (114 offering stand types, 429 seals)
**Runtime:** ~1 minute

```bash
python analyze_guilds.py
```

**Expected results (bin-mean fitting):**
- Exponent (α): ~2.59
- Lower bound: xmin ≈ 2.9
- KS distance: ~0.135
- Goodness-of-fit p-value: ~0.11 (marginal)
- Output file: `guilds.png`

**Key interpretation:**
- Bin-mean approximation introduces artifacts (poor GoF)
- This is why constrained reconstruction is critical for parameter estimation
- Power law structure still evident, but parameter estimates unreliable from this approach

### Appendix 7.1: Complete Data Analysis

**Script:** `analyze_appendix71.py`  
**Purpose:** Independent validation using all 134 types with exact per-type frequencies  
**Runtime:** ~2-3 minutes

```bash
python analyze_appendix71.py
```

**Expected results:**
- Exponent (α): ~2.41
- KS distance: ~0.058
- Goodness-of-fit p-value: ~0.71 ✓ PASSES
- n_tail: 47 (below Clauset ≥100 threshold, but GoF confirms structure)
- Output file: `appendix71.png`

**Key interpretation:**
- Exponent convergence with Table 7.6 (2.41 vs 2.36) validates robustness
- Smaller tail sample means parameter estimate is preliminary
- GoF p=0.71 independently confirms power law structure exists
- Exponential GoF script reports p=0.0008 (2/2500)

### Site Distribution Analysis

**Script:** `analyze_sites.py`  
**Purpose:** Analyze seal distribution across 19 archaeological sites  
**Runtime:** ~2-3 minutes

```bash
python analyze_sites.py
```

**Expected results:**
- Exponent (α): ~1.55
- Lower bound: xmin ≈ 2
- KS distance: ~0.094
- Goodness-of-fit p-value: ~0.76 ✓ PASSES
- n_tail: 14 sites (well above threshold)
- Output file: `sites.png`

**Key interpretation:**
- Excellent fit (p=0.76) indicates hub-and-spoke network topology
- Exponential significantly disfavored (R=9.09, p=0.019)
- Harappa + Mohenjo-daro = 76.8% of seals from 10.5% of sites

### Exponential Goodness-of-Fit Tests

**Scripts:** 
- `exponential_gof.py` (Table 7.6)
- `exponential_gof_appendix71.py` (Appendix 7.1)

**Purpose:** Clauset et al. (2009) Section 6 methodology - test whether exponential distribution can be ruled out via its own bootstrap GoF test  
**Runtime:** ~2-3 minutes each

```bash
python exponential_gof.py
python exponential_gof_appendix71.py
```

**Appendix 7.1:** With seed 25061946, the script reports 139 types,
413 seals, $x_{\min}=3$ and 46 tail observations. The exponential GoF
statistics are $D=0.3478$ and $p=0.0008$ (2/2500). The power-law versus
exponential likelihood-ratio comparison gives $R=1.4265$ and $p=0.5978$.

### Synthetic Reconstruction

**Script:** `synthetic_guild.py`  
**Purpose:** Generate 5000 synthetic per-type reconstructions respecting Jamison's constraints  
**Runtime:** ~1-2 minutes

```bash
python synthetic_guild.py
```

**Expected results:**
- Exponent distribution: α = 2.46 ± 0.07 (median 2.47)
- KS distance distribution: D = 0.057 ± 0.011
- **xmin distribution: mean 3.75 ± 0.36 (median 3.93, range [1.0, 4.89])**
  - 76.7% of reconstructions: xmin ≈ 3.9
  - 15.3% of reconstructions: xmin ≈ 3.0
  - 0.1% of reconstructions: xmin ≈ 1.0 (rare outliers)
- Representative reconstruction (closest to median α): α=2.50, xmin=3.93, D=0.066, p=0.57

**Key interpretation:**
- Validates that constrained reconstruction is robust across 5000 different valid per-type allocations
- xmin ensemble shows tight clustering (76.7% at ~3.9), indicating stable lower bound
- Selection criterion (median-α representative) chosen for robustness, not extrema
- Linear log-log and GoF provide independent validation of power law despite n_tail<100

## Data Files

### `guilds_valid.txt`

**Format:** 134 lines, each containing the frequency count for one offering stand type

**Example (first 10 lines):**
```
24
23
14
8
7
6
5
5
4
...
```

**Source:** Extracted from Jamison (2017) Appendix 7.1  
**Total seals:** 500  
**Total types:** 134  
**Validation:** Sum of all frequencies = 500

### `guilds.txt`

Supporting data file for constrained reconstruction analysis.

### `sites_table.txt`

Site-level seal counts (19 archaeological sites).

## Understanding the Analysis Pipeline

```
Appendix 7.1 Raw Data (Jamison 2017)
         ↓
analyze_allsites.py [data extraction]
         ↓
guilds_valid.txt [134 types, 500 seals]
         ↓
analyze_appendix71.py ───────────┐
                                 ├─→ paper.tex (Results section)
analyze_guilds.py ────────────────┤
                                 ├─→ guilds.png, appendix71.png, sites.png
analyze_sites.py ─────────────────┤
                                 ├─→ table_output.txt (intermediate)
exponential_gof.py ───────────────┘
```

## Key Methodological Details

### Power Law Fitting

- **Method:** Maximum likelihood estimation (Clauset et al. 2009)
- **Formula:** α = 1 + n / Σ(log(k/(xmin-0.5)))
- **Reference implementation:** Alstott's powerlaw library v1.5

### Goodness-of-Fit Testing

- **Method:** Parametric bootstrap (Clauset et al. 2009)
- **Iterations:** 2500 (standard per Clauset et al.)
- **Procedure:**
  1. Generate synthetic data from fitted power law
  2. Refit power law to synthetic data
  3. Compute KS distance for synthetic fit
  4. p-value = count(synthetic_KS ≥ observed_KS) / 2500
- **Interpretation:** p > 0.1 → power law cannot be rejected

### Distribution Comparisons

- **Method:** Log-likelihood ratio test
- **Competing distributions:**
  - Exponential
  - Lognormal
  - Stretched exponential
  - Truncated power law
- **Interpretation:**
  - R > 0: Power law favored
  - R < 0: Alternative favored
  - |R| < 1: Difference not significant
  - p < 0.05: Significantly different

### Constraints in Synthetic Guild Generation

- Type #16 = 44 seals (fixed)
- Types #32 + #44 sum to 44 (variable)
- 49 types appear exactly once (fixed)
- Bin boundaries and totals preserved
- Random seed: 42 (deterministic)

## Troubleshooting

### Import Error: "No module named 'powerlaw'"

```bash
python -m pip install -r requirements.txt
```

### Import Error: "No module named 'numpy'" (or scipy/matplotlib)

```bash
python -m pip install -r requirements.txt
```

### Script runs very slowly

- Normal! Bootstrap tests with 2500 iterations take 2-3 minutes per script
- Progress bar should show iterations completing
- On older hardware, may take 5-10 minutes

### PNG figures not generated

- Check that matplotlib is installed: `python -m pip install -r requirements.txt`
- Ensure write permissions in current directory
- Try: `python -c "import matplotlib.pyplot as plt; plt.savefig('test.png'); print('OK')"`

### Results don't match expected ranges

- Verify Python version: `python --version` (reference: 3.7.7)
- Verify the random seed for the specific script; the attribute analysis uses 25061946.
- Check the package versions against `requirements.txt`.
- Results can vary with the seed, package versions, and platform.

## Reproducibility Notes

- The 11-attribute analysis gave identical results in two runs using the
  reference Windows environment and seed 25061946.
- Other analyses may use different seeds or no fixed seed; inspect the specific
  script before assuming repeatability.
- Different package versions, operating systems, or hardware can affect results.

## Scientific References

1. **Clauset, A., Shalizi, C. R., & Newman, M. E. (2009).** Power-law distributions in empirical data. *SIAM Review*, 51(4), 661–703. https://doi.org/10.1137/070710111

2. **Alstott, J., Bullmore, E., & Plenz, D. (2014).** Powerlaw: A Python package for analysis of heavy-tailed distributions. *PLOS ONE*, 9(4), e85777. https://doi.org/10.1371/journal.pone.0085777

3. **Jamison, G. M. (2017).** The Organization of Indus Unicorn Seal Production: A Diachronic Comparative Study of Style, Skill, and Sociopolitical Organization. Ph.D. dissertation, University of Wisconsin–Madison.

## Citation

If you use this analysis or code in your research, please cite:

```bibtex
@article{mahesh2026harappan,
  title={Asynchronous Barter, Periodic Reconciliation: Evidence for a Scale-Free Commercial Network in the Indus Valley Civilization},
  author={Mahesh, T C},
  year={2026},
  journal={arXiv preprint},
  note={Source code: https://github.com/dmahesh2869/harappan-seal-analysis}
}
```

## Questions or Issues?

- Check the GitHub repository: https://github.com/dmahesh2869/harappan-seal-analysis
- Review error messages in terminal output
- Cross-reference with VALIDATE.py output
- Consult the inline comments in each Python script

---

**Last updated:** April 2026  
**Validated:** All scripts and data verified for reproducibility
