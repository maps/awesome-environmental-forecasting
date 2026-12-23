---
name: alphaearth-satellite-embeddings
description: AlphaEarth Foundations annual satellite embeddings, 64 bands at 10 m. Use when reading them without Earth Engine, needing the 2025 year, or decoding the stored 8-bit values.
license: CC0-1.0
metadata:
  package: url:https://source.coop/tge-labs/aef
  version: "1"
  checked: "2026-12-23"
  example: ran
---

The Source Cooperative copy covers 2017 to 2025 and opens with no account. Find the tile in `aef_index.parquet` (78 MB), then read a window. Install `geopandas pyarrow rasterio aiohttp requests`.

```python
import geopandas as gpd, numpy as np, rasterio
from rasterio.warp import transform_bounds
from rasterio.windows import from_bounds
w, s, e, n = -4.25, 51.10, -4.24, 51.11
idx = gpd.read_parquet("https://data.source.coop/tge-labs/aef/v1/annual/aef_index.parquet", filters=[
    ("year", "==", 2025), ("wgs84_west", "<", e), ("wgs84_east", ">", w), ("wgs84_south", "<", n), ("wgs84_north", ">", s)])
url = idx.path.iloc[0].replace("s3://us-west-2.opendata.source.coop/", "https://data.source.coop/").replace(".tiff", ".vrt")
with rasterio.Env(AWS_NO_SIGN_REQUEST="YES", AWS_REGION="us-west-2"), rasterio.open(url) as src:
    raw = src.read(window=from_bounds(*transform_bounds(4326, src.crs, w, s, e, n), src.transform)).astype("float32")
z = np.where(raw == -128, np.nan, (raw / 127.5) ** 2 * np.sign(raw))     # (64, rows, cols), unit length
```

Open the `.vrt`, not the `.tiff`: the GeoTIFFs are stored bottom-up and many tools flip or fail on them. The VRT points to S3, hence the two AWS settings. Decode before any arithmetic; the scale is squared. Each file is one UTM zone, so an area can span several.

Google's own bucket, `gs://alphaearth_foundations`, stopped charging readers in July 2026. Attribution text is required: "The AlphaEarth Foundations Satellite Embedding dataset is produced by Google and Google DeepMind."

Docs: https://source.coop/tge-labs/aef
