---
name: ecmwf-open-data
description: ECMWF open data, the free real-time IFS and AIFS forecasts as GRIB2. Use when choosing a free global forecast source, or when building ECMWF file URLs, schedules or archives.
license: CC0-1.0
metadata:
  package: url:https://data.ecmwf.int/forecasts/
  version: "none"
  checked: "2026-12-23"
  example: ran
---

IFS has been published at 0.1° as well as 0.25° since 20 October 2026. AIFS stays at 0.25°. The two IFS grids differ in layout and timing: a 0.25° step is one file, a 0.1° step is a `-sfc` file (surface and soil) plus a `-pl` file, and 0.1° arrives about two hours after 0.25°.

The portal keeps the last 12 runs, about two to three days, so save what you will need for verification. It limits simultaneous connections; the same files are on AWS, Google Cloud and Azure. The `.index` file beside each GRIB file gives byte offsets for each field, so you can fetch one field with an HTTP range request. The `ecmwf-opendata` and Herbie packages do that for you. The licence is CC-BY-4.0 and requires attribution to ECMWF.

```sh
# <date>/<HH>z/<model>/<resolution>/<stream>/<date><HH>0000-<step>h-<stream>-<type>[-sfc|-pl].grib2
B=https://ecmwf-forecasts.s3.eu-central-1.amazonaws.com
D=20261223   # use a recent date
curl -sI $B/$D/00z/ifs/0p1/oper/${D}000000-24h-oper-fc-sfc.grib2
curl -sI $B/$D/00z/ifs/0p1/oper/${D}000000-24h-oper-fc-pl.grib2
curl -sI $B/$D/00z/ifs/0p25/oper/${D}000000-24h-oper-fc.grib2
curl -s  $B/$D/00z/ifs/0p1/oper/${D}000000-24h-oper-fc-sfc.index
```

Docs: https://www.ecmwf.int/en/forecasts/datasets/open-data
