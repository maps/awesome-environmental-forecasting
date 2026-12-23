---
name: neuralhydrology
description: NeuralHydrology, config-driven PyTorch training of rainfall-runoff networks. Use when training or evaluating LSTM streamflow models on CAMELS, Caravan or your own basins.
license: CC0-1.0
metadata:
  package: pypi:neuralhydrology
  version: "1.13.0"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install neuralhydrology`. The conda environment files are gone since 1.13; for a clone, run `uv sync`. Everything is set in a YAML file, and the same runs start from the shell with `nh-run train --config-file config.yml`.

```python
from pathlib import Path
from neuralhydrology.nh_run import start_run, eval_run

start_run(config_file=Path("config.yml"), gpu=-1)     # -1 is CPU
# newest run; folder names start with the day, so sorting by name picks the wrong one
run_dir = max(Path("runs").glob("demo*"), key=lambda p: (p / "config.yml").stat().st_mtime)
eval_run(run_dir=run_dir, period="test", gpu=-1)      # writes test_metrics.csv
```

For your own basins set `dataset: generic` and `data_dir`, with one `time_series/<basin_id>.nc` per basin (coordinate `date`, gaps as NaN) and optional `attributes/*.csv`. The `*_basin_file` keys point to text files with one basin id per line, and dates are written `dd/mm/yyyy`.

1.13 adds `early_stopping` (needs `validate_every: 1`), an xLSTM model (install `xlstm` separately), and `neuralhydrology.datasetzoo.register_dataset(key, cls)`, so a custom dataset class no longer needs a fork. Since 1.12 a batch holds dynamic inputs as a dictionary of tensors, which breaks older custom models that expect one `x_d` tensor. Hourly frequency is `1h`, lower case.

Docs: https://neuralhydrology.readthedocs.io
