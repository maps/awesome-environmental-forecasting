---
name: mixtime
description: mixtime, R time vectors that can mix months, quarters, weeks and calendars. Use when one series changes reporting frequency, or a tsibble needs time zones, fortnights or fractional months.
license: CC0-1.0
metadata:
  package: cran:mixtime
  version: "0.5.2"
  checked: "2026-12-23"
  example: ran
---

One vector can hold several granularities, so `c(yearquarter(d), yearmonth(d))` works, and it can serve as a tsibble index. `linear_time()` and `cyclical_time()` build any unit from a calendar such as `cal_gregorian` or `cal_isoweek`; helpers cover the common ones.

Load order matters. mixtime masks `yearmonth()`, `yearquarter()` and `yearweek()` from tsibble, and `date()`, `months()` and `quarters()` from base R, so write `mixtime::yearmonth()` when both are attached. Vectors are discrete by default; `discrete = FALSE` keeps the fraction of the period elapsed. Since 0.5.1 `as.numeric(month_of_year(8))` is 8, where older versions gave 7. Modelling functions cannot use a vector that mixes granularities: `lm()` raises an error, and fable warns and returns a null model. Methods such as `mean()` and `summary()` for these vectors are still unreleased.

```r
# install.packages("mixtime")
library(mixtime)

d <- as.Date("2026-02-22")
yearmonth(d) + 0:3
c(yearquarter(d), yearmonth(d))
yearmonth(d, discrete = FALSE)               # 2026 Feb 75.0%
time_floor(date(d), cal_gregorian$month(1L))
tsibble::tsibble(time = mixtime::yearmonth(d) + 0:35, y = rnorm(36), index = time)
```

Docs: https://pkg.mitchelloharawild.com/mixtime/
