# Vegetation, phenology, carbon and soils

- Phenology.jl (New) - Predicts budbreak and bloom from temperature, singly or as a multi-model ensemble, in Julia. Use when fitting degree-day or chilling-and-forcing models to observed dates, or combining several into an ensemble. | guide: phenology-jl
- ECHOSAT (New) - Global 10 m tree-height maps for 2018 to 2024, with training code. Use when measuring canopy height change, forest growth or loss over several years at one place. | guide: echosat
- soilcnn (New) - Convolutional networks for digital soil mapping, with spatial resampling. Use when predicting a soil property from profiles and aligned rasters with spatial validation and intervals. | guide: soilcnn
- RecoverMetricsR (New) - Metrics of vegetation recovery after fire from yearly spectral indices. Use when mapping recovery time, recovery rate or disturbance size from annual NBR or NDVI. | guide: recovermetricsr
- PhenoPhaseR (New) - R scripts that map crop phenology across Germany at 1 km from growing degree days and weather-service observations. Use when you need gridded sowing, heading or harvest dates for a German crop. | guide: phenophaser
- pep725 (New) - Quality-checked analysis of the Pan-European Phenology database. Use when computing phenological normals, anomalies, trends or outliers from station observations of plant phases. | guide: pep725
- lidR (Changed) - Airborne and terrestrial lidar processing for forest structure. Use when turning point clouds into ground models, canopy height, tree crowns or structure metrics. | guide: lidr
- sits (Changed) - Satellite image time-series classification on data cubes. Use when mapping land cover or land use from Sentinel, Landsat or MODIS series, or porting sits 1.x code. | guide: sits
- NEONiso (Changed) - Calibrates NEON atmospheric isotope data. Use when working with isoCo2 or isoH2o files from NEON product DP4.00200.001. | guide: neoniso
- FINN (Changed) - Forest gap model whose growth, mortality and regeneration can be replaced by neural networks. Use when simulating stand dynamics or calibrating a forest model on inventory data. | guide: finn
- gediDB (Changed) - Queries GEDI canopy and biomass footprints from a cloud array store. Use when you need GEDI shots for an area without downloading HDF5 granules. | guide: gedidb
- flux-data-qaqc (Changed) - Quality control and energy-balance correction for eddy covariance data. Use when correcting latent heat or ET, or partitioning carbon flux, from AmeriFlux or FLUXNET files. | guide: flux-data-qaqc
- TSGenerator (Changed) - Extracts and quality-checks Copernicus high-resolution phenology and productivity time series. Use when you need 10 m vegetation series or season dates in Europe. | guide: tsgenerator
- ERA5Flux (Changed) - Merges ERA5-Land data with AmeriFlux tower records and fills gaps. Use when gap-filling air temperature, solar radiation or precipitation at a flux tower. | guide: era5flux
- ICESat2VegR (Changed) - Finds, reads, clips and grids ICESat-2 photon and canopy-height data in R. Use when you need satellite lidar canopy heights in R, tabular or gridded. | guide: icesat2vegr
- rCTOOL (Changed) - Soil organic carbon turnover with the C-TOOL model. Use when simulating farm soil carbon stocks month by month from residue and manure inputs. | guide: rctool
- neonSoilFlux (Changed) - Soil carbon fluxes at NEON sites from sensor data. Use when you need half-hourly soil respiration at a NEON terrestrial site. | guide: neonsoilflux
- timesat (Changed) - Python bindings to TIMESAT, which fits seasons to satellite time series. Use when extracting phenology from vegetation-index rasters without MATLAB. | guide: timesat
