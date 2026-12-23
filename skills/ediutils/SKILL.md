---
name: ediutils
description: EDIutils, an R client for the Environmental Data Initiative repository, home of LTER data. Use when searching, downloading or publishing ecological data packages, or when EDI requests return a 403 error.
license: CC0-1.0
metadata:
  package: cran:EDIutils
  version: "3.0.1"
  checked: "2026-12-23"
  example: read
---

Reading now needs a key as well. Without one, search, revision lists and file names all returned "403 Forbidden, Public Access not authorized" when we tried them, although the README asks for a login only to upload. Create a free profile and key at auth.edirepository.org, then set `EDI_API_KEY` or call `login(key = "...")`. This needs EDIutils 3.0.0 or newer.

A package id is `scope.identifier.revision`, such as "knb-lter-cap.691.2", and each revision is fixed, so ask for the newest. `read_data_entity()` returns raw bytes to pass to your reader. Functions that took a distinguished name, such as `list_user_data_packages()`, now take the EDI-ID from your profile page, and `create_dn()` no longer works. Test uploads with `env = "staging"`.

```r
install.packages("EDIutils")
library(EDIutils)
login(key = Sys.getenv("EDI_API_KEY"))
hits <- search_data_packages('q=keyword:disturbance&fl=packageid,title&rows=10')
rev  <- list_data_package_revisions("knb-lter-cap", 691, filter = "newest")
id   <- paste("knb-lter-cap", 691, rev, sep = ".")
files <- read_data_entity_names(id)
raw   <- read_data_entity(id, files$entityId[1])
df    <- readr::read_csv(raw)
```

Docs: https://docs.ropensci.org/EDIutils/articles/search_and_access.html
