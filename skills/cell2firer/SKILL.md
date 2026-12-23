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

Work on a copy of your fuel raster and store it as a 32-bit type: the function converts an 8 or 16-bit file to `<name>_INT4U.tif` and deletes the original.

Two defaults fail in this version. `ignition_mode` must be given, and the bundled weather file raises a warning, after which you get the warning text back and nothing runs, so pass your own `wea_file` whose last line ends with a newline. The Portugal fuel model stops with an error in single-weather mode. The lookup tables sit in `app/templates`; the README's `templates` path is empty.

```r
# remotes::install_github("fpirotti/Cell2FireR"); Cell2FireR::getCell2Fire()
library(Cell2FireR)
run <- run_cell2fire(
  fuel = "land/fuels.tif", fuel_model = "0. Scott & Burgan",
  elevation = "land/dem.tif",
  input_folder = "land", out_folder = "runs",            # both must exist
  ignition_mode = "0. Uniformly distributed random ignition",
  wea_file = "Weather.csv", nsims = 10, sim_threads = 4,
  template_dir = system.file("app/templates", package = "Cell2FireR"))
log <- run$process$read_all_output_lines(); run$process$wait(); run$outputFolder
```

Read the log before you wait: `wait()` alone can hang once the log fills the pipe. Pass every raster by argument (`elevation`, `slope`, `saz`, and `cbh`, `cbd`, `ccf`, `hm` with `crown = TRUE`): files that merely sit in `input_folder` are ignored. Add `dry = TRUE` to get the command line without running. `runWildfireApp()` opens the app.

Docs: https://github.com/fpirotti/Cell2FireR
