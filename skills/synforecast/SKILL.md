---
name: synforecast
description: SynForecast, Nixtla's generator of synthetic time-series panels. Use when testing a forecasting pipeline without real data, augmenting short training series, or building a pretraining set.
license: CC0-1.0
metadata:
  package: pypi:synforecast
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

Output is a dataframe with `unique_id`, `ds` and `y`, ready for StatsForecast, MLForecast or NeuralForecast. `generate_series` draws from a mix of generators; import one from `synforecast.generators` to control the process, for example a seasonal period.

For augmentation in 0.2.0 use `SynAugment`, with methods `augment`, `mbb`, `dba` and `mixup`. The README on GitHub describes unreleased classes such as `FitAndSimulate` and `CovariateEffects`; importing them from the PyPI version fails. Augmented frames contain the original series as well as the new ones, which get ids like `0_mbb_0`; pass `include_original=False` to `mbb`, `dba` or `mixup` to leave the originals out. Augment the training split only. The project is alpha, and the same seed can give different series after an upgrade.

```python
# pip install synforecast
from synforecast import SynAugment, generate_series
from synforecast.generators import SeasonalGenerator

panel = generate_series(n_series=100, freq="D", min_length=100, max_length=100, seed=42)
weekly = SeasonalGenerator(min_length=365, max_length=365, freq="D", seasonality_period=7,
                           seasonality_amplitude=10.0, seed=42).generate(n_series=20)
more = SynAugment(seed=42).mbb(weekly, n_augment=2, seasonal_period=7)
```

Docs: https://nixtlaverse.nixtla.io/synforecast/
