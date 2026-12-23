---
name: copernicusdataspace
description: CopernicusDataspace, an R package that searches and downloads Sentinel data from the Copernicus Data Space. Use when finding Sentinel scenes in R, downloading single bands, or calling Sentinel Hub.
license: CC0-1.0
metadata:
  package: cran:CopernicusDataspace
  version: "0.0.5"
  checked: "2026-12-23"
  example: read
---

A search is a request you narrow with `dplyr` verbs and send with `collect()`. Join the conditions inside `filter()` with `&`. In 0.0.5 a comma keeps only the first condition and drops the rest without a warning, so a date range written with a comma returns scenes outside it. A search returns 10 scenes unless you set `slice_head(n = )`, and nothing tells you more exist. For Sentinel-2 L2A stay at 100 or below and split longer periods. Load `sf` for `st_intersects()`, which takes a bounding box or geometry.

Searching needs no login. Downloads need a free account, and credentials come from environment variables: `CDSE_API_S3ID` and `CDSE_API_S3SECRET` for `dse_stac_download()`, which falls back to `CDSE_API_USERNAME` and `CDSE_API_PASSWORD` when the S3 pair is not set and stops with `HTTP 401 Unauthorized` when neither is; `CDSE_API_USERNAME` and `CDSE_API_PASSWORD` for OData; `CDSE_API_CLIENTID` and `CDSE_API_CLIENTSECRET` for Sentinel Hub. Name the `collection` when downloading; guessing it can fail.

```r
library(CopernicusDataspace); library(dplyr); library(sf)
bbox <- st_bbox(c(xmin = 5.261, ymin = 52.680, xmax = 5.319, ymax = 52.715), crs = 4326)
scenes <- dse_stac_search_request("sentinel-2-l2a") |>
  filter(datetime >= "2025-06-01T00:00:00Z" & datetime <= "2025-06-30T00:00:00Z" &
           `eo:cloud_cover` < 20) |>
  st_intersects(bbox) |> slice_head(n = 5) |> collect()
dse_stac_download(asset_id = scenes$id[1], asset = "B04_10m",
                  collection = "sentinel-2-l2a", destination = tempdir())
```

Docs: https://github.com/pepijn-devries/CopernicusDataspace
