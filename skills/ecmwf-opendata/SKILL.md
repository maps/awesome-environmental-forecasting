---
name: ecmwf-opendata
description: ecmwf-opendata, ECMWF's Python client for its free IFS and AIFS forecast files. Use when downloading chosen fields, steps or ensemble members from ECMWF open data to GRIB.
license: CC0-1.0
metadata:
  package: pypi:ecmwf-opendata
  version: "0.3.35"
  checked: "2026-12-23"
  example: ran
---

Version 0.3.35 adds `resol="0p1"`, set on the `Client` or per request. The default is still `0p25`, and only `model="ifs"` has 0.1° data. The model names are `ifs`, `aifs-single` and `aifs-ens`.

At 0.1° surface and pressure-level fields sit in separate files. Passing `levtype="sfc"` or `levtype="pl"` restricts the request to one of them; without it the client reads both. Soil fields sit in the `sfc` file but need `levtype="sol"`; `"sfc"` finds none. Leave out `date` and `time` to get the latest matching run, and read `result.datetime` to learn which one came back.

`source` accepts `ecmwf`, `aws`, `google` or `azure`; the cloud copies avoid the portal's connection limit. After a dropped connection or a busy server, a request waits 120 seconds and retries up to 500 times by default, so a script can appear to hang; a missing file fails at once. Lower `retry_after` and `maximum_retries` for interactive use.

```python
# pip install ecmwf-opendata
from ecmwf.opendata import Client

client = Client(source="google", model="ifs", resol="0p1", retry_after=10, maximum_retries=5)
r = client.retrieve(type="fc", step=24, levtype="sfc",
                    param=["2t", "msl"], target="sfc.grib2")
print(r.datetime)
client.retrieve(type="fc", step=24, levtype="pl",
                param="t", levelist=850, target="t850.grib2")
```

Docs: https://github.com/ecmwf/ecmwf-opendata
