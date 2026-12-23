---
name: zarr-python
description: zarr-python 3, chunked array storage. Use when creating, sharding or reading Zarr arrays in Python, porting zarr 2 code, or handling codec errors.
license: CC0-1.0
metadata:
  package: pypi:zarr
  version: "3.5.0"
  checked: "2026-12-23"
  example: read
---

Version 3 writes Zarr format 3 by default and needs Python 3.12 or newer. Pass `zarr_format=2` for readers that lack format 3.

```python
import zarr
from zarr.errors import UnknownCodecError
from zarr.registry import get_codec_class

z = zarr.create_array("t.zarr", shape=(400, 400), chunks=(100, 100), shards=(200, 200),
                      dtype="float32", dimension_names=["y", "x"], overwrite=True)
z[:] = 0.5
root = zarr.open_group("g.zarr", mode="w")
root.create_array("t2m", shape=(10,), chunks=(5,), dtype="f4")
```

Each shard is one stored object and must be a whole multiple of the chunk size. Set `dimension_names` so xarray can open the array. Stores live in `zarr.storage`: `LocalStore`, `ObjectStore`, `FsspecStore` and `ZipStore`.

Since 3.4.0 a missing codec raises `zarr.errors.UnknownCodecError`, so `except KeyError` around `get_codec_class` no longer catches it, and metadata is parsed more strictly. Since 3.4.2 reading data saved with the `pickle` codec raises `PickleCodecDisabledError` until you set `array.allow_unsafe_pickle_decode` in `zarr.config` and enable the matching numcodecs switch. Do that only for stores you trust.

Version 3.5.0 (23 December 2026) removes `zarr.tree` and the `Array.compressor` property, both deprecated since 3.0.0: call `Group.tree()` and read `Array.compressors`, where `compressors[0]` is the old value for a format 2 array. It needs numcodecs 0.18.0 or newer. An `ObjectStore` pickled by an earlier version does not load in 3.5.0, so run the same version on a Dask client and its workers. The example above was run on 3.4.2 and compared with the 3.5.0 release notes.

Docs: https://zarr.readthedocs.io/en/stable/
