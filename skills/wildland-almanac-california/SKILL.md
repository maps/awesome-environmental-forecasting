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

Files are cloud-optimised GeoTIFFs in EPSG:5070 and need no account. Look up each layer's stored unit in the README table. Divide cover by 100 and `Fire_BurnProb` by 100,000, since those files carry no scale. `Carbon_AGB`, `Carbon_GPP` and most water layers are unscaled, and `src.scales` holds the factor for biomass change, flame length and spread rate. A few cover pixels fall outside 0 to 100%, so mask them. The ELMFIRE and `Fire_LCP` layers use 0 both for no data and as a real value; take the mask from `Veg_TreeFrac`.

Years are water years: 2025 runs from October 2024 to September 2025, and 2026 is provisional. Use `Carbon_AGB` for where biomass is and `Carbon_AGBflux` for how it changes. Fire layers describe the landscape and are no forecast. Stay within one release, since each reprocesses every year. The burn probability and biomass change files were replaced in place on 7 December 2026, so fetch older copies again.

Docs: https://data.source.coop/wildland-almanac/california/README.md
