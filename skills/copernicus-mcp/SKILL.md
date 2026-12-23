---
name: copernicus-mcp
description: copernicus-mcp, a local MCP server for the Copernicus Climate Data Store and Copernicus Marine. Use when an agent should find, size, download and log ERA5, CAMS, GloFAS or ocean model data itself.
license: CC0-1.0
metadata:
  package: pypi:copernicus-mcp
  version: "0.7.2"
  checked: "2026-12-23"
  example: ran
---

Install with the extras. The bare package leaves out `cdsapi` and `copernicusmarine`, which do the downloading. Use Python 3.11 to 3.13, because the `pyarrow<22` pin has no wheel for 3.14.

The ten `cds_*` tools appear only when the server finds a Climate Data Store key at start, in `CDSAPI_KEY` or `~/.cdsapirc`. Without one an agent sees only `marine_*` tools. One key covers CDS, ADS and EWDS. Marine downloads need `copernicusmarine login`. Both accounts are free, and some datasets also need their licence accepted on the website once.

Every tool except the two `copernicus_mcp_*` ones takes a single `input` object, and CDS requests go under `inputs`. Work in this order: `cds_search_datasets` (`keyword`), `cds_describe_dataset`, `cds_estimate_request`, `cds_submit_request`, `cds_check_request_status`, `cds_download_request_result`. Size estimates can be several times off. Downloads return a file path and a provenance record.

```sh
pip install "copernicus-mcp[cmems,cds]"
export CDSAPI_KEY=your-token
claude mcp add copernicus -- "$(which copernicus-mcp)" serve
# then call cds_estimate_request with:
# {"input": {"dataset_id": "reanalysis-era5-single-levels", "inputs": {
#   "product_type": ["reanalysis"], "variable": ["2m_temperature"], "year": ["2024"],
#   "month": ["01"], "day": ["01"], "time": ["00:00"],
#   "data_format": "netcdf", "area": [60, -10, 35, 30]}}}
```

Docs: https://github.com/CliDyn/copernicus-mcp
