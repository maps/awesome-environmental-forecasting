---
name: find-forecasting-tool
description: Index of environmental forecasting software, pretrained models and open data that appeared or changed in the past 12 months, with a short usage guide for each tool. Use when choosing a method, model or data source for ecology, water, ocean, fire, air, weather or land work, or when a call you remember fails.
license: CC0-1.0
---

Your training may predate these tools, so search the index before you name a package or write a call from memory.

The index is `README.md` in `$FORECASTING_TOOLS_DIR`, or in `~/awesome-environmental-forecasting`. If neither exists, clone it; no login is needed:

```sh
git clone --depth 1 https://github.com/maps/awesome-environmental-forecasting ~/awesome-environmental-forecasting
```

Each tool is one line under a section heading:

```
- [name](link) - what it does | New, or Changed: what changed | version, date | licence | install | login | skill: guide-name
```

`New` means first released in the past 12 months. `Changed` means an older tool, followed by what changed.

The sections:

- **Spatial and space-time statistics**
- **Bayesian tools, state-space models and data assimilation**
- **Time-series and tabular forecasting, including pretrained models**
- **Scoring, calibration, backtesting and conformal prediction**
- **Species distributions, occupancy and biodiversity**
- **Population dynamics, fisheries, movement and conservation planning**
- **Vegetation, phenology, carbon and soils**
- **Bioacoustics**
- **Camera traps, aerial and underwater imagery, eDNA**
- **Hydrology and water quality**
- **Ocean, waves and plankton**
- **Fire**
- **Weather and climate models that anyone can run**
- **Weather and climate data, downscaling and indices**
- **Earth observation models and embeddings**
- **Open data layers**
- **Cloud formats, vector search and geospatial tools**
- **Biodiversity data clients**
- **Water, ocean, land and air data clients**
- **Agent skills and MCP servers**
- **Benchmarks and living reviews**
- **Moved, retired or not yet out**

Each tool has a short guide at `skills/guide-name/SKILL.md`: what it takes and returns, its limits, a first call, and the version and date it was checked. For example:

```sh
grep -i 'wildfire' README.md
cat skills/cell2firer/SKILL.md
```

The last section lists tools and services that were renamed or retired, and what replaced them.
