---
name: open-meteo-mcp
description: open-meteo-mcp, MCP server for the Open-Meteo weather APIs. Use when an agent needs forecasts, ensemble members, ERA5 history, waves, air quality or river discharge for a point without a key.
license: CC0-1.0
metadata:
  package: npm:open-meteo-mcp-server
  version: "2.5.8"
  checked: "2026-12-23"
  example: ran
---

Data tools take `latitude` and `longitude`; call `geocoding` first for a place name. `weather_forecast` picks the best model for the location, and tools such as `ecmwf_forecast` or `dwd_icon_forecast` fix one. `ensemble_forecast` needs `models`, for example `["icon_seamless_eps"]`, and returns one series per member. Others are `weather_archive`, `marine_weather`, `flood_forecast`, `seasonal_forecast`, `climate_projection`, `air_quality` and `elevation`.

Times are GMT unless you set `timezone`. `null` means no value, so leave it out of sums. Replies over 25,000 characters are cut and marked `truncated: true`; ask for fewer variables or days. Needs Node 22. Since 2.0.0, `TRANSPORT=http` listens on 127.0.0.1; set `HOST` and `API_KEY` to serve other machines. Open-Meteo is free for noncommercial use.

```sh
claude mcp add open-meteo -- npx -y open-meteo-mcp-server
```

Docs: https://github.com/cmer81/open-meteo-mcp
