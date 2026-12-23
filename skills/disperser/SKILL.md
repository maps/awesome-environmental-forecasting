---
name: disperser
description: disperseR, an R package that labels phases in animal tracks. Use when separating settled periods from dispersal, exploratory loops and transits in GPS tracks spanning weeks or months.
license: CC0-1.0
metadata:
  package: cran:disperseR
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("disperseR")`. A two-state hidden Markov model is only the first step; the phases come from density clustering of locations over days, so a resting disperser is not called settled.

```r
library(disperseR)
eps <- get.epsilon(sim_states)      # regular fixes with an HMM state column
arp <- get.arp(sim_states, epsilon = eps, delta.days = 2, pct.state1 = 0.2)
mov <- class.mov(link.arp(arp, thres = 24 * 3600))
mov
phase.summary(mov)
draw.timeline(mov)
```

ARP is a settled area. Type 0 is movement before the first one, Type 1 a loop back, Type 2 a move to a new area and Type 3 a move between known areas. Version 0.1.0 labels a track that ends in motion `Type 2 or Type 1`, though it could also be Type 3; 0.2.0, so far only on GitHub, calls it `Undetermined`.

For raw fixes in projected coordinates, run `divide.track.by.gap()`, `resample.ctmm()` and `fitHMM.wrap()` first. Always set `delta.days` and `pct.state1`, since leaving them out skips those filters with a warning. `delta.days` counts from first to last fix in a cluster, so two brief visits days apart can pass as settled.

Docs: https://github.com/cherraiz/disperseR
