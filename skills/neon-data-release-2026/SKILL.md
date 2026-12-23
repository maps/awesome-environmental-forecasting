---
name: neon-data-release-2026
description: NEON RELEASE-2026, the fixed, citable version of NEON's ecological data. Use when a study needs NEON data that will not change, when citing NEON, or when code asks for an older airborne release.
license: CC0-1.0
metadata:
  package: url:https://www.neonscience.org/data-samples/data-management/data-revisions-releases/release-2026
  version: "2026"
  checked: "2026-12-23"
  example: read
---

RELEASE-2026 came out on 23 January 2026 with 169 products. Sensor data run to June 2025. Field observations and airborne data run to December 2024. Anything later is provisional and can change, so fetch it in a separate call with `release="PROVISIONAL", include.provisional=TRUE`. Adding `include.provisional=TRUE` to a call that names RELEASE-2026 only gives a warning and returns the release data.

Name the release in every download: the default, `release="current"`, moves on when the next one appears. Releases stay available except for airborne (AOP) data, where only the current year's is kept and older DOIs are withdrawn. RELEASE-2026 airborne files are promised only until December 2026, when NEON starts replacing them. Keep your own copy of any airborne files a paper depends on. Some products have dates or sites left out, including 2024 ground beetles, and the release page lists them.

Since 30 June 2026 every download needs a free NEON API token, and the licence is CC BY 4.0 where it used to be CC0. Product metadata, including release DOIs, is readable without a token at `https://data.neonscience.org/api/v0/products/DP1.10003.001`.

```r
# install.packages("neonUtilities")
library(neonUtilities)
birds <- loadByProduct(dpID = "DP1.10003.001", site = "ABBY",
                       release = "RELEASE-2026", check.size = FALSE,
                       token = Sys.getenv("NEON_TOKEN"))
```

Docs: https://www.neonscience.org/data-samples/data-management/data-revisions-releases/release-2026
