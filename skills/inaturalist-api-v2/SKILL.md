---
name: inaturalist-api-v2
description: iNaturalist API v2, the JSON API for iNaturalist observations and taxa. Use when fetching community species observations over HTTP, or moving code from the v1 API.
license: CC0-1.0
metadata:
  package: url:https://api.inaturalist.org/v2/docs/
  version: "2"
  checked: "2026-12-23"
  example: ran
---

iNaturalist staff said in April 2026 that v2 is out of beta and recommended it for new work. Version 1 still runs and has no shutdown date.

By default v2 returns little more than a `uuid` per record. Name every field you want in `fields`, either as a comma list for top-level fields or in RISON for nested ones, where `!t` means true. `location` is a `"lat,lng"` string.

Reads need no key. Keep to 60 requests a minute and 10,000 a day; the hard limit is 100 a minute. Page through large sets with `order_by=id`, `order=asc` and `id_above` set to the last id. Check `obscured` and `public_positional_accuracy` (metres) before mapping, because threatened species, and records whose observer chose it, have shifted coordinates. `positional_accuracy` describes the true location and leaves out the shift, which is often close to 30 km. Each record has its own `license_code`, and null means all rights reserved.

```sh
curl -G https://api.inaturalist.org/v2/observations \
  -d taxon_name=Danaus%20plexippus -d quality_grade=research \
  -d per_page=2 -d order_by=id -d order=asc -d id_above=100000 \
  --data-urlencode "fields=(id:!t,observed_on:!t,location:!t,obscured:!t,public_positional_accuracy:!t,license_code:!t,taxon:(id:!t,name:!t))"
```

Docs: https://api.inaturalist.org/v2/docs/
