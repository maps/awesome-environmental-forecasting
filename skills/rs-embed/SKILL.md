---
name: rs-embed
description: rs-embed, one call for embeddings from about 20 remote-sensing models. Use when comparing foundation models on the same places, or embedding your own Sentinel-2 arrays or GeoTIFFs.
license: CC0-1.0
metadata:
  package: pypi:rs-embed
  version: "0.5.0"
  checked: "2026-12-23"
  example: ran
---

rs-embed handles band order, scaling and resizing for each model, so a comparison needs one loop over model names. Give it raw provider values; each adapter normalises them.

```python
# pip install rs-embed "torch<2.16"
from rs_embed import PointBuffer, TemporalSpec, UserData, get_embedding_from_data, list_models_for_data

data = UserData(patch, collection="s2",      # patch: (12, H, W) Sentinel-2 L2A digital numbers
                spatial=PointBuffer(lon=-4.12, lat=51.08, buffer_m=640),
                temporal=TemporalSpec.range("2025-06-01", "2025-07-01"))
print([m["model"] for m in list_models_for_data(data) if m["compatible"]])
emb = get_embedding_from_data("olmoearth", data)
emb.data        # one vector; pass output=OutputSpec.grid() for a feature map
```

This route needs no account. `UserData.from_raster("scene.tif", collection="s2")` reads a GeoTIFF. `get_embedding(model, spatial=..., temporal=...)` fetches imagery through Earth Engine, so run `earthengine authenticate` first. The `tessera` model needs no account, because it reads finished embeddings. They come from the Cambridge v1.1 run, whose vectors do not match the `geotessera` default.

Hold torch below 2.16, where the DOFA adapter fails to import and takes `list_models_for_data` down with it. Weights download on first use, and each model keeps its own licence.

Docs: https://cybergis.github.io/rs-embed/latest/user_data/
