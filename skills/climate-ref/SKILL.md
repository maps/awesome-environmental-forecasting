---
name: climate-ref
description: Climate-REF, the CMIP Rapid Evaluation Framework, which runs ESMValTool, PMP and ILAMB diagnostics over CMIP6 and CMIP7 output. Use when you need to evaluate climate model runs with the `ref` command.
license: CC0-1.0
metadata:
  package: pypi:climate-ref
  version: "0.21.0"
  checked: "2026-12-23"
  example: ran
---

`climate-ref` needs a diagnostic provider. The commands below use the example provider; install `climate-ref[aft-providers]` for the real ones and create their environments with `ref providers setup`. Python 3.12 or later is required, on Linux or macOS.

Set `REF_CONFIGURATION` first, because the database, software and results all go there. Pass `--provider` to `ref solve`, or it schedules every installed provider; `--dry-run` lists the work. Fetching both registries below takes about 570 MB, and the full obs4REF collection about 30 GB.

Version 0.21 removed `climate_ref_core.cmip6_to_cmip7` and `ConvertedCMIP7Request`: ingest published CMIP7 files with `--source-type cmip7`. Versions 0.18.0 to 0.20.3 recorded the wrong input datasets for some executions when obs4REF was ingested. Upgrading leaves those records as they are; back up the database and run the project's `scripts/repair-execution-datasets.py`.

```sh
# pip install climate-ref climate-ref-example
export REF_CONFIGURATION=$PWD/ref-quickstart
D=$REF_CONFIGURATION/datasets
ref config init
ref datasets fetch-data --registry sample-data --output-directory $D/sample-data
ref datasets fetch-data --registry quickstart --output-directory $D/quickstart
ref datasets ingest --source-type cmip6 $D/sample-data/CMIP6
ref datasets ingest --source-type obs4ref $D/quickstart/obs4REF
ref solve --provider example
ref executions list-groups     # NetCDF output is in $REF_CONFIGURATION/results
```

Docs: https://climate-ref.readthedocs.io/en/latest/
