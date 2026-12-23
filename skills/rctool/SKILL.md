---
name: rctool
description: rCTOOL, an R version of the C-TOOL model of soil organic carbon turnover in topsoil and subsoil. Use when simulating farm soil carbon stocks month by month from residue and manure inputs.
license: CC0-1.0
metadata:
  package: cran:rCTOOL
  version: "3.1.0"
  checked: "2026-12-23"
  example: ran
---

Build five objects, then call `run_ctool()`: period, carbon inputs, management, soil and starting pools, plus a monthly temperature table with columns `month` and `Tavg` (°C). Its rows are matched to the simulation by position, so row one must be the first simulated month. Stocks and inputs are in Mg of carbon per hectare. Topsoil is 0 to 25 cm and subsoil 25 to 100 cm, so `Csoil_init` is the stock to one metre.

`soil_config()` has defaults for every argument, including clay content and the starting stock, so a forgotten argument raises no error; set your site's values. Clay is a fraction. Carbon inputs are yearly and read by position: row one of `Cin_top`, `Cin_sub` and `Cin_man` is the first year, row two the second, and later rows are ignored without a message, so do not repeat a year's value for each month. The first 12 rows of the allocation columns say what share of a year's input lands in each month. Bring your own temperature data: `set_monthly_temperature_data()` takes a CSV path, a data frame or a vector and downloads nothing. From a vector it returns only `Tavg`, so add the `month` column yourself or `run_ctool()` stops.

```r
library(rCTOOL)
data(basic_example); data(scenario_temperature)
period <- define_timeperiod(yr_start = 1951, yr_end = 2019)
cin    <- define_Cinputs(management_filepath = basic_example)
mgmt   <- management_config(management_filepath = basic_example, f_man_humification = 0.192)
soil   <- soil_config(Csoil_init = 105, Cproptop = 0.55, clay_top = 0.11, clay_sub = 0.20,
                      f_hum_top = 0.533, f_rom_top = 0.405, f_hum_sub = 0.387, f_rom_sub = 0.610)
pools  <- initialize_soil_pools(cn = 12, soil_config = soil)
out <- run_ctool(time_config = period, cin_config = cin, m_config = mgmt,
                 t_config = scenario_temperature, s_config = soil, soil_pools = pools)
tail(out[, c("yrs", "mon", "C_topsoil", "SOC_stock", "em_CO2_total")])
```

Docs: https://github.com/francagiannini/rCTOOL
