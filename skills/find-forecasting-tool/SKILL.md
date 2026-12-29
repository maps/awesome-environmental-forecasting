---
name: find-forecasting-tool
description: Index of environmental forecasting software, pretrained models and open data that appeared or changed in the past 12 months, with a short usage guide for each tool. Use when choosing a method, model or data source for ecology, water, ocean, fire, air, weather or land work, or when a call you remember fails.
license: CC0-1.0
---

Your training may predate these tools, so search the index before you name a package or write a call from memory.

The index is 22 short files in `sections/` beside this file, one per topic. Each lists its tools one per line, with those first released in the past 12 months first:

```
- name (New) - what it is. Use when <the problem it is for>. | guide: guide-name
```

`Use when` names the problem a tool is for, in the words of the problem, so a search for what you need to forecast or measure finds tools whose names you have never seen. `(New)` means first released in the past 12 months. `(Changed)` means an older tool that changed in that time.

The sections:

- `sections/spatial-statistics.md`: predictions across places and dates from point samples, grids or counts; also extreme values, trend tests, survey design and spatial cross-validation.
- `sections/bayesian-state-space.md`: writing a probability model, tracking a hidden state through noisy or irregular observations, and updating forecasts as new data arrive.
- `sections/time-series.md`: forecasting any measured series from its history and drivers, with classical statistics, machine learning, or pretrained models that need no training.
- `sections/scoring-calibration.md`: scoring forecasts against outcomes, turning them into calibrated ranges, checking for data leakage, and making related forecasts add up.
- `sections/species-distributions.md`: where species occur, now or in a changed climate, from sightings; also record cleaning, name matching, extinction dates and biodiversity indicators.
- `sections/populations-movement.md`: abundance trends and projections, fish stock assessment, animal tracks, home ranges and corridors, and plans for which areas to protect.
- `sections/vegetation-carbon-soils.md`: budbreak, bloom and growing-season dates; forest height and growth; land cover from satellite series; tower carbon fluxes; soil carbon and maps.
- `sections/bioacoustics.md`: pretrained models that name birds and other animals in sound recordings, tools that search and summarise recordings, and echosounder processing.
- `sections/imagery-edna.md`: pretrained models that find or name animals, trees, plankton and coral in images; camera-trap statistics; eDNA results formatted for GBIF.
- `sections/hydrology.md`: river flow, level and temperature records, published river forecasts, rainfall-runoff and pretrained flow models, groundwater, flood depth and snow water.
- `sections/ocean.md`: tides, waves, marine heatwaves and particles drifting in currents; Argo, glider and tide-gauge data; ocean, sea-ice and plankton models.
- `sections/fire.md`: fire spread simulation, fire danger and burn probability equations, and data on perimeters, hotspots, burn severity, smoke and fuels.
- `sections/weather-climate-models.md`: pretrained models for global weather up to 46 days ahead, waves, air quality and long climate simulations; also rainfall nowcasting.
- `sections/weather-climate-data.md`: past weather, and live, archived and seasonal forecasts, as drivers; downscaling and bias correction; drought, heat and fire-weather indices.
- `sections/earth-observation.md`: embeddings (ready-made number summaries of each land patch) usable as predictors; pretrained models that map land cover or objects from satellites.
- `sections/open-data.md`: downloadable datasets of streamflow, forest loss, canopy height, burned area, fire emissions, marine heatwaves, protected areas, snow and NEON field ecology.
- `sections/cloud-geospatial.md`: reading, converting and querying large rasters, grids and map layers, often straight from cloud storage or with SQL; desktop and browser GIS.
- `sections/biodiversity-clients.md`: species sightings, photos and sounds from GBIF, iNaturalist, eBird and OBIS; NEON field data; species names.
- `sections/environment-data-clients.md`: downloads of streamflow, groundwater, water quality, air quality, ocean and satellite data from USGS, NASA, Copernicus, ERDDAP and others.
- `sections/agent-skills-mcp.md`: MCP servers that answer queries for weather, drought, river, ocean, satellite and species data; written skill packs for ecology, GIS and climate.
- `sections/benchmarks.md`: test datasets and leaderboards for forecasting models and AI agents; open challenges with targets for rivers, reservoirs, wildlife and weather.
- `sections/moved-retired.md`: services, datasets and packages that closed, were renamed or are not released yet, with what replaces them.

To search every section at once:

```sh
grep -ri 'fire spread' sections/
```

A line that ends `guide: guide-name` has a guide, about a screen long, at `skills/guide-name/SKILL.md` in the list's repository. An index line is too short to show whether a tool fits a problem. The guide shows it: what the tool takes and returns, where it stops working, how to install it and a first call, and the version and date it was checked.

The repository is at `$FORECASTING_TOOLS_DIR`, or `~/awesome-environmental-forecasting`. If neither exists, clone it; no login is needed:

```sh
git clone --depth 1 https://github.com/maps/awesome-environmental-forecasting ~/awesome-environmental-forecasting
cat ~/awesome-environmental-forecasting/skills/cell2firer/SKILL.md
```

Its `README.md` is the same index on one page, with each tool's link, version, licence and install command.
