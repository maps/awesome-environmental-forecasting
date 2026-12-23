---
name: earth-engine-python-api
description: The Earth Engine Python API, for running satellite and climate analysis on Google's servers. Use when writing ee code, when a gs:// export or load fails on credentials, or when loading Zarr arrays into Earth Engine.
license: CC0-1.0
metadata:
  package: pypi:earthengine-api
  version: "1.7.57"
  checked: "2026-12-23"
  example: read
---

Install `earthengine-api` and import `ee`. It needs Python 3.11 or newer. Every session names a Google Cloud project registered for Earth Engine.

Since 1 December 2026, anything that touches `gs://`, exports included, needs a Cloud Storage scope in the credentials. The defaults of `ee.Authenticate()` already cover it. Credentials you build yourself, such as a service account with only the `earthengine` scope, fail until you add one. The code below does that for a service account. It cannot add scopes to your own gcloud login; for that, use `ee.Authenticate()`.

Since 1.7.49, `ee.Image.loadZarrV2Array()` and `ee.ImageCollection.loadZarrV2Array()` read Zarr version 2. Give the path to the `.zarray` file. The store needs a `.zmetadata` file in the parent folder, `_ARRAY_DIMENSIONS` attributes with latitude and longitude last, and a bucket in the US multi-region, us-central1 or a dual-region that includes it.

```python
# pip install earthengine-api
import ee, google.auth
creds, _ = google.auth.default(scopes=[
    "https://www.googleapis.com/auth/earthengine",
    "https://www.googleapis.com/auth/devstorage.full_control",
])
ee.Initialize(creds, project="your-project-id")
# interactive use: ee.Authenticate(); ee.Initialize(project="your-project-id")
img = ee.Image("USGS/SRTMGL1_003")
print(img.sample(ee.Geometry.Point(-122.26, 37.87), 30).first().get("elevation").getInfo())
```

Docs: https://developers.google.com/earth-engine/docs/release-notes
