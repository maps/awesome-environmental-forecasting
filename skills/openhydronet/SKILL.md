---
name: openhydronet
description: OpenHydroNet, Google's open code and weights for the river model behind Flood Hub. Use when training, fine-tuning or running daily streamflow forecasts up to 7 days ahead on Caravan-style basins.
license: CC0-1.0
metadata:
  package: github:google-research/flood-forecasting
  version: "1.14.0"
  checked: "2026-12-23"
  example: ran
---

A fork of NeuralHydrology for forecast sequences. The Python package is `googlehydrology` and the command is `run`. It is not on PyPI. Forcings come from the public bucket `gs://caravan-multimet/v1.1` without a login.

Version 1.13.0 fixed a one-day shift between forecast inputs and target flow. Use weights trained with 1.13.0 or later with code from 1.13.0 or later. The global weights in `pretrained-models/google-floodhub-settings-110-epochs` saw all of 1982 to 2023, so any skill score on those years is in-sample. Fine-tune them through `base_run_dir`, or test on later years or held-out basins.

Before the first run, edit the `~/flood-forecasting` paths in the run's `config.yml`. This run worked with `statics_data_dir` and `targets_data_dir` set to `tutorial/Caravan-zarr`, `dynamics_data_dir` to `gs://caravan-multimet/v1.1`, and three months of test dates. A negative `--gpu` runs on the CPU. Results land in `test/model_epochNNN/test_results.zarr`. Since 1.14.0, `--assimilate` corrects forecasts with recent gauge readings and needs an `assimilation_config` block.

```bash
git clone https://github.com/google-research/flood-forecasting && cd flood-forecasting
conda env create -f environments/environment_cpu.yml -n googlehydrology
conda activate googlehydrology && pip install -e .
run infer --run-dir tutorial/model-runs/5-basin-example --gpu -1
```

Docs: https://openhydronet.readthedocs.io/
