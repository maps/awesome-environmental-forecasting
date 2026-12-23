---
name: segment-geospatial
description: segment-geospatial (imported as samgeo), Segment Anything models for GeoTIFFs. Use when outlining objects in imagery by text, points, boxes or automatically, and saving them as georeferenced vectors.
license: CC0-1.0
metadata:
  package: pypi:segment-geospatial
  version: "1.6.0"
  checked: "2026-12-23"
  example: ran
---

`SamGeo3` finds objects from a text prompt. It needs an NVIDIA GPU with CUDA, and its weights need an access request on Hugging Face, one for SAM 3 and another for SAM 3.1. `SamGeo2` is open and outlines everything it sees, or what your points and boxes select.

```python
# pip install "segment-geospatial[samgeo2]" "torch<2.16"
from samgeo import SamGeo2, raster_to_vector

sam = SamGeo2(model_id="sam2-hiera-tiny", automatic=True)
sam.generate("image.tif", output="masks.tif", unique=True)
raster_to_vector("masks.tif", "masks.gpkg")
```

Hold torch below 2.16 for this route, because `sam2` 1.1.0 calls `torch.jit.script`, which 2.16 removed. The input is an 8-bit, three-band image.

For text, install `segment-geospatial[samgeo3]`, then call `SamGeo3()`, `set_image("image.tif")`, `generate_masks("building")` and `save_masks("masks.tif")`. Use `generate_masks_tiled` for large rasters. `model_id="facebook/sam3.1"` selects SAM 3.1; the default is still SAM 3.

FastSAM left the package in 1.5. Install `"segment-anything-fast[geo]>=0.1.3" "setuptools<81"` and import `SamGeo` from `samgeo_fastsam`; that package is under AGPL-3.0.

The project ships a fuller skill: https://github.com/opengeos/segment-geospatial/blob/main/agent-harness/cli_anything/samgeo/skills/SKILL.md

Docs: https://samgeo.gishub.org/
