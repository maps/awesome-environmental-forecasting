---
name: rustgis
description: RustGIS, a desktop GIS written in Rust with Python and MCP access. Use when running GIS tools and rendering maps from a script or agent without QGIS or ArcGIS.
license: CC0-1.0
metadata:
  package: pypi:rustgis
  version: "0.12.0"
  checked: "2026-12-23"
  example: ran
---

```python
import rustgis

s = rustgis.Session(sample=True)
s.run("gp.run", tool="buffer", params={"input": "Cities", "distance": 100})
print(s.layer("Cities_Buffer"))
s.to_png("map.png")
```

`sample=True` loads a small world atlas. The buffer distance is in kilometres unless you pass `units`. Add your own files with `s.add_data()`, and list what can run with `s.tools()` and `s.commands()`.

For an agent, `claude mcp add rustgis -- uvx rustgis-mcp --sample` starts the MCP server. It needs no key. Replace `--sample` with `--data FILE`. The server starts at access level `ask`, which blocks file and network commands; pass `--folder DIR` to let it read and add files in one folder, or `--access full` for other files and the network. `rustgis-cli mcp --attach` controls the open desktop app once you tick "Let your Agents Control RustGIS" in its AI Assistant pane. Tools include `list_layers`, `search_tools`, `run_tool`, `read_features` and `view_map`.

The first release was in October 2026 and the README says it is mainly built by an AI model under human review, so check important results against GDAL or QGIS.

The project ships a fuller skill: https://github.com/opengeos/RustGIS/blob/main/skills/rustgis/SKILL.md

Docs: https://rustgis.app/mcp/
