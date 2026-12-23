---
name: usgs-water-data-apis
description: USGS Water Data APIs, version 1. Use when requesting USGS streamflow, groundwater or water-quality data over HTTP, or replacing waterservices.usgs.gov or ogcapi/v0 calls.
license: CC0-1.0
metadata:
  package: url:https://api.waterdata.usgs.gov/ogcapi/v1/
  version: "1"
  checked: "2026-12-23"
  example: ran
---

Use this for direct requests; from R or Python, `dataRetrieval` and `dataretrieval` wrap the same service. A request without `limit` returns 10 rows and no warning. Set `limit` (at most 50,000) and follow the link with `rel: next` until there is none. Rows arrive unsorted and `value` is a string.

Site ids carry the agency, as in `USGS-01646500`. Collections include `daily`, `continuous` (at most three years per query), `latest-continuous`, `field-measurements`, `peaks` and `time-series-metadata`. In v1, `begin` and `end` in the metadata are UTC and replace `begin_utc` and `end_utc`, and `time` in `field-measurements` is a date with the clock time in `time_of_day`. Send a key as the `X-Api-Key` header. The machine-readable index is https://api.waterdata.usgs.gov/llms.txt.

```python
import requests
r = requests.get(
    "https://api.waterdata.usgs.gov/ogcapi/v1/collections/daily/items",
    params={"f": "json", "monitoring_location_id": "USGS-01646500",
            "parameter_code": "00060", "statistic_id": "00003",
            "time": "2026-05-01/2026-06-30", "limit": 1000},
)
r.raise_for_status()
rows = sorted((f["properties"]["time"], float(f["properties"]["value"]))
              for f in r.json()["features"])
```

Docs: https://api.waterdata.usgs.gov/docs/ogcapi/
