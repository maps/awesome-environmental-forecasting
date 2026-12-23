---
name: suwo
description: suwo, one R interface to wildlife photos, sounds and video in GBIF, iNaturalist, Macaulay Library, WikiAves and Xeno-canto. Use when collecting labelled media of a species to train or test a classifier.
license: CC0-1.0
metadata:
  package: cran:suwo
  version: "0.2.2"
  checked: "2026-12-23"
  example: ran
---

Each `query_*()` function returns a table with the same 14 columns, so results from several sources stack with `merge_metadata()`. The same recording often sits in two sources. Run `find_duplicates()` and then `remove_duplicates()` before you split training and test data.

State `format` every time, because it defaults to `"image"`. Put a Xeno-canto key in the environment variable `xc_api_key`. WikiAves needs `access_wikiaves()` first. Macaulay needs a CSV that you export from its website, passed in `files`. GBIF, iNaturalist and the table functions need no account. Media keep their owners' licences: use `all_data = TRUE` to see the extra source fields, and check the terms before publishing. `download_media()` saves the files named in the table to `path`.

```r
# install.packages("suwo")
library(suwo)
photos <- query_inaturalist(species = "Phaethornis anthophilus", format = "image")
head(photos[, c("repository", "date", "latitude", "longitude", "file_url")])
# download_media(photos[1:20, ], path = "media")
```

Docs: https://docs.ropensci.org/suwo/
