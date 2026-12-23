---
name: hansen-global-forest-change
description: Hansen Global Forest Change, tree-cover loss at 30 m from 2001 to 2025. Use when mapping or summing forest loss by year from tiles or Earth Engine.
license: CC0-1.0
metadata:
  package: url:https://storage.googleapis.com/earthenginepartners-hansen/GFC-2025-v1.13/download.html
  version: "1.13"
  checked: "2026-12-23"
  example: ran
---

```python
import rasterio
from rasterio.windows import from_bounds

base = ("https://storage.googleapis.com/earthenginepartners-hansen/"
        "GFC-2025-v1.13/Hansen_GFC-2025-v1.13")
with rasterio.open(f"{base}_lossyear_00N_070W.tif") as src:
    loss = src.read(1, window=from_bounds(-60.1, -9.6, -60.0, -9.5, src.transform))
print((loss == 25).sum())
```

Tiles are 10 by 10 degrees and named by their top-left corner. In `lossyear`, 0 means no loss and 1 to 25 mean 2001 to 2025. There is no separate `loss` layer. Apply your own canopy threshold with `treecover2000` (percent). `gain` covers only 2000 to 2012. In Earth Engine the asset is `UMD/hansen/global_forest_change_2025_v1_13`.

Pixels are 1 arc-second, so weight them by latitude before summing hectares. Loss from 2011 onward was processed with a newer method than 2001 to 2010, so a rise across that break may be artificial. The authors advise against taking definitive areas from pixel counts; use a sample-based estimate for reporting. Loss includes harvest and fire, and is not the same as deforestation.

Docs: https://storage.googleapis.com/earthenginepartners-hansen/GFC-2025-v1.13/download.html
