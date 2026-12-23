---
name: chronos
description: Chronos, Amazon's pretrained forecasters. Use when making zero-shot forecasts with covariates from a dataframe, forecasting a horizon's peak or total, or updating Chronos-2, Bolt or T5 code.
license: CC0-1.0
metadata:
  package: pypi:chronos-forecasting
  version: "3.0.0"
  checked: "2026-12-23"
  example: ran
---

Use `Chronos3Pipeline` with `amazon/chronos-3-{tiny,mini,small,base,large}` (25M to 1.5B parameters). The authors recommend it over Chronos-2, Bolt and T5; tiny, mini and small suit a CPU, base and large need a GPU.

`predict_df` takes history in `df` and known covariates in `future_df` without the target column. In Chronos-3 `cross_learning` defaults to `True`, so series in one call inform each other; pass `cross_learning=False` for independent forecasts. `aggregation="sum"`, `"max"` or `"min"` forecasts that statistic over the horizon. For `Chronos2Pipeline` with a list of dicts, every dict needs the same covariate keys and target count since 2.3.0.

```python
# pip install "chronos-forecasting>=3.0"
import numpy as np, pandas as pd
from chronos import Chronos3Pipeline

pipe = Chronos3Pipeline.from_pretrained("amazon/chronos-3-tiny", device_map="cpu")
df = pd.DataFrame({"id": "a", "timestamp": pd.date_range("2025-01-01", periods=224),
                   "target": np.sin(np.arange(224) / 7), "rain": np.random.rand(224)})
pred = pipe.predict_df(df[:200], future_df=df[200:].drop(columns="target"), prediction_length=24,
                       quantile_levels=[0.1, 0.5, 0.9], id_column="id", cross_learning=False)
```

Docs: https://amazon-science.github.io/chronos-forecasting/latest/chronos-3/quickstart/
