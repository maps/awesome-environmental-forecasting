---
name: olmoearth-v1-3-embeddings
description: OlmoEarth v1.3 annual embeddings, 128 bands at 10 m for 2017 to 2025. Use when you need ready-made OlmoEarth features for mapping or change work without running the model.
license: CC0-1.0
metadata:
  package: url:https://source.coop/olmoearth/olmoearth-v1-3-embeddings
  version: "1.3"
  checked: "2026-12-23"
  example: ran
---

Coverage of land and most coastal water has been complete for every year since 7 November 2026. The Zarr 3 store opens with no account and has one group per UTM zone.

```python
# pip install "zarr>=3" obstore pyproj numpy xarray dask
import numpy as np, xarray as xr, zarr
from obstore.store import S3Store
from pyproj import Transformer
s3 = S3Store.from_url("s3://olmoearth/olmoearth-v1-3-embeddings/embeddings.zarr",
                      endpoint="https://data.source.coop", skip_signature=True)
store = zarr.storage.ObjectStore(s3, read_only=True)
lon, lat = -4.12, 51.08
zone = int((lon + 180) // 6) + 1
x, y = Transformer.from_crs(4326, 32600 + zone, always_xy=True).transform(lon, lat)
q = xr.open_zarr(store, group=f"utm{zone:02d}").embeddings.sel(
    time=2025, x=slice(x, x + 640), y=slice(y, y - 640)).values
v = np.where(q == -128, np.nan, q).astype("float32")
v = (np.abs(v) / 127.5) ** 2 * np.sign(v)      # (128, 64, 64)
```

Southern zones also use the northern CRS (EPSG:326NN), so `y` is negative there. The vectors are not unit length; normalise them for cosine similarity. The first 64 bands work as a smaller embedding, at half the download; keep to one width in an analysis. `pyramid_v1.zarr` holds averages from 40 m up to global tiles.

For small reads set `zarr.config.set({"array.sharding_coalesce_max_gap_bytes": 0})`. The licence forbids military, surveillance and resource-extraction uses.

Docs: https://source.coop/olmoearth/olmoearth-v1-3-embeddings
