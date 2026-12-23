---
name: pystac
description: PySTAC, the Python library for creating and reading STAC catalogues. Use when building items, adding extension fields, or validating STAC metadata.
license: CC0-1.0
metadata:
  package: pypi:pystac
  version: "1.16.1"
  checked: "2026-12-23"
  example: ran
---

```python
from datetime import datetime, timezone
import pystac
from pystac.extensions.projection import ProjectionExtension

item = pystac.Item("dem-1", {"type": "Point", "coordinates": [-4.2, 51.1]},
                   [-4.2, 51.1, -4.2, 51.1], datetime(2026, 1, 1, tzinfo=timezone.utc), {})
item.add_asset("dem", pystac.Asset("dem.tif", media_type=pystac.MediaType.COG, roles=["data"]))
proj = ProjectionExtension.ext(item, add_if_missing=True)
proj.code = "EPSG:32630"
item.validate()
```

Since 1.15 the project is split into `pystac-core` and one `pystac-ext-*` package per extension. `pip install pystac` still installs all of them and the `pystac.extensions.*` imports work as before. Install `pystac-core` alone for a smaller set of dependencies.

Files are written as STAC 1.1.0. In the projection extension, set `code` with an authority string; `epsg` is the older field. Read extension values through `item.ext`, for example `item.ext.proj.code`.

`validate()` needs `pip install "pystac[validation]"`. Since 1.16 it checks extensions against schemas shipped with the packages. It still downloads the schema of an extension that has no package, such as `processing`.

Docs: https://pystac.readthedocs.io/en/stable/
