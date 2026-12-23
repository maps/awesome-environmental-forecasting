---
name: betaearth
description: BetaEarth, an open emulator of AlphaEarth embeddings for Sentinel scenes. Use when you need AlphaEarth-like features for a date range the annual product lacks, or without Earth Engine.
license: CC0-1.0
metadata:
  package: pypi:betaearth
  version: "0.2.5"
  checked: "2026-12-23"
  example: read
---

For whole calendar years, read the real AlphaEarth embeddings. BetaEarth fills in other periods and single scenes. Its default model reaches a mean cosine similarity of 0.886 with AlphaEarth, so keep its vectors in their own dataset and train and predict on one or the other.

```python
# pip install betaearth
from betaearth import BetaEarth

model = BetaEarth.from_pretrained()
emb = model.predict(
    s2_l2a=s2,     # (9, H, W) raw digital numbers: B02 B03 B04 B08 B05 B06 B07 B11 B12
    s1=s1,         # (2, H, W) linear power, VV then VH
    dem=dem,       # (1, H, W) metres
    doy=182,       # day of year of the scene
)                  # (H, W, 64) float32
```

Any input can be left out, at a cost in accuracy: Sentinel-2 alone scores 0.826. Band order goes unchecked, and a wrong order gives bad vectors silently. Inputs need at least 224 pixels a side. Version 0.2.5 returns all-zero vectors along the outermost pixel of each edge, so pad the scene and crop the result.

`pip install 'betaearth[generate]'` adds `betaearth-generate --bbox W S E N --years 2024 --output_dir out`, which fetches scenes from Planetary Computer and averages a year.

Docs: https://github.com/asterisk-labs/beta-earth
