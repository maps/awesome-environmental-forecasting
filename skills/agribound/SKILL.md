---
name: agribound
description: agribound, farm field boundaries from satellite imagery through one call. Use when a region lacks a field map, when comparing boundary models, or when scoring boundaries against reference polygons.
license: CC0-1.0
metadata:
  package: pypi:agribound
  version: "1.0.1"
  checked: "2026-12-23"
  example: ran
---

The default engine, `delineate-anything`, draws fields on satellite or aerial images, and a GPU is recommended. Most image sources need an Earth Engine project; your own GeoTIFFs do not, once the crop filter is off. The example below runs on a CPU with no account by clustering AlphaEarth embeddings.

```python
# pip install "agribound[embedding]"
import agribound

fields = agribound.delineate(
    study_area="bbox:0.10,52.40,0.13,52.42",      # or a GeoJSON path
    source="google-embedding", google_embedding_backend="source_coop",
    engine="embedding", year=2024,
    lulc_filter=False,                            # the crop filter reads Earth Engine
    output_path="fields.gpkg",
)
```

For Sentinel-2, install `agribound[gee,delineate-anything]` and pass `source="sentinel2", engine="delineate-anything", gee_project="..."`. Leave the crop filter on there, except for orchards and plantations, which it tends to remove as trees.

Resolution limits accuracy: in the project's New Mexico test, F1 was 0.15 at 30 m and 0.43 at 1 m. Rerun anything made with 0.1.x, since 1.0 fixed errors that changed results. With `agribound[agent]` installed, `agribound mcp serve` offers its tools to agents.

Docs: https://montimaj.github.io/agribound
