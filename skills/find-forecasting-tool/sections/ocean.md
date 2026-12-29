# Ocean, waves and plankton

- NumericalEarth.jl (New) - Coupled ocean, sea-ice, land and atmosphere simulations in Julia. Use when running realistic or idealised ocean models on Oceananigans, or replacing ClimaOcean.jl. | guide: numericalearth-jl
- luxR (New) - Underwater light fields and what aquatic animals can see in them. Use when estimating light, PAR or lux at depth for a water type, or testing whether a fish can tell two colours apart underwater. | guide: luxr
- xrMHW (New) - Marine heatwave and cold-spell detection at the surface and at depth, in parallel on xarray. Use when detecting events in satellite or model temperature, or applying a fixed climatology to new data. | guide: xrmhw
- PlanktonKernels.jl (New) - Building blocks for plankton ecosystem models in Julia. Use when building a plankton model on CPU or GPU, or working on PlanktonIndividuals.jl internals. | guide: planktonkernels-jl
- ROMS-Tools (Changed) - Builds inputs for regional ocean models in UCLA-ROMS and Rutgers ROMS. Use when setting up a UCLA-ROMS or Rutgers ROMS domain, or porting ROMS-Tools 4 scripts to version 5. | guide: roms-tools
- Parcels (Changed) - Tracks virtual particles through ocean currents. Use when simulating drift of plastic, larvae or floats through model currents, or porting Parcels 3 code to version 4. | guide: parcels
- oceanstream (Changed) - Converts ship, uncrewed-vessel and mooring data to GeoParquet, Zarr and STAC. Use when converting cruise tracks, echosounder, multibeam or ADCP files for cloud use. | guide: oceanstream
- OceanVal (Changed) - Validates ocean models against observations and writes a report. Use when checking NEMO or other NetCDF ocean model runs against gridded or point data. | guide: oceanval
- wavespectra (Changed) - Reads and analyses ocean wave spectra. Use when computing wave height, period or direction from spectra, splitting wind sea from swell, or tracking swell systems through time. | guide: wavespectra
- ioos_qc (Changed) - Runs the US ocean observing system's QARTOD quality tests on sensor data. Use when flagging spikes, flat lines or out-of-range values in buoy, mooring, glider or gauge time series. | guide: ioos-qc
- pyTMD (Changed) - Ocean, load and body tide prediction. Use when predicting tide height or currents at points or along a track, removing tides from altimetry, or porting pyTMD 2 code. | guide: pytmd
- argopy (Changed) - Argo float data access and analysis. Use when fetching ocean temperature, salinity or BGC profiles by region, float or profile, or estimating nutrients and carbonate chemistry from float oxygen. | guide: argopy
- noaa-coops (Changed) - NOAA tide and current station data. Use when fetching US water levels, tide predictions, datums, sea level trends or high-tide flooding counts. | guide: noaa-coops
- gliderpy (Changed) - Finds and downloads underwater glider data from the IOOS Glider DAC. Use when finding glider deployments in a region and time window, or loading their temperature and salinity profiles into pandas. | guide: gliderpy
