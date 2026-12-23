---
name: granite-tsfm
description: Granite TSFM, IBM's small pretrained time-series models (TTM, PatchTST-FM, FlowState). Use when forecasting quickly on a CPU, fine-tuning a tiny model, or choosing a current Granite checkpoint.
license: CC0-1.0
metadata:
  package: pypi:granite-tsfm
  version: "0.3.12"
  checked: "2026-12-23"
  example: ran
---

The import name is `tsfm_public`. Current checkpoints are `ibm-granite/granite-timeseries-ttm-r3` for speed on a CPU and `ibm-granite/granite-timeseries-patchtst-fm-r2` (385M parameters, 1.5 GB) for accuracy. `ibm-granite/granite-timeseries-ensemble-r1` pools four Granite models through `QuantileEnsembleForecaster`, imported from `tsfm_public.models.ensemble.modeling_ensemble`.

TTM weights live in separate revisions per context and horizon, so load them with `get_model`. It returns the nearest match: asking for 512 steps of context gave a 768-step model here, so read `model.config.context_length` and supply exactly that much history. Given a longer table, the pipeline forecasts from every possible start date and returns all of those forecasts. TTM-R3 also returns quantile columns such as `flow_q0.9`. The package pins `scikit-learn<1.8` and `torch>=2.10,<2.12`; use a separate environment.

```python
# pip install granite-tsfm
import numpy as np, pandas as pd
from tsfm_public import TimeSeriesForecastingPipeline
from tsfm_public.toolkit.get_model import get_model

df = pd.DataFrame({"date": pd.date_range("2025-01-01", periods=1000, freq="h"),
                   "flow": np.sin(np.arange(1000) / 24 * 6.28)})
model = get_model("ibm-granite/granite-timeseries-ttm-r3", context_length=512, prediction_length=48)
pipe = TimeSeriesForecastingPipeline(model, id_columns=[], timestamp_column="date",
                                     target_columns=["flow"], freq="h", explode_forecasts=True)
fc = pipe(df.tail(model.config.context_length))   # the 48 hours after the last date
```

Docs: https://github.com/ibm-granite/granite-tsfm/wiki
