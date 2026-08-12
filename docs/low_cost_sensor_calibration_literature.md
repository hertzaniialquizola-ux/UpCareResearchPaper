# Low-Cost PM2.5 Sensor Calibration — Literature Review

Prepared 2026-08-12, before UP CARe sensor data access is confirmed. Purpose: know
the standard calibration approaches going in, so the analysis design isn't built
from scratch once real sensor data arrives.

## The core problem these papers all address

Low-cost optical PM2.5 sensors (the kind UP CARe's 36-sensor network almost
certainly uses — this is the same sensor class as PurpleAir, Clarity Node, and
similar networks) are known to systematically over- or under-read relative to
reference-grade (FEM/FRM) monitors, mainly because:
- **Relative humidity (RH)** causes hygroscopic growth of particles, inflating
  optical scattering readings, especially above ~50-60% RH — a serious issue for
  a tropical, high-humidity country like the Philippines.
- **Particle composition/size distribution** differs by source (biomass burning,
  vehicle exhaust, dust) and low-cost optical sensors aren't equally sensitive
  across sizes, so calibration derived in one location/season doesn't always
  transfer cleanly to another.
- **Temperature** and manufacturing variability between individual sensor units
  also contribute smaller systematic biases.

## Established calibration approaches, roughly in order of complexity

**1. Simple linear regression (sensor vs. reference)**
Fit `PM2.5_reference = a + b * PM2.5_sensor` at collocated sites, apply the
correction to all sensor readings. Cheapest, most common baseline; works
reasonably when RH is fairly stable, degrades when it isn't.

**2. Multi-linear regression (MLR) with RH and/or temperature**
`PM2.5_reference = a + b * PM2.5_sensor + c * RH + d * Temp`. This is the most
common "good practice" correction in the field-deployment literature (e.g. the
Accra, Ghana intercomparison study and the Uganda urban/rural study below) — it
directly targets the RH-driven bias that's most likely to matter for Philippine
conditions.

**3. Site-specific vs. universal correction factors**
The industrial-vs-non-industrial US comparison study found correction factors
differ meaningfully by site type/source mix — a single national correction
factor can misrepresent bias at any individual site. Relevant here: the UP CARe
network spans diverse Philippine environments (urban/rural, coastal, high vs.
low biomass-burning), so a single Philippines-wide correction factor should be
treated as a simplification worth testing against site-specific ones if there
are enough collocated comparison points to support it.

**4. Machine learning calibration (random forest, gradient boosting, etc.)**
Recent work uses ML models (inputs: sensor PM2.5 + RH + temp + sometimes time-of-day
or season) to capture nonlinear bias patterns MLR misses. Improves accuracy but
needs substantially more collocated training data than linear/MLR approaches —
likely a stretch goal rather than a first-pass method given the ~12-week
timeline, unless UP CARe already has a large collocated dataset.

## What this means for the UP CARe project specifically

- **Best-case scenario**: UP CARe already collocated some of their 36 sensors
  with an EMB reference station or ran their own factory/field calibration —
  ask this directly in the outreach follow-up. If so, the validation project
  becomes an *independent check* of their existing correction, not a from-scratch
  calibration — a smaller, more bounded task well suited to a 12-week window.
- **If no calibration exists yet**: the MLR-with-RH approach (item 2 above) is
  the realistic scope for STS 2027 — it's well-precedented, doesn't require ML
  infrastructure, and directly reuses the ground-vs-satellite comparison
  methodology already built for the Davao PM2.5 paper (adding RH as a
  predictor is a small extension, not a new pipeline).
- **RH is the single most important covariate to secure** alongside whatever
  sensor PM2.5 data UP CARe shares — if their data export doesn't include RH,
  it needs to be requested specifically, or pulled from a separate weather data
  source (e.g., PAGASA stations or a reanalysis product) for the same sites/times.
- **ACAG satellite PM2.5** (already in `scripts/download_acag_pm25.py`) is a
  reasonable comparison point where no ground reference monitor exists nearby,
  though satellite products validate area-averaged exposure, not point sensor
  accuracy — worth stating clearly as a limitation if reference monitors turn
  out to be sparse or nonexistent near sensor sites.

## Sources

- [Calibration of PurpleAir low-cost particulate matter sensors](https://amt.copernicus.org/articles/17/6735/2024/amt-17-6735-2024.pdf) — Atmospheric Measurement Techniques, 2024
- [Site-Specific Calibration of Low-Cost PM2.5 Monitors in the US: Industrial vs. Non-Industrial Communities](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021805/) — PMC
- [Calibration of low-cost sensor data for ambient PM2.5 monitoring across urban and rural settings in South Central Uganda](https://www.sciencedirect.com/science/article/pii/S1309104225001825) — ScienceDirect
- [Low-Cost Sensor Performance Intercomparison, Correction Factor Development, and 2+ Years of Ambient PM2.5 Monitoring in Accra, Ghana](https://pubs.acs.org/doi/10.1021/acs.est.2c09264) — Environmental Science & Technology
- [Low-cost PM2.5 sensors can help identify driving factors of poor air quality and benefit communities](https://www.sciencedirect.com/science/article/pii/S2405844023070846) — ScienceDirect
- [Machine Learning Calibration of Low-Cost Sensor PM2.5 data](https://www.researchgate.net/publication/385606551_Machine_Learning_Calibration_of_Low-Cost_Sensor_PM_25_data) — ResearchGate

## ACAG satellite PM2.5 data access (for download_acag_pm25.py)

- [ACAG SatPM2.5 Archive](https://sites.wustl.edu/acag/datasets/surface-pm2-5-archive/) — dataset home, Washington University in St. Louis
- [SatPM2.5 on AWS Open Data Registry](https://registry.opendata.aws/surface-pm2-5-v6gl/) — public S3 bucket `satpmdata`, no AWS account needed (`--no-sign-request`)
- [S3 bucket browser](http://satpmdata.s3-website-us-east-1.amazonaws.com/) — browsable file listing
