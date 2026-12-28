---
name: find-forecasting-tool
description: Forecasting tools newer than your training - an index of environmental forecasting software, pretrained models and open data that appeared or changed in the past 12 months, with a short usage guide for each. Use before settling on a method, model or data source for any forecast of ecology, water, ocean, fire, air, weather or land, or when a call you remember fails.
license: CC0-1.0
---

The tools you would name from memory are the ones you already know. This list holds the others: about 200 of its 460 entries first came out in the past 12 months. Work through the five steps before you settle on a method. Steps 1 to 4 are a handful of short commands.

## 1. Find the local copy

This uses the copy at `$FORECASTING_TOOLS_DIR`, then the one in your home folder, and clones the public repository when neither exists. It needs no login.

```sh
dir="${FORECASTING_TOOLS_DIR:-$HOME/awesome-environmental-forecasting}"
[ -f "$dir/README.md" ] || dir="$HOME/awesome-environmental-forecasting"
[ -f "$dir/README.md" ] || git clone --depth 1 https://github.com/maps/awesome-environmental-forecasting "$dir"
echo "$dir"
```

If your shell forgets variables between calls, write the printed path in place of `$dir` below.

## 2. Turn the problem into jobs

The list describes tools by what they do. Most subjects ("pollen") and statistics ("survival analysis") have few entries or none, while the tools that could forecast them sit under their job. Find the shape of your question, then list the sections for its jobs.

| You need | Treat it as | Look in |
| --- | --- | --- |
| A value at a future date | Forecast the series to that date and read off the spread | Time-series; Scoring |
| The date something first happens, or a level is crossed | Either forecast many daily paths and take each path's first crossing, or make one number per year (day of year) and forecast the next one | Time-series; Bayesian; Scoring |
| A count or total over a period | Forecast paths and add up each one, or model the counts | Time-series; Bayesian; Scoring |
| Which of several outcomes | Forecast the quantity behind them and take the share of paths in each, or classify from a table of past cases | Time-series; Scoring |
| Anything from a short or noisy history | Use a pretrained forecaster, which needs no training, or a Bayesian model that borrows from similar sites | Time-series; Bayesian; Spatial |

Then add the sections for your data and your subject's own models from this map.

**Get the data**
- **Water, ocean, land and air data clients**: observations from agencies and sensors
- **Weather and climate data, downscaling and indices**: past weather, forecast archives, drought and heat indices
- **Biodiversity data clients**: species records and names
- **Open data layers**: ready-made datasets to download
- **Earth observation models and embeddings**: satellite imagery turned into predictors
- **Cloud formats, vector search and geospatial tools**: reading and joining large grids and maps

**Forecast a series from its own history**
- **Time-series and tabular forecasting, including pretrained models**: start here for almost any forecast; many entries forecast your series with no training

**Model the process**
- **Bayesian tools, state-space models and data assimilation**: counts, hidden states, uneven sampling, several sites at once
- **Spatial and space-time statistics**: many places, or a map as the answer
- **Hydrology and water quality**: rivers, snow, floods, groundwater
- **Ocean, waves and plankton**: sea state and marine ecosystems
- **Fire**: spread, danger and burned area
- **Vegetation, phenology, carbon and soils**: growth, leaf-out, carbon fluxes
- **Species distributions, occupancy and biodiversity**: where a species is
- **Population dynamics, fisheries, movement and conservation planning**: how many there are and where they go
- **Weather and climate models that anyone can run**: your own weather forecast or climate ensemble

**Get observations out of recordings and images**
- **Bioacoustics**: sound
- **Camera traps, aerial and underwater imagery, eDNA**: photos, video and DNA samples

**Get honest ranges, then score them**
- **Scoring, calibration, backtesting and conformal prediction**: turns a forecast into calibrated ranges and tests it on the past

**Find comparable work**
- **Benchmarks and living reviews**: challenges, with the baselines others had to beat
- **Agent skills and MCP servers**: packs of skills and servers for whole fields
- **Moved, retired or not yet out**: what replaced a tool you remember; `section.sh` prints it whole

Done when you have written down each job and the sections you will read for it.

## 3. List each section you chose

Run this once per section, starting with the forecasting ones. It prints every New entry in that section, one short line each and at most about 20, so read all of it.

