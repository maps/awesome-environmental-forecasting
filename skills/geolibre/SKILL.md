---
name: geolibre
description: GeoLibre, a GIS application for browser, desktop and Jupyter. Use when building an interactive map from Python or letting an agent edit a map project through MCP.
license: CC0-1.0
metadata:
  package: pypi:geolibre
  version: "3.15.0"
  checked: "2026-12-23"
  example: ran
---

```python
import geolibre

m = geolibre.Map(center=[-4.1, 51.1], zoom=9)
m.add_geojson("places.geojson", name="Places")
m.save_project("a.geolibre.json")
m.to_html("a.html")
```

`center` is longitude then latitude. The project file opens in the web app at https://web.geolibre.app and in the desktop app.

The page from `to_html()` is a frame around the hosted viewer, and it passes your project to that site. Keep sensitive data in the project file and open it in the desktop app.

For an agent, install `"geolibre[mcp]"` and run `claude mcp add geolibre -- geolibre-mcp --root ~/maps`. No key is needed and file access stays inside `--root`. Tools include `create_project`, `set_view`, `style_layer`, `classify_layer`, `describe_project` and `export_html`. `classify_layer` works only on GeoJSON stored in the project, up to 50 MB.

The project ships a fuller skill: https://github.com/opengeos/GeoLibre/tree/main/skills/geolibre

Docs: https://geolibre.app/python/
