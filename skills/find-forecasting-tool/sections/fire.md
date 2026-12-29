# Fire

- Cell2FireR (New) - R bindings and an app for the Cell2Fire spread simulator. Use when running many ignition or weather scenarios over a fuel raster from R. | guide: cell2firer
- WildlandFire.jl (New) - Fire spread, fire danger and burn probability equations (Rothermel, NFDRS, FSim, level-set) as ModelingToolkit systems in Julia. Use when computing fire spread rate or danger indices, or coupling a fire model to other equations. | guide: wildlandfire-jl
- WildfireData.jl (New) - Access to US, Canadian and global wildfire data (perimeters, incidents, burn severity, hotspots, smoke) in Julia. Use when fetching fire perimeters, incidents, burn severity, hotspots or smoke from WFIGS, MTBS, FIRMS, LANDFIRE, CWFIS or HMS in Julia. | guide: wildfiredata-jl
- scenfire (New) - Selects simulated fire perimeters that match a target fire-size distribution. Use when turning a large set of fire-spread simulations into burned-area scenarios or annual burn probability. | guide: scenfire
- rlandfire (Changed) - Orders LANDFIRE vegetation and fuel products. Use when ordering LANDFIRE fuel, canopy or vegetation rasters for an area, or when an older script fails on layer names or landfireAPI(). | guide: rlandfire
