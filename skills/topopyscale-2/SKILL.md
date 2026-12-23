---
name: topopyscale-2
description: TopoPyScale 2, a command-line tool that downscales ERA5 to mountain terrain for an area or named points. Use when a snow, glacier or permafrost model needs hourly forcing at elevations that ERA5 smooths out.
license: CC0-1.0
metadata:
  package: github:joelfiddes/topopyscale2
  version: "0.1.4"
  checked: "2026-12-23"
  example: ran
---

The PyPI package `TopoPyScale` is the older, separate tool. Install this one, `topopyscale2`, from its GitHub release on Python 3.11 to 3.13, and run it as `tps2`. ERA5 comes from Google's public copy without an account.

`tps2 init` writes a config for a box; the config below is for points. Choose pressure levels that reach below the lowest and above the highest site. Two days took 90 seconds.

Output is `output/forcing.nc`, with dimension `unit`. Relative humidity runs 0 to 1. Precipitation is the amount per time step and keeps ERA5's bias: the authors measured about 2.5 times too much at a dry alpine valley and at high Himalayan sites, and too little in big winters at Weissfluhjoch. Wind is 20 to 30% low. Before 0.1.4, a point job whose sites were far apart gave some of them ERA5 from the wrong place with no error, so rerun those; sites within a few kilometres of each other were not affected.

```yaml
# pip install topopyscale2 --find-links https://github.com/joelfiddes/topopyscale2/releases/expanded_assets/v0.1.4
# save as config.yaml, then: tps2 run --config config.yaml
domain:
  spatial_mode: points
  points:
    coordinates:
      - {name: davos, lon: 9.8458, lat: 46.8130}
      - {name: weissfluhjoch, lon: 9.8094, lat: 46.8297, elevation: 2536}
inputs:
  backend: google
  time_range: ["2024-01-10", "2024-01-11"]
  pressure_levels: [300, 500, 700, 850, 1000]
output: {format: netcdf, directory: ./output}
```

Docs: https://github.com/joelfiddes/topopyscale2
