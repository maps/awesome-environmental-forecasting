---
name: embedded-seamless-data
description: Embedded Seamless Data (ESD), yearly 30 m land embeddings from Landsat and MODIS for 2000 to 2024. Use when tracking land change from before 2017, where the 10 m embedding products start.
license: CC0-1.0
metadata:
  package: github:shuangchencc/ESD
  version: "none"
  checked: "2026-12-23"
  example: read
---

ESD trades resolution for a 25-year record. Files are GeoTIFFs of 3600 by 3600 pixels on the MGRS grid, one per tile and year, and a year of global land is about 2.4 TB. Download tiles from the iEarth portal at https://data-starcloud.pcl.ac.cn/iearthdata/64, which asks for a login; the README gives a shared one.

Stored values are packed codes, so decode them before any distance or model. TorchGeo does it on read:

```python
# pip install torchgeo
import pandas as pd
from torchgeo.datasets import EmbeddedSeamlessData

ds = EmbeddedSeamlessData("tiles/")      # files named SDC30_EBD_V001_<tile>_<year>.tif
xmin, xmax = 500000, 507680              # in the tile's UTM coordinates
year = slice(pd.Timestamp(2024, 1, 1), pd.Timestamp(2024, 12, 31))
sample = ds[xmin:xmax, 5592320:5600000, year]
image = sample["image"]                  # (12, 6, y, x), values from -1 to 1
features = image.flatten(0, 1)           # 72 bands
```

Always give the year. Without it, TorchGeo merges every year in the folder into one image and gives no warning.

Without TorchGeo, use `Quantizer().indices_to_codes()` from `esd_quantizer.py` in the repository, whose notebooks cover classification and change detection.

Docs: https://github.com/shuangchencc/ESD
