---
name: clustertrack
description: clusterTrack, an R package that finds use sites in animal telemetry tracks. Use when locating stopovers, nests or staging sites in ARGOS or GPS tracks with irregular timing and repeat visits.
license: CC0-1.0
metadata:
  package: cran:clusterTrack
  version: "0.1.5"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("clusterTrack")`. A site is distinct in both space and time, so a return to the same place later counts as a new cluster.

```r
library(clusterTrack)
data(mini_ruff)   # columns latitude, longitude, time
x <- as_ctdf(mini_ruff, coords = c("longitude", "latitude"), time = "time") |>
  cluster_track()
table(x$cluster)  # 0 means unassigned
summary(x)        # start, stop, tenure and centre of each site
plot(x)
```

Run one animal at a time; the track has no id column. `as_ctdf()` expects longitude and latitude (`s_srs = 4326`) and projects the points to Equal Earth, so coordinates in the result are metres.

`cluster_track()` changes its input by reference as well as returning it. Copy the object first when comparing settings.

Set `deltaT` in days to cap time gaps and `aggregate_dist` in kilometres to merge neighbouring sites. Clusters of three or fewer locations are dropped unless you lower `minCluster`. Lower `z_min` gives tighter clusters with more unassigned points. The interactive maps are in clusterTrack.Vis, which is only on GitHub.

Docs: https://ornitho-logics.github.io/clusterTrack/
