---
name: parcels
description: Parcels, Lagrangian particle tracking in ocean currents. Use when simulating drift of plastic, larvae or floats through model currents, or porting Parcels 3 code to version 4.
license: CC0-1.0
metadata:
  package: pypi:parcels
  version: "4.0.5"
  checked: "2026-12-23"
  example: ran
---

Version 4 (September 2026) is a rewrite, and version 3 code does not run on it. Convert model output with a `parcels.convert.*_to_sgrid` or `*_to_ugrid` function, then build the FieldSet. Here `ds` is an xarray dataset from Copernicus Marine.

```python
import numpy as np, parcels

def delete_outside(particles, fieldset):
    out = particles.state == parcels.StatusCode.ErrorOutOfBounds
    particles[out].state = parcels.StatusCode.Delete

sgrid = parcels.convert.copernicusmarine_to_sgrid(fields={"U": ds["uo"], "V": ds["vo"]})
fieldset = parcels.FieldSet.from_sgrid_conventions(sgrid)
pset = parcels.ParticleSet(fieldset, pclass=parcels.Particle, t=np.repeat(ds.time.values[0], 2),
                           z=np.repeat(0.5, 2), y=np.array([-32.0, -31.0]), x=np.repeat(32.0, 2))
pset.execute([parcels.kernels.AdvectionRK2, delete_outside], runtime=np.timedelta64(1, "D"),
             dt=np.timedelta64(5, "m"),
             output_file=parcels.ParticleFile("tracks.parquet", outputdt=np.timedelta64(6, "h")))
df = parcels.read_particlefile("tracks.parquet")   # polars DataFrame
```

Kernels take `(particles, fieldset)` and act on all particles at once, so use NumPy masks in place of `if`. Positions are `t`, `z`, `y`, `x`, and moves are `dx`, `dy`, `dz`. Put state-handling kernels last. `add_constant` became `add_context`, and repeated releases go through the starting times in `t`. Output is Parquet with a `particle_id` column; `parcels.particlefile_to_v3_zarr()` converts it for old scripts.

Docs: https://docs.parcels-code.org/en/latest/user_guide/v4-migration.html
