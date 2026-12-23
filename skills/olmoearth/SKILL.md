---
name: olmoearth
description: OlmoEarth, Ai2's foundation models for Sentinel-1, Sentinel-2 and Landsat. Use when computing or fine-tuning features from your own image time series, or picking between its v1 to v1.3 weights.
license: CC0-1.0
metadata:
  package: pypi:olmoearth-pretrain
  version: "0.1.3"
  checked: "2026-12-23"
  example: ran
---

If annual features at 10 m are enough, read the published v1.3 embeddings instead of running the model. To run it, start from v1.2 (Nano, Tiny, Small, Base); v1.3 exists only as Base and is built for embeddings. The v1 weights in most examples need about three times the compute.

```python
# pip install olmoearth-pretrain
import torch
from olmoearth_pretrain.datatypes import MaskedOlmoEarthSample, MaskValue
from olmoearth_pretrain.model_loader import ModelID, load_model_from_id
model = load_model_from_id(ModelID.OLMOEARTH_V1_2_NANO)
sample = MaskedOlmoEarthSample(
    sentinel2_l2a=torch.randn(1, 32, 32, 2, 12),               # batch, h, w, time, band; normalised
    sentinel2_l2a_mask=torch.ones(1, 32, 32, 2, 1) * MaskValue.ONLINE_ENCODER.value,
    timestamps=torch.tensor([[[15, 5, 2025], [15, 7, 2025]]]))  # day, month from 0, year
with torch.no_grad():
    out = model.encoder(sample, fast_pass=True, patch_size=4)
features = out["tokens_and_masks"].sentinel2_l2a.mean(dim=[3, 4])   # (1, 8, 8, 128)
```

The mask's last axis is 1 from v1.1 on; it was 3 in v1. Months run 0 to 11. Scale real images with `Normalizer(Strategy.COMPUTED)` and the band order in `Modality.SENTINEL2_L2A.band_order`.

Release 0.1.3 has no `ModelID` for v1.3. Download `allenai/OlmoEarth-v1_3-Base` and pass the folder to `load_model_from_path()`. The licence forbids military, surveillance and resource-extraction uses.

Docs: https://github.com/allenai/olmoearth_pretrain/blob/main/docs/Inference-Quickstart.md
