---
name: neural-lam
description: neural-lam, graph neural weather models for a limited area. Use when training Graph-LAM or Hi-LAM on regional data, or updating code that uses `create_graph` or `ARModel`.
license: CC0-1.0
metadata:
  package: pypi:neural-lam
  version: "0.7.0"
  checked: "2026-12-23"
  example: ran
---

You need a configuration file and a datastore, usually prepared with `mllam-data-prep`; a small DANRA example sits in the repository under `tests/datastore_examples/mdp/danra_100m_winds`.

```bash
pip install neural-lam
export WANDB_MODE=offline
python -m neural_lam.create_graph_with_wmg --config_path config.yaml --archetype keisler --name keisler
python -m neural_lam.train_model --config_path config.yaml --model graph_lam --graph keisler \
    --epochs 1 --logger_run_name first
python -m neural_lam.train_model --config_path config.yaml --model graph_lam --graph keisler \
    --eval test --load runs/first/checkpoints/min_val_loss.ckpt
```

`create_graph_with_wmg` replaces `neural_lam.create_graph`, which is deprecated. The archetypes are `keisler`, `graphcast` and `hierarchical`; `hi_lam` and `hi_lam_parallel` need the last. Version 0.7.0 contains the Graph-EFM ensemble classes, but `train_model` cannot train them yet. Checkpoints, logs and plots now share `runs/<name>/`.

In Python, `ARModel` is split into a forecasting module, a forecaster and a `StepPredictor`; to add an architecture, subclass `StepPredictor`. `WeatherDataset` lost its `standardize` argument, since scaling moved to the GPU. The online docs follow the main branch and mention `neural_lam.api`, which 0.7.0 lacks.

If the example data fails with "Timeout context manager should be used inside a task", delete `simplecache::` from the paths in its datastore file.

Docs: https://mllam.github.io/neural-lam/
