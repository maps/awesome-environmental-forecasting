---
name: ace2-5-era5
description: ACE2.5-ERA5, Ai2's stochastic climate emulator weights. Use when running calibrated atmosphere ensembles over days to centuries from prescribed sea surface temperature, or replacing ACE2-ERA5.
license: CC0-1.0
metadata:
  package: hf:allenai/ACE2.5-ERA5
  version: "2.5"
  checked: "2026-12-23"
  example: ran
---

This replaces the deterministic ACE2-ERA5 with a tenth of the parameters, and it steps one day at a time instead of six hours. Pick `ace2.5-era5.tar` (1°, daily), `ace2.5-era5-4deg.tar` (4°, daily, five times faster) or `ace2.5-era5-6h.tar` (1°, 6-hourly, better for medium-range weather).

```bash
pip install fme "torch<2.16" && hf download allenai/ACE2.5-ERA5 ace2.5-era5-4deg.tar --local-dir .
cat > run.yaml <<'EOF'
experiment_dir: out
checkpoint_path: ace2.5-era5-4deg.tar
n_forward_steps: 365          # days for the daily models
n_ensemble_per_ic: 10
initial_condition: {path: ic.nc}
forcing_loader: {dataset: {data_path: forcing/}}
data_writer: {save_prediction_files: false, save_monthly_files: false, files: [{label: daily}]}
logging: {log_to_screen: true, log_to_wandb: false, log_to_file: true}
EOF
python -m fme.ace.inference run.yaml
```

`ic.nc` holds every prognostic field as (sample, lat, lon) plus `time(sample)`. The forcing folder holds surface temperature, sea ice, land and ocean fractions, `HGTsfc`, `DSWRFtoa` and `global_mean_co2` for every step. Latitudes must match the training grid (Gaussian, not evenly spaced) or the run stops. Cut both files from the ERA5 bucket `allenai/ACE2.5-ERA5-reference-data`. Do not expect it to hold for a doubling of CO2; the authors say so.

Docs: https://huggingface.co/allenai/ACE2.5-ERA5
