---
name: dynamic-world-pytorch
description: Dynamic World in PyTorch, a port of Google's 10 m land-cover model. Use when classifying your own Sentinel-2 L1C scenes offline, or fine-tuning the model outside TensorFlow and Earth Engine.
license: CC0-1.0
metadata:
  package: github:calebrob6/dynamic_world_pytorch
  version: "none"
  checked: "2026-12-23"
  example: ran
---

If you need finished maps, use `GOOGLE/DYNAMICWORLD/V1` in Earth Engine. This port runs the same public model on scenes you hold; its weights are under 1 MB and run on a CPU.

```python
# git clone https://github.com/calebrob6/dynamic_world_pytorch && cd dynamic_world_pytorch
# pip install -r requirements.txt rasterio
import rasterio, torch
from dynamic_world import CLASS_NAMES, DynamicWorld
from inference import normalize_sentinel2
model = DynamicWorld.from_pretrained("weights/dynamic_world.pt")
stack = rasterio.open("s2_l1c.tif").read().astype("float32")     # B2 B3 B4 B5 B6 B7 B8 B11 B12
x = torch.from_numpy(normalize_sentinel2(stack).astype("float32"))[None]
with torch.no_grad():
    probs = model(x).softmax(dim=1)                              # (1, 9, H, W)
```

Supply L1C values scaled by 10,000, with every band resampled to 10 m. The model does no cloud masking. `python inference.py --input s2_l1c.tif` does the same and writes GeoTIFFs; add `--tile-size` when memory is short.

Labels matched the Earth Engine product on 93.6% of pixels in the author's test scene, so avoid mixing the two in one time series.

Docs: https://github.com/calebrob6/dynamic_world_pytorch
