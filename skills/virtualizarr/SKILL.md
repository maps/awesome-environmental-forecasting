---
name: virtualizarr
description: VirtualiZarr, opens NetCDF, HDF5 and GRIB archives as one virtual Zarr store without copying data. Use when combining many archive files into a cloud-readable cube or replacing kerchunk scripts.
license: CC0-1.0
metadata:
  package: pypi:virtualizarr
  version: "2.8.0"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install "virtualizarr[hdf,icechunk]"`. Every open call needs a parser and an object store registry, and the registry comes from `obspec_utils` since 2.4.

```python
import icechunk
from obspec_utils.registry import ObjectStoreRegistry
from obstore.store import LocalStore
from virtualizarr import open_virtual_mfdataset
from virtualizarr.parsers import HDFParser

registry = ObjectStoreRegistry({"file:///": LocalStore()})
vds = open_virtual_mfdataset(urls, parser=HDFParser(), registry=registry,   # urls: file:///data/a.nc
                             combine="nested", concat_dim="time")
session = repo.writable_session("main")           # repo: an icechunk.Repository
vds.vz.to_icechunk(session.store)
session.commit("add references")
```

A virtual dataset only supports combining and renaming, so write it out before computing. The Icechunk repository needs a `VirtualChunkContainer` for the source prefix in its config, and `authorize_virtual_chunk_access` when opened. All files must share chunking, codecs and scale factors. A `scale_factor` that differs between files raises no error and gives wrong values.

For GRIB, install `virtualizarr[grib]` and import `GribberishParser` from `gribberish.virtualizarr`. It puts variables in groups by level and step type, so open the file with `open_virtual_datatree`. Since 2.7 `ManifestArray` has no `.chunks`. Since 2.8 the netCDF3 and FITS parsers take no `reader_options`.

Docs: https://virtualizarr.readthedocs.io/en/stable/