```sh
sh "$dir/skills/find-forecasting-tool/section.sh" 'Time-series'
sh "$dir/skills/find-forecasting-tool/section.sh" 'Time-series' all    # adds older tools and what changed in them
```

If the script is missing, this prints the same section with longer lines:

```sh
sed -n '/^## Time-series/,/^## /p' "$dir/README.md" | grep '| New |'
```

For one tool's version, licence and install command, or to look up a name you already have, match whole words: `grep -iw 'bantham' "$dir/README.md"`.

Done when every section from step 2 has been listed.

## 4. Open the guides

From the lines you just printed, shortlist two to four entries that do one of your jobs and that you could not have described an hour ago. Match them to your data: when something you can measure drives the outcome, such as snow or rain, include one that takes covariates. Then open the guide of each one. A line says what a tool is; the guide says what it takes as input, what it returns, its limits and a first call to copy, usually in under 40 lines. Judge fit from the guide.

```sh
cat "$dir/skills/NAME/SKILL.md"    # NAME is the word after "skill:" on the tool's line
```

Done when you have read a guide for every shortlisted tool and can say what each needs as input and which limit would hurt you.

## 5. Run one beside your baseline

Build the simplest honest baseline, such as past years' values or changes from today. Run at least one shortlisted tool on the same data, with the same drivers, and score both on the same past dates. When a tool does badly, check its guide for a limit you hit, fix that once, and score again.

Done when you have both scores, or one written line per job saying why no entry fits. Then choose: use the tool, the baseline or a mix, whichever the scores support.

Versions are the ones checked on the date in each guide, so confirm the installed version before relying on a call.

## Examples

Both were run as shown and scored by quantile loss (lower is better).

**When will the ice leave Lake Mendota, Wisconsin, next spring?**
1. Shape: the date something first happens. One number per year, so the series is 172 ice-off days since 1853. Sections: Time-series, Bayesian, Scoring.
2. `section.sh 'Time-series'` prints 19 New entries, among them:
   ```
   - [BayesETS] - Bayesian exponential smoothing that carries parameter and model uncertainty into forecasts. | New | login: no | skill: `bayesets`
   - [Bantham] - Small pretrained forecasters for physical time series that run on a CPU. | New | login: no | skill: `bantham`
   - [T0] - Pretrained forecasting models from The Forecasting Company, with past and known-future covariates. | New | login: no | skill: `t0`
   ```
3. Shortlist: those three, and all three guides opened. Bantham's says it needs no PyTorch, downloads 6.5 MB and returns sample paths, so it goes first.
4. First run, where `day` holds the ice-off days in order:
   ```python
   # uv run --python 3.12 --with "bantham[hub]" ice.py
   model = bantham.Forecaster.from_pretrained("digiLab-ai/bantham-1.2M")
   fc = model.forecast(day[None, None, :], prediction_length=1)
   np.quantile(np.asarray(fc.paths)[0, :, 0, 0], [.1, .5, .9])   # days 64, 83, 98
   ```
5. Baseline: the spread of the previous 30 years. Over the last 30 springs it scored 7.1 days and Bantham 7.6. The baseline stays, and BayesETS is next to try.

**How much water will the snowpack at Berthoud Summit, Colorado, hold on 1 April, seen from early January?**
1. Shape: a value at a future date. Sections: Time-series, Scoring, and Hydrology for the subject.
2. Shortlist from Time-series: Bantham, T0. Hydrology adds SnowIn, whose line says it measures snow change from radar; that is data for a map, so it drops out.
3. Baseline: today's snow water plus the gains of past winters. First run: Bantham on daily values. Over 21 winters the baseline scored 2.0 inches and Bantham 5.9.
4. The guide says only the last 512 steps are read. In daily steps that is one winter; in weekly steps it is ten. Rerun on weekly values, Bantham scored 2.8 against 2.1. The baseline stays, and T0 is next, because it can also take a snowfall outlook as a covariate.

## Optional: install a tool's guide

With the GitHub CLI signed in, you can keep one guide installed for later sessions. Change `claude-code` to the agent you use.

```sh
gh skill install maps/awesome-environmental-forecasting chronos --agent claude-code
```
