---
name: ai-hydro
description: AI-Hydro (aihydro-tools), an MCP server of hydrology research tools. Use when an agent should delineate a basin from a US river gauge, fetch flow and climate, compute flow signatures or train a runoff model.
license: CC0-1.0
metadata:
  package: pypi:aihydro-tools
  version: "2.12.0"
  checked: "2026-12-23"
  example: ran
---

Install the `all` extra. A plain install starts and reports "READY", then `delineate_watershed` fails on missing packages. Model training also needs the `modelling` extra, which brings PyTorch. The command is `aihydro-mcp`.

The server lists 184 tools, which is a lot of context, so allow only the ones you need if your client can. One of them, `run_python`, runs code on your machine.

Work in a session. Use the same `session_id` in each call and run them in order, because signatures need the basin and the flow first. Get flow with `data_fetch`; the older `fetch_streamflow_data` is marked for removal in the next minor release. Set `workspace_dir` so data files land where you want them. Flow comes from the current USGS Water Data API, converted to m³/s. `extract_hydrological_signatures` defaults to 1989 to 2009, so pass your dates. Confidence intervals need at least ten complete water years.

```sh
pip install "aihydro-tools[all]" && aihydro-mcp --diagnose
claude mcp add aihydro -- aihydro-mcp
# then call, in order:
# start_session         {"session_id": "piscataquis", "workspace_dir": "/path/to/work"}
# delineate_watershed   {"gauge_id": "01031500", "session_id": "piscataquis"}
# data_fetch            {"variable": "streamflow", "gauge_id": "01031500", "start": "2015-10-01", "end": "2020-09-30", "session_id": "piscataquis"}
# extract_hydrological_signatures {"session_id": "piscataquis", "start_date": "2015-10-01", "end_date": "2020-09-30"}
```

Docs: https://ai-hydro.github.io/AI-Hydro/
