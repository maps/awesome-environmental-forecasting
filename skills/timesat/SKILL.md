---
name: timesat
description: TIMESAT 4 for Python, which fits seasonal curves to satellite time series and returns season start, end and length. Use when extracting phenology from vegetation-index rasters without MATLAB.
license: CC0-1.0
metadata:
  package: pypi:timesat
  version: "4.4.1"
  checked: "2026-12-23"
  example: ran
---

`timesat` is a thin binding to the Fortran core with long positional calls. Drive it with the authors' companion `timesat-cli`, which reads a JSON file and writes GeoTIFFs. The core is free for non-commercial research, teaching and personal use; commercial use needs a written agreement. Wheels cover Python 3.10 to 3.12 on Windows, Linux x86-64 and Apple silicon, with no Linux arm64 build.

List files hold one path per line. `tv_list` holds one date per line, such as `2021001` (year and day of year). Supply a quality list and map its values to weights in `p_a`: when both are left empty, every weight becomes 0 and all outputs are -9999 with no error. Dates (`SOSD`, `EOSD`, `MAXD`) come back as days counted from the start of the layer's year, so a season that runs into the next year ends above 365 and one that began in the year before starts at or below 0.

```bash
pip install timesat timesat-cli
cat > settings.json <<'EOF'
{"input": {"tv_list": "time.txt", "image_file_list": "images.txt",
           "quality_file_list": "qa.txt", "lc_file": ""},
 "output": {"outputfolder": "out/", "time_sampling": "regular", "time_step_days": 10},
 "general": {"p_ylu": [0, 1], "p_a": [[1, 1.0]],
             "classes": [{"landuse": 1, "p_fitmethod": 2, "p_smooth": 1000,
                          "p_startmethod": 1, "p_startcutoff": [0.25, 0.15]}]}}
EOF
timesat-cli settings.json   # out/ST fitted curves, out/VPP season metrics
```

Docs: https://github.com/TIMESAT/TIMESAT-CLI/blob/HEAD/docs/parameters.md
