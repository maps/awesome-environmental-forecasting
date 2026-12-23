---
name: foundationforecast
description: FoundationForecast, one Python API over about 20 pretrained forecasting models. Use when comparing Chronos, TimesFM, Toto, TiRex, T0, Timestral and others on your data, or cross-validating them together.
license: CC0-1.0
metadata:
  package: pypi:foundationforecast
  version: "0.1.26"
  checked: "2026-12-23"
  example: ran
---

Pass a dataframe with `unique_id`, `ds` and `y`; `forecast`, `cross_validation` and `detect_anomalies` then run every model and return one column per alias. Known-future covariates go in `X_df`, and only some models use them.

Name each checkpoint with `repo_id`. The defaults can be old: `Chronos()` loads `amazon/chronos-t5-large`, so write `repo_id="amazon/chronos-3-small"`. Point-only models such as Kumo raise on `level` unless you pass `prediction_intervals=ConformalIntervals(...)`. The package is Apache-2.0, but each model keeps its own licence: TimesFM 3.0, TimeH2O, ChakraTS, Moirai, Tabby, recent TabPFN and the default PatchTST-FM weights are non-commercial. The install pulls the libraries of most models, so give it a separate environment.

```python
# pip install foundationforecast
import numpy as np, pandas as pd
from foundationforecast import FoundationForecast
from foundationforecast.models import Chronos, Toto

df = pd.DataFrame({"unique_id": "a", "ds": pd.date_range("2024-01-01", periods=400),
                   "y": np.sin(np.arange(400) / 7 * 6.28)})
ff = FoundationForecast(models=[Chronos(repo_id="amazon/chronos-3-tiny", alias="Chronos3"),
                                Toto(repo_id="Datadog/Toto-2.0-4m", alias="Toto")])
fc = ff.forecast(df, h=14, freq="D", level=[80])
cv = ff.cross_validation(df, h=14, freq="D")
```

Docs: https://docs.timecopilot.dev/foundationforecast/
