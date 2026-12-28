---
name: find-forecasting-tool
description: Index of environmental forecasting software, pretrained models and open data that appeared or changed in the past 12 months, with a short usage guide for each tool. Use when choosing a method, model or data source for ecology, water, ocean, fire, air, weather or land work, or when a call you remember fails.
license: CC0-1.0
---

Your training may predate these tools, so search the index before you name a package or write a call from memory.

## Where the list is

This uses the copy at `$FORECASTING_TOOLS_DIR`, then the one in your home folder, and clones the public repository when neither exists. It needs no login.

```sh
dir="${FORECASTING_TOOLS_DIR:-$HOME/awesome-environmental-forecasting}"
[ -f "$dir/README.md" ] || dir="$HOME/awesome-environmental-forecasting"
[ -f "$dir/README.md" ] || git clone --depth 1 https://github.com/maps/awesome-environmental-forecasting "$dir"
echo "$dir"
```

If your shell forgets variables between calls, write the printed path in place of `$dir` below.

## How it is laid out

`README.md` is the index, about 460 tools in the sections below. Each tool is one line:

```
- [name](link) - what it does | New, or Changed: what changed | version, date | licence | install | login | skill: guide-name
```

`New` means the tool was first released in the past 12 months. `Changed` means an older tool, followed by what changed in it. Each tool also has a short guide at `skills/guide-name/SKILL.md`.

The sections:

- **Spatial and space-time statistics**: models for data on maps and through time
- **Bayesian tools, state-space models and data assimilation**: samplers, hidden-state models, combining models with observations
- **Time-series and tabular forecasting, including pretrained models**: statistical and machine-learning forecasters, and models that forecast without training
- **Scoring, calibration, backtesting and conformal prediction**: scoring rules, calibrated ranges, tests on past data
- **Species distributions, occupancy and biodiversity**: where species are
- **Population dynamics, fisheries, movement and conservation planning**: numbers, harvest, animal movement, reserve design
- **Vegetation, phenology, carbon and soils**: growth, seasonal timing, carbon fluxes
- **Bioacoustics**: detecting and classifying sound
- **Camera traps, aerial and underwater imagery, eDNA**: detecting species in photos, video and DNA samples
- **Hydrology and water quality**: rivers, snow, floods, groundwater
- **Ocean, waves and plankton**: sea state and marine ecosystems
- **Fire**: spread, danger and burned area
- **Weather and climate models that anyone can run**: forecast and climate models with open weights or code
- **Weather and climate data, downscaling and indices**: past weather, forecast archives, drought and heat indices
- **Earth observation models and embeddings**: models and features built from satellite imagery
- **Open data layers**: datasets ready to download
- **Cloud formats, vector search and geospatial tools**: reading and joining large grids and maps
- **Biodiversity data clients**: species records and names
- **Water, ocean, land and air data clients**: observations from agencies and sensors
- **Agent skills and MCP servers**: skill packs and servers for whole fields
- **Benchmarks and living reviews**: open challenges and maintained reviews
- **Moved, retired or not yet out**: old names and services, and what replaced them

## List a section

`section.sh` prints one section, one short line per tool. Give it the start of the section's name, in any case.

```sh
sh "$dir/skills/find-forecasting-tool/section.sh"              # the section names
sh "$dir/skills/find-forecasting-tool/section.sh" 'Fire'       # every tool in the section
sh "$dir/skills/find-forecasting-tool/section.sh" 'Fire' new   # only the tools marked New
```

```
## Fire
- [Cell2FireR] - R bindings and an app for the Cell2Fire spread simulator. | New | login: no | skill: `cell2firer`
- [WildlandFire.jl] - Fire spread, fire danger and burn probability equations (Rothermel, NFDRS, FSim, level-set) as ModelingToolkit systems in Julia. | New | login: no | skill: `wildlandfire-jl`
...
```

Without the script, `awk '/^## /{on=/^## Fire/} on' "$dir/README.md"` prints the same section with full lines.

## Search by word

A word search finds the tools whose line uses that word. Lines describe what a tool does, so try the method or the kind of data as well as the subject. `-w` matches whole words, which keeps `fire` from matching `firewall`.

```sh
grep -iw 'wildfire' "$dir/README.md" | cut -c1-300
```

For one tool's full line, with its version, licence and install command, search for its name: `grep -i '\[cell2firer\]' "$dir/README.md"`.

## Read a tool's guide

The guide's name is the word after `skill:` on the tool's line.

```sh
cat "$dir/skills/cell2firer/SKILL.md"
```

A guide says what the tool takes and returns, its limits, and a first call, usually in under 40 lines. Its header gives the version that was checked and the date. `example: ran` means the calls worked on a fresh install; `example: read` means they were only compared with the project's documentation, so test them first. Confirm the installed version before relying on a call.

## Old names

When a tool or service you remember fails or has gone, list the last section. It says what was renamed, retired or announced but not yet released, and what to use now.

```sh
sh "$dir/skills/find-forecasting-tool/section.sh" 'Moved'
```

## Optional: install a tool's guide

With the GitHub CLI signed in, you can keep one guide installed for later sessions. Change `claude-code` to the agent you use.

```sh
gh skill install maps/awesome-environmental-forecasting cell2firer --agent claude-code
```
