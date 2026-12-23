---
name: sensorleak
description: sensorLeak, R audit for train/test leakage in environmental sensor data. Use when checking whether a split shares sensors, nearby sites or overlapping time between training and test rows.
license: CC0-1.0
metadata:
  package: cran:sensorLeak
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Run the audit on a data frame that already has a split column, before you trust a test score. Read each finding against the question the split answers. The temporal check lists every test row at or before the end of training, so a leave-site-out split over a common period always reports temporal findings; a shared sensor is fine when the aim is forecasting at known sites.

```r
# install.packages("sensorLeak")
library(sensorLeak)
d <- data.frame(timestamp = as.POSIXct("2026-01-01", tz = "UTC") + 3600 * 0:199,
                sensor_id = rep(c("S1", "S2", "S3", "S4"), 50),
                lat = rep(c(13.08, 13.09, 13.30, 13.50), 50),
                lon = rep(c(80.27, 80.28, 80.40, 80.60), 50))
d$split <- ifelse(d$sensor_id %in% c("S1", "S3"), "train", "test")
a <- sensor_audit(d, time = "timestamp", sensor = "sensor_id", split = "split",
                  lat = "lat", lon = "lon", spatial_threshold = 5)
summary(a)   # details in a$temporal, a$sensor, a$spatial
```

`spatial_threshold` is in kilometres and defaults to 1; set it to the range of spatial correlation in your data. The audit leaves out overlapping lag windows: call `check_window_leakage()` for those. The spatial check reports pairs of rows, so pass one row per site when the data are long.

Docs: https://github.com/division55/sensorLeak
