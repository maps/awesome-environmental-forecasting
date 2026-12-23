---
name: vera-forecasting-challenge
description: VERA Forecasting Challenge, reservoir water-quality forecasts scored daily. Use when getting its targets, or formatting, validating or submitting a forecast for Falling Creek or Beaverdam Reservoir.
license: CC0-1.0
metadata:
  package: github:LTREB-reservoirs/vera4castHelpers
  version: "0.1"
  checked: "2026-12-23"
  example: ran
---

Forecast 1 day to 10 years ahead for `fcre`, `bvre` or the stream `tubr`. Read variable names from the target file, because the web page lists only some of them; `WaterLevel_m_mean` was added in October 2026. Focal depths are 1.6 m at `fcre` and 1.5 m at `bvre`, and `depth_m` is `NA` for variables without a depth.

Every forecast needs uncertainty: a listed `family` with its parameters, or `ensemble`. A `model_id` containing `example` needs no registration and is left out of analyses. When the validator returns `TRUE`, `vera4castHelpers::submit(f)` uploads the file; pass `first_submission = FALSE` after the first one. It uploads without a further prompt. Give `submit()` a path with a folder in it, because a bare file name makes it write to the root of the disk and fail.

```r
# remotes::install_github("LTREB-reservoirs/vera4castHelpers")
url <- "https://amnh1.osn.mghpcc.org/bio230121-bucket01/vera4cast/targets/project_id=vera4cast/duration=P1D/daily-insitu-targets.csv.gz"
obs <- subset(readr::read_csv(url), site_id == "fcre" & variable == "Temp_C_mean" & depth_m == 1.6)
last <- tail(na.omit(obs$observation), 1); today <- Sys.Date()
fc <- expand.grid(parameter = c("mu", "sigma"), h = 1:7)
fc <- data.frame(project_id = "vera4cast", model_id = "rw_example", datetime = today + fc$h,
  reference_datetime = today, duration = "P1D", site_id = "fcre", depth_m = 1.6,
  family = "normal", parameter = fc$parameter, variable = "Temp_C_mean",
  prediction = ifelse(fc$parameter == "mu", last, 0.5 * sqrt(fc$h)))
f <- file.path(tempdir(), paste0("daily-", today, "-rw_example.csv")); write.csv(fc, f, row.names = FALSE)
vera4castHelpers::forecast_output_validator(f)
```

Docs: https://www.ltreb-reservoirs.org/vera4cast/instructions.html
