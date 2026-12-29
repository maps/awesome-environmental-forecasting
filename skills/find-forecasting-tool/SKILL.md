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

- **Spatial and space-time statistics**: predictions across places and dates from point samples, grids or counts; also extreme values, trend tests, survey design and spatial cross-validation.
  - New this year: test folds split by location (spatialcv), models of counts on a lattice over time (glmSTARMA), statistical stand-ins for gridded simulators (spDBL), and extremes that vary with climate across sites.
- **Bayesian tools, state-space models and data assimilation**: writing a probability model, tracking a hidden state through noisy or irregular observations, and updating forecasts as new data arrive.
  - New this year: layers that extend a PyMC or NumPyro model into the future (pymc-forecast, numpyro-forecast), state-space models for counts (dgtf), and samplers for occupancy and population models.
- **Time-series and tabular forecasting, including pretrained models**: forecasting any measured series from its history and drivers, with classical statistics, machine learning, or pretrained models that need no training.
  - New this year: pretrained models that forecast a series without training on it. Bantham works on a CPU and gives threshold-crossing chances, TS-ICL fills gaps, TiRex-2 takes known future drivers.
- **Scoring, calibration, backtesting and conformal prediction**: scoring forecasts against outcomes, turning them into calibrated ranges, checking for data leakage, and making related forecasts add up.
  - New this year: prediction ranges for any R model (predictset) or for mapped data (spconform), how far ahead a forecast stays informative (ErrorTracer), sensor-data leakage checks, and river forecast scoring.
- **Species distributions, occupancy and biodiversity**: where species occur, now or in a changed climate, from sightings; also record cleaning, name matching, extinction dates and biodiversity indicators.
  - New this year: distribution models fitted to satellite embeddings (AlphaSDM) or yearly climate series (xsdm), extinction dates from sightings (EDE), climate-vulnerability measures, offline name matching, and simulated species and communities.
- **Population dynamics, fisheries, movement and conservation planning**: abundance trends and projections, fish stock assessment, animal tracks, home ranges and corridors, and plans for which areas to protect.
  - New this year: insect development from temperature (insectecol), settled and dispersal periods in animal tracks (disperseR), habitat corridors within a budget (terralink), angler surveys, home-range sizes, and protection plans under uncertain inputs.
- **Vegetation, phenology, carbon and soils**: budbreak, bloom and growing-season dates; forest height and growth; land cover from satellite series; tower carbon fluxes; soil carbon and maps.
  - New this year: budbreak and bloom dates predicted from temperature (Phenology.jl), global 10 m tree-height maps for 2018 to 2024 (ECHOSAT), vegetation recovery after fire (RecoverMetricsR), crop-stage maps, and soil mapping.
- **Bioacoustics**: pretrained models that name birds and other animals in sound recordings, tools that search and summarise recordings, and echosounder processing.
  - New this year: BirdNET 3.0 weights for 11,709 animal species, a classifier for Canada and the northern USA (HawkEars 2), a command-line bird detector (birda), and UK bird, bat and moth pipelines.
- **Camera traps, aerial and underwater imagery, eDNA**: pretrained models that find or name animals, trees, plankton and coral in images; camera-trap statistics; eDNA results formatted for GBIF.
  - New this year: mammal detection in drone images (DroneMegaDetector), coral reef cover from underwater video (DeepReefMap), organism names from photos (BioCLIP 2.5), labelled plankton images, and eDNA tables converted for GBIF.
- **Hydrology and water quality**: river flow, level and temperature records, published river forecasts, rainfall-runoff and pretrained flow models, groundwater, flood depth and snow water.
  - New this year: national river-gauge records through one interface (RivRetrieve), Google's daily river-flow model with weights (OpenHydroNet), 12-hour flood forecasts for US gauges (OpenFloodHub), snow water change from radar, and sharper flood-depth grids.
- **Ocean, waves and plankton**: tides, waves, marine heatwaves and particles drifting in currents; Argo, glider and tide-gauge data; ocean, sea-ice and plankton models.
  - New this year: marine heatwave and cold-spell detection at the surface and at depth (xrMHW), coupled ocean, sea-ice and atmosphere simulation (NumericalEarth.jl), plankton model parts, and underwater light fields (luxR).
