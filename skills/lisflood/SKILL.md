---
name: lisflood
description: LISFLOOD, the JRC distributed rainfall-runoff model behind EFAS and GloFAS. Use when running or configuring LISFLOOD catchments, or moving 4.x or 5.0 settings to 5.1.
license: CC0-1.0
metadata:
  package: pypi:lisflood-model
  version: "5.1.0"
  checked: "2026-12-23"
  example: read
---

`pip install lisflood-model` needs PCRaster and GDAL already in the environment, so install those from conda-forge first. conda-forge has PCRaster for Linux x86-64, macOS and Windows, with no Linux arm64 build. The project advises Docker (`jrce1/lisflood`) on Windows.

```bash
conda create --name lisflood "python>=3.10,<3.13" -c conda-forge
conda activate lisflood
conda install -c conda-forge pcraster gdal
pip install lisflood-model
git clone --single-branch --branch master https://github.com/ec-jrc/lisflood-code.git
mkdir lisflood-code/tests/data/LF_ETRS89_UseCase/out
lisflood "$PWD/lisflood-code/tests/data/LF_ETRS89_UseCase/settings/cold.xml"
```

A run is one XML settings file. Start a new one from `src/lisfloodSettings_reference.xml` in the repository.

5.1.0 uses earthkit-hydro for upstream totals and area averages in reported output, on by default through the option `useEarthkitHydro`. Threads are set per task with `numCPUs_parallelNumba`, `numCPUs_routingNumba`, `numCPUs_BLAS` and `numCPUs_soilInit`, where `auto` is the default. Results also change between 4.3 and 5.0: the reservoir module, soil moisture start values and high-altitude snow are new, so recalibrate before comparing.

Docs: https://ec-jrc.github.io/lisflood-code/
