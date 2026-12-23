---
name: earthdatalogin
description: earthdatalogin, an R package that signs in to NASA Earthdata so terra, sf and stars can read NASA files by URL. Use when an R script needs NASA data or stops for missing Earthdata credentials.
license: CC0-1.0
metadata:
  package: cran:earthdatalogin
  version: "0.0.7"
  checked: "2026-12-23"
  example: read
---

Since 0.0.6 the package ships no shared account, so each user registers at urs.earthdata.nasa.gov. Call `edl_netrc()` once per session. The first time, it reads its arguments, then `EARTHDATA_USER` and `EARTHDATA_PASSWORD`, then `~/.netrc`, and saves its own copy. Later calls reuse that copy and ignore changed variables, so pass `username` and `password` to replace it. It returns `TRUE` invisibly when NASA accepts the login. Prefer it to `edl_s3_token()`, which works only inside AWS us-west-2.

`edl_search()` needs no login. In 0.0.7 a date-only end now includes that whole day, so older scripts return more granules. It keeps only links titled "Download"; for some collections, including ICESat-2 ATL08, that leaves an empty vector. If you get none, repeat with `parse_results = FALSE` and take the URLs from each item's `links`.

```r
install.packages("earthdatalogin")
library(earthdatalogin)
urls <- edl_search(short_name = "MUR-JPL-L4-GLOB-v4.1",
                   temporal = c("2021-12-30", "2021-12-31"))
edl_netrc()                                   # saved login, else the environment or ~/.netrc
edl_download(urls[1], dest = "sst.nc")
sst <- terra::rast("sst.nc")
# GeoTIFF links can be read in place: terra::rast(url, vsi = TRUE)
```

Docs: https://boettiger-lab.github.io/earthdatalogin/
