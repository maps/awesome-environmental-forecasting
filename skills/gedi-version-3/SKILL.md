---
name: gedi-version-3
description: GEDI Version 3, lidar canopy height, cover and biomass footprints. Use when downloading GEDI data, moving from version 2, or estimating forest biomass from L4A.
license: CC0-1.0
metadata:
  package: url:https://daac.ornl.gov/cgi-bin/dsviewer.pl?ds_id=2508
  version: "3"
  checked: "2026-12-23"
  example: ran
---

```python
import earthaccess

box = (-4.3, 50.9, -3.8, 51.2)
height = earthaccess.search_data(short_name="GEDI02_A", version="003", bounding_box=box,
                                 temporal=("2024-06-01", "2025-07-31"), count=5)
biomass = earthaccess.search_data(short_name="GEDI_L4A_AGB_Density_V3_2508", version="3",
                                  bounding_box=box, count=5)
```

The version string differs by archive: `"003"` for L1B, L2A and L2B, and `"3"` for the biomass products, where `"003"` finds nothing. Searching is open. To download, call `earthaccess.login()` with a free Earthdata account, then `earthaccess.download()`.

Files are HDF5 with one group per beam. `agbd` is in Mg/ha. Filter L4A with the new `l4a_quality_flag_rel3`. The record runs from April 2019 to July 2025 with a gap from March 2023 to April 2024.

NASA says to discard L4A biomass for South American evergreen and deciduous broadleaf forest, because a fitting bug chose the wrong model. Its alert describes a corrected release in preparation and a workaround using values already in each file.

Docs: https://daac.ornl.gov/GEDI/guides/GEDI_L4A_AGB_Density_V3.html
