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
- [name](link) - what it is. Use when <the problem it is for>. | New, or Changed: what changed | version, date | licence | install | login | skill: guide-name
```

`Use when` names the problem a tool is for, in the words of the problem, so a search for what you need to forecast or measure finds tools whose names you have never seen. `New` means first released in the past 12 months. `Changed` means an older tool, followed by what changed.

The sections:

- **Spatial and space-time statistics**: predictions across places and dates from point samples, grids or counts; also extreme values, trend tests, survey design and spatial cross-validation.
- **Bayesian tools, state-space models and data assimilation**: writing a probability model, tracking a hidden state through noisy or irregular observations, and updating forecasts as new data arrive.
- **Time-series and tabular forecasting, including pretrained models**: forecasting any measured series from its history and drivers, with classical statistics, machine learning, or pretrained models that need no training.
- **Scoring, calibration, backtesting and conformal prediction**: scoring forecasts against outcomes, turning them into calibrated ranges, checking for data leakage, and making related forecasts add up.
- **Species distributions, occupancy and biodiversity**: where species occur, now or in a changed climate, from sightings; also record cleaning, name matching, extinction dates and biodiversity indicators.
- **Population dynamics, fisheries, movement and conservation planning**: abundance trends and projections, fish stock assessment, animal tracks, home ranges and corridors, and plans for which areas to protect.
- **Vegetation, phenology, carbon and soils**: budbreak, bloom and growing-season dates; forest height and growth; land cover from satellite series; tower carbon fluxes; soil carbon and maps.
- **Bioacoustics**: pretrained models that name birds and other animals in sound recordings, tools that search and summarise recordings, and echosounder processing.
- **Camera traps, aerial and underwater imagery, eDNA**: pretrained models that find or name animals, trees, plankton and coral in images; camera-trap statistics; eDNA results formatted for GBIF.
- **Hydrology and water quality**: river flow, level and temperature records, published river forecasts, rainfall-runoff and pretrained flow models, groundwater, flood depth and snow water.
- **Ocean, waves and plankton**: tides, waves, marine heatwaves and particles drifting in currents; Argo, glider and tide-gauge data; ocean, sea-ice and plankton models.
- **Fire**: fire spread simulation, fire danger and burn probability equations, and data on perimeters, hotspots, burn severity, smoke and fuels.
- **Weather and climate models that anyone can run**: pretrained models for global weather up to 46 days ahead, waves, air quality and long climate simulations; also rainfall nowcasting.
- **Weather and climate data, downscaling and indices**: past weather, and live, archived and seasonal forecasts, as drivers; downscaling and bias correction; drought, heat and fire-weather indices.
- **Earth observation models and embeddings**: embeddings (ready-made number summaries of each land patch) usable as predictors; pretrained models that map land cover or objects from satellites.
- **Open data layers**: downloadable datasets of streamflow, forest loss, canopy height, burned area, fire emissions, marine heatwaves, protected areas, snow and NEON field ecology.
- **Cloud formats, vector search and geospatial tools**: reading, converting and querying large rasters, grids and map layers, often straight from cloud storage or with SQL; desktop and browser GIS.
- **Biodiversity data clients**: species sightings, photos and sounds from GBIF, iNaturalist, eBird and OBIS; NEON field data; species names.
- **Water, ocean, land and air data clients**: downloads of streamflow, groundwater, water quality, air quality, ocean and satellite data from USGS, NASA, Copernicus, ERDDAP and others.
- **Agent skills and MCP servers**: MCP servers that answer queries for weather, drought, river, ocean, satellite and species data; written skill packs for ecology, GIS and climate.
- **Benchmarks and living reviews**: test datasets and leaderboards for forecasting models and AI agents; open challenges with targets for rivers, reservoirs, wildlife and weather.
- **Moved, retired or not yet out**: services, datasets and packages that closed, were renamed or are not released yet, with what replaces them.

A line that ends `skill: guide-name` has a short guide at `skills/guide-name/SKILL.md`, about a screen long. An index line is too short to show whether a tool fits a problem. The guide shows it: what the tool takes and returns, where it stops working, a first call, and the version and date it was checked. For example:

```sh
grep -i 'fire spread' README.md
cat skills/cell2firer/SKILL.md
```

The last section lists tools and services that were renamed or retired, and what replaced them.
