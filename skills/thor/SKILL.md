---
name: thor
description: THOR, an ESA-funded Earth observation backbone for Sentinel-1, -2 and -3 from 10 m to 1 km. Use when fusing Sentinel-3 with finer sensors, or when labels are few and you want to choose the patch size.
license: CC0-1.0
metadata:
  package: github:FM4CS/thor_terratorch_ext
  version: "0.3.0"
  checked: "2026-12-23"
  example: ran
---

THOR loads through TerraTorch with the `thor_terratorch_ext` extension. Smaller patches give finer features at more compute, and you choose the size when you build the model. Backbones are `thor_v1_tiny`, `thor_v1_small`, `thor_v1_base` and `thor_v1_large`. The PyPI package called `thor` is an unrelated command-line tool.

A plain install fails on import today: the extension pins `terratorch==1.2.5`, which needs an older `torchgeo` and `torch`. Use a separate environment with the two pins below. `ground_cover` is the image width in metres (pixels times resolution). Pass bands as one tensor in the order of `model_bands`. The output is a list with one token tensor per layer. The older `input_params` argument is deprecated.

```python
# pip install "git+https://github.com/FM4CS/thor_terratorch_ext" "torch<2.14" "torchgeo<0.9"
import torch
import thor_terratorch_ext  # registers the backbones
from terratorch import BACKBONE_REGISTRY

model = BACKBONE_REGISTRY.build("thor_v1_tiny", pretrained=True, ground_cover=2880, patch_sizes=8,
                                model_bands=["BLUE", "GREEN", "RED", "VV", "VH"]).eval()
with torch.no_grad():
    layers = model(torch.randn(1, 5, 288, 288))   # layers[-1]: (1, tokens, 192)
```

Docs: https://github.com/FM4CS/thor_terratorch_ext
