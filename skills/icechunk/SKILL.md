---
name: icechunk
description: Icechunk, versioned and transactional storage for Zarr. Use when writing Zarr stores that need commits, branches, time travel or safe appends, or when opening an existing Icechunk repository.
license: CC0-1.0
metadata:
  package: pypi:icechunk
  version: "2.6.0"
  checked: "2026-12-23"
  example: ran
---

Reach for Icechunk when readers must keep a consistent view while a writer appends. It needs Python 3.12 or newer and works through a session store.

```python
# pip install icechunk xarray      (icechunk does not install xarray)
import icechunk, xarray as xr
from icechunk.xarray import to_icechunk

repo = icechunk.Repository.create(icechunk.local_filesystem_storage("/data/repo"))
session = repo.writable_session("main")
to_icechunk(ds, session)                          # append_dim="time" to add steps later
first = session.commit("first load")

old = xr.open_zarr(repo.readonly_session(snapshot_id=first).store, consolidated=False)
now = xr.open_zarr(repo.readonly_session("main").store, consolidated=False)
```

A session becomes read-only after `commit`, so open a new one for the next write. Use object storage such as `icechunk.s3_storage` when several processes commit, because the local filesystem store is unsafe for concurrent commits.

Version 2 reads and writes version 1 repositories. `icechunk.upgrade_icechunk_repository(repo, dry_run=False)` converts one permanently, after which 1.x clients cannot open it. In 2.0 `commit` takes `rebase_with` and `rebase_tries` by keyword only, `ChunkType` members are lower case, and `manifest_files` became `list_manifest_files`.

Docs: https://icechunk.io/en/stable/