- **Fire**: fire spread simulation, fire danger and burn probability equations, and data on perimeters, hotspots, burn severity, smoke and fuels.
  - New this year: a fire spread simulator in R (Cell2FireR), spread, danger and burn-probability equations (WildlandFire.jl), perimeter, hotspot and smoke data (WildfireData.jl), and simulated fires matched to a size distribution.
- **Weather and climate models that anyone can run**: pretrained models for global weather up to 46 days ahead, waves, air quality and long climate simulations; also rainfall nowcasting.
  - New this year: ECMWF's AI ensembles with downloadable weights, medium-range (AIFS ENS v2) and to 46 days (AIFS-SUBS), climate ensembles from days to centuries (ACE2.5-ERA5), and global weather states estimated from raw observations.
- **Weather and climate data, downscaling and indices**: past weather, and live, archived and seasonal forecasts, as drivers; downscaling and bias correction; drought, heat and fire-weather indices.
  - New this year: GFS, GEFS and HRRR forecast archives opened without login (dynamical-catalog), NOAA's hourly 3 km forecast (RRFS), ERA5 downscaled to mountain terrain (TopoPyScale 2), station-record readers, and drought and heatwave indices.
- **Earth observation models and embeddings**: embeddings (ready-made number summaries of each land patch) usable as predictors; pretrained models that map land cover or objects from satellites.
  - New this year: yearly 10 m embeddings, 2017 to 2025, no login (OlmoEarth v1.3), 30 m ones from 2000 to 2024 (Embedded Seamless Data), embeddings from coordinates alone (MIND), and field-boundary mapping.
- **Open data layers**: downloadable datasets of streamflow, forest loss, canopy height, burned area, fire emissions, marine heatwaves, protected areas, snow and NEON field ecology.
  - New this year: burned area and fire emissions, 2023 and 2024 (GFED5NRT), marine heatwaves, 1982 to 2024 (MHW-MAD), radar for wetlands and soil moisture (NISAR), ocean biogeochemistry, seabed traits, and South Korean streamflow.
- **Cloud formats, vector search and geospatial tools**: reading, converting and querying large rasters, grids and map layers, often straight from cloud storage or with SQL; desktop and browser GIS.
  - New this year: SQL queries of rasters, Zarr grids and satellite catalogues inside DuckDB (duckdb-raster, duckdb-zarr), GIS for browser and desktop (GeoLibre), hexagonal and pentagonal grids, and a cloud GeoTIFF reader.
- **Biodiversity data clients**: species sightings, photos and sounds from GBIF, iNaturalist, eBird and OBIS; NEON field data; species names.
  - New this year: Catalogue of Life names in R (rcolapi) and ocean species records in Julia (OBISClient.jl), both without login.
- **Water, ocean, land and air data clients**: downloads of streamflow, groundwater, water quality, air quality, ocean and satellite data from USGS, NASA, Copernicus, ERDDAP and others.
  - New this year: Swiss weather stations, forecasts and radar without login (foehn), night-time lights (lightson), Copernicus satellite data in R (CopernicusDataspace), and a client for OGC environmental data services.
- **Agent skills and MCP servers**: MCP servers that answer queries for weather, drought, river, ocean, satellite and species data; written skill packs for ecology, GIS and climate.
  - New this year: MCP servers for drought, solar and wind data, tides and buoys (noaa-marine-mcp-server), US streamflow, species records and NASA data searches (earthdata-mcp); skill packs for ECMWF data and ecology.
- **Benchmarks and living reviews**: test datasets and leaderboards for forecasting models and AI agents; open challenges with targets for rivers, reservoirs, wildlife and weather.
  - New this year: a forecasting benchmark built to avoid data pretrained models have seen (TIME), conservation-law tests for hydrologic models (HydroTuring), AI-agent task sets (TerraBench), and a wildlife forecasting challenge in Spain.
- **Moved, retired or not yet out**: services, datasets and packages that closed, were renamed or are not released yet, with what replaces them.

Each tool has a short guide at `skills/guide-name/SKILL.md`: what it takes and returns, its limits, a first call, and the version and date it was checked. For example:

```sh
grep -i 'wildfire' README.md
cat skills/cell2firer/SKILL.md
```

The last section lists tools and services that were renamed or retired, and what replaced them.
