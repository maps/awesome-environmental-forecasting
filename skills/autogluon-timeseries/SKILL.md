---
name: autogluon-timeseries
description: AutoGluon-TimeSeries, which fits, scores and combines statistical and pretrained forecasters in one call. Use when you want a strong probabilistic baseline for many related series without choosing a model.
license: CC0-1.0
metadata:
  package: pypi:autogluon.timeseries
  version: "1.6.4"
  checked: "2026-12-23"
  example: ran
---

Version 1.6.0 adds the Toto-2 pretrained model and puts it in the main presets. `presets="medium_quality"` is the light one, and `high_quality` and `best_quality` take longer. `chronos2` runs Chronos-2 alone. Pretrained weights download on first use.

Saved predictors from older versions do not load, so refit them. Repeated `predict()` calls now recompute, because caching is off by default. New metrics include `MQL` and `BIAS`. Scores are shown negated, so higher is better. `export_model()` writes a pretrained model you have fine-tuned, such as Chronos-2, so that it loads without AutoGluon; other model types raise an error.

Series need a regular time step. Known future drivers go in `known_covariates_names` when you create the predictor, and their future values in `predict(known_covariates=...)`. Leave the last window out of `fit()` and score it with `leaderboard()`.

```python
# pip install autogluon.timeseries
import numpy as np, pandas as pd
from autogluon.timeseries import TimeSeriesDataFrame, TimeSeriesPredictor

df = pd.DataFrame({"item_id": np.repeat(["a", "b"], 200),
                   "timestamp": np.tile(pd.date_range("2025-01-01", periods=200), 2),
                   "target": np.random.rand(400).cumsum()})
data = TimeSeriesDataFrame.from_data_frame(df)
train, test = data.train_test_split(14)
predictor = TimeSeriesPredictor(prediction_length=14, eval_metric="WQL").fit(
    train, hyperparameters={"SeasonalNaive": {}, "Theta": {}, "Toto2": {"model_path": "Toto-2.0-4m"}},
    time_limit=300)
print(predictor.leaderboard(test))
forecast = predictor.predict(train)              # mean and quantile columns 0.1 to 0.9
```

Docs: https://auto.gluon.ai/stable/tutorials/timeseries/index.html
