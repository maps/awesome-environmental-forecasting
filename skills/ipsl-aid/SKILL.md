---
name: ipsl-aid
description: IPSL-AID, PyTorch diffusion models that downscale ERA5-type climate fields, with a companion bias-correction command. Use when you have GPUs and want to train a generative downscaling model on your own fields.
license: CC0-1.0
metadata:
  package: github:kardaneh/IPSL-AID
  version: "0.1.0"
  checked: "2026-12-23"
  example: read
---

Expect to train it yourself: the repository holds no trained weights, and the authors tested training on four A100 GPUs. The licence is CC-BY-NC-SA-4.0, so commercial use needs the authors' permission.

The first commands in the quickstart use `--mode`, `--data_dir` and `--checkpoint`, which the parser lacks. Use `--run_type`, `--datadir` and `--load_checkpoint_name`, as in its argument table. Input is ERA5 at 0.25° in NetCDF, plus a constants file with `z` and `lsm`. Inference needs `--inference_type sampler` for an ensemble; the default, `direct`, gives one deterministic field. On a SLURM cluster, edit and run `./setup_ipsl_aid`, which writes the batch script. `aid-bc` runs quantile-mapping or optimal-transport bias correction.

```sh
git clone https://github.com/kardaneh/IPSL-AID.git
cd IPSL-AID
uv venv --python=python3.11
source .venv/bin/activate
uv pip install -e .
ipsl-aid --run_type train --datadir ./data --save_model true \
  --varnames_list VAR_2T --normalization_types VAR_2T=standard --units_list K \
  --constant_varnames_file ERA5_const_sfc_variables.nc \
  --year_start 2015 --year_end 2019 --year_start_test 2020 --year_end_test 2020 \
  --in_channels 1 --cond_channels 5 --out_channels 1
```

Docs: https://ipsl-aid.readthedocs.io/en/latest/quickstart.html
