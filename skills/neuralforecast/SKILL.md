---
name: neuralforecast
description: NeuralForecast, Nixtla's neural forecasting models with one interface. Use when training NHITS, TFT or similar, tuning Auto models on GPUs, or loading checkpoints saved before 3.3.
license: CC0-1.0
metadata:
  package: pypi:neuralforecast
  version: "3.4.1"
  checked: "2026-12-23"
  example: ran
---

Since 3.2.0 the Auto models reject `cpus=` and `gpus=` with a `TypeError`. Pass `ray_options=RayOptions(gpus=1)`, imported from `neuralforecast.auto`; keep it at one GPU per trial and let Ray spread the trials.

Since 3.3.0 `save` writes safetensors and JSON, and `load` refuses an older folder if it holds `dataset.pkl`, which `save` wrote by default. Convert one with `python -m neuralforecast.migrate ./old_checkpoints/`, or pass `allow_pickle=True` if you trust it. Remote paths need `trust_remote=True`, and custom losses must be registered with `register_loss` in the loading process too. `TimeLLM` can no longer be saved. Training length is `max_steps`, counted in batches.

```python
# pip install neuralforecast
from neuralforecast import NeuralForecast
from neuralforecast.models import NHITS
from neuralforecast.utils import AirPassengersDF

nf = NeuralForecast(models=[NHITS(h=12, input_size=24, max_steps=100)], freq="ME")
nf.fit(df=AirPassengersDF)
fc = nf.predict()
nf.save("checkpoints", overwrite=True)
nf = NeuralForecast.load("checkpoints")
```

Docs: https://nixtlaverse.nixtla.io/neuralforecast/
