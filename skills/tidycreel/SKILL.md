---
name: tidycreel
description: tidycreel, an R package for angler creel surveys. Use when designing a creel survey or estimating fishing effort, catch rate or total catch from counts and interviews, including bus-route, camera and aerial designs.
license: CC0-1.0
metadata:
  package: cran:tidycreel
  version: "9.0.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("tidycreel")`. Start from `creel_design()`, attach data, then estimate.

```r
library(tidycreel)
design <- creel_design(example_calendar, date = date, strata = day_type)
counts <- prep_counts_daily_effort(example_counts, date = date, strata = day_type,
  daily_effort = effort_hours)
design <- add_counts(design, counts)
design <- add_interviews(design, example_interviews, catch = catch_total, effort = hours_fished,
  harvest = catch_kept, n_anglers = n_anglers, trip_status = trip_status, trip_duration = trip_duration)
estimate_effort(design)
estimate_catch_rate(design)
tibble::as_tibble(estimate_total_catch(design))
```

Pass `n_anglers`. Without it the rate is per party-hour while effort is per angler, and the total is wrong for parties larger than one. `add_counts()` treats raw columns as instantaneous counts, so send angler-hours through `prep_counts_daily_effort()` first. Rates use complete trips by default, or all trips if `add_interviews()` was given `interview_type = "roving"`.

In 9.0.0 `est_length_distribution()` and `est_age_distribution()` return season catch totals and need counts on the design. Intervals now use Student's t. `standardize_species()` returns `NA` for group names such as "perch" or "bass" unless you map them in `custom_codes`.

Docs: https://chrischizinski.com/tidycreel/
