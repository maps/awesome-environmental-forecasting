---
name: wildland-almanac-california
description: Wildland Almanac California, yearly 30 m maps of vegetation, carbon, water and fire from 1985 to 2026. Use when tracking ecosystem change or fire risk in California.
license: CC0-1.0
metadata:
  package: url:https://source.coop/wildland-almanac/california
  version: "2027.0"
  checked: "2026-12-23"
  example: ran
---

```python
import rasterio
from rasterio.windows import from_bounds
from rasterio.warp import transform_bounds

base = "https://data.source.coop/wildland-almanac/california/v2027.0"
layer, year = "Veg_TreeFrac", 2025
with rasterio.open(f"{base}/{layer}/WildlandAlmanac_CA_{layer}_{year}.tif") as src:
    b = transform_bounds("EPSG:4326", src.crs, -119.7, 37.7, -119.6, 37.8)
    pct = src.read(1, window=from_bounds(*b, src.transform), masked=True) / 100
```

Files are cloud-optimised GeoTIFFs in EPSG:5070 and need no account. Most values are scaled integers with no scale tag in the file, so take the divisor from the README table: 100 for cover, 100,000 for `Fire_BurnProb`. The ELMFIRE and `Fire_LCP` layers use 0 for no data without marking it.

Years are water years: 2025 runs from October 2024 to September 2025, and 2026 is provisional. Use `Carbon_AGB` for where biomass is and `Carbon_AGBflux` for how it changes. Fire layers describe the landscape and are no forecast. Stay within one release, since each reprocesses every year.

Docs: https://data.source.coop/wildland-almanac/california/README.md
