---
name: cell2firer
description: Cell2FireR, R wrapper and Shiny app for the Cell2Fire cellular fire-spread simulator. Use when running many ignition or weather scenarios over a fuel raster from R.
license: CC0-1.0
metadata:
  package: github:fpirotti/Cell2FireR
  version: "0.0.0.9820"
  checked: "2026-12-23"
  example: read
---

The package drives a separate executable. Fetch it once with `getCell2Fire()`; the archive holds x86-64 builds for Linux and Windows only, so on a Mac or ARM machine compile Cell2Fire yourself and pass `c2f_bin_path`.

Two defaults fail in this version. `ignition_mode` must be given, and the bundled weather file raises a warning that makes the run return NULL, so pass your own `wea_file` whose last line ends with a newline. The lookup tables sit in `app/templates`; the README's `templates` path is empty.

```r
# remotes::install_github("fpirotti/Cell2FireR"); Cell2FireR::getCell2Fire()
library(Cell2FireR)
run <- run_cell2fire(
  fuel = "land/fuels.tif", fuel_model = "0. Scott & Burgan",
  input_folder = "land", out_folder = "runs",            # both must exist
  ignition_mode = "0. Uniformly distributed random ignition",
  wea_file = "Weather.csv", nsims = 10, sim_threads = 4,
  template_dir = system.file("app/templates", package = "Cell2FireR"))
run$process$wait(); run$outputFolder
```

Add `dry = TRUE` to get the command line without running. Other rasters in `input_folder` need the names Cell2Fire expects: `elevation.tif`, `slope.tif`, `saz.tif`, `cbh.tif`, `cbd.tif`. `runWildfireApp()` opens the app.

Docs: https://github.com/fpirotti/Cell2FireR
