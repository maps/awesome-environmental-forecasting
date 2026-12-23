---
name: seqcomp
description: seqcomp, R tests of whether one probabilistic forecaster beats another that stay valid under continuous monitoring. Use when comparing live forecasts repeatedly, or choosing among three or more models over time.
license: CC0-1.0
metadata:
  package: cran:seqcomp
  version: "0.3.0"
  checked: "2026-12-23"
  example: ran
---

A Diebold-Mariano test is valid once, at a sample size fixed in advance. seqcomp gives confidence sequences and e-processes you may check after every new outcome and stop when you like.

`compare_forecasts()` takes probabilities for a binary outcome. Scores are positively oriented, so a positive `estimate` favours `p`. Declare that `p` beats `q` when `e_pq` reaches `2 / alpha` (40 at `alpha = 0.05`), the package's threshold for watching both directions.

```r
# install.packages("seqcomp")
library(seqcomp)
y <- rbinom(300, 1, 0.55)
p <- ifelse(y == 1, 0.62, 0.38)
q <- rep(0.5, 300)
out <- compare_forecasts(p, q, y, scoring_rule = "brier", alpha = 0.05)
tail(out[, c("t", "estimate", "lower", "upper", "e_pq", "e_qp")], 1)
```

The bounds need a bounded score: Brier and spherical use the empirical Bernstein sequence, and `"log"` switches to an asymptotic one and stops with an error unless you set `compute_e = FALSE`. For continuous forecasts compute `crps_normal()` or `crps_empirical()` yourself and use the lower-level functions. For forecasts more than one step ahead use `eprocess_lag()` or `split_streams()`. For three or more models use `smcs_compare()`.

Docs: https://alasgarliakbar.github.io/seqcomp/
