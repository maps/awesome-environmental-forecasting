---
name: find-forecasting-tool
description: Find software or data by the environmental forecast question, even without a package name. Covers water, oceans, ecology, weather, land, air and fire. Useful when weighing options, looking for observations, checking whether a model returns the quantity of interest or tracking a changed API.
license: CC0-1.0
---

# Find a forecasting tool

The catalogue includes recent releases and changed interfaces. You can look up a measurement or an output in ordinary words. For example, a search for fire spread returns WildlandFire.jl, which computes spread from fuel and wind in Julia, and Cell2FireR, which runs the Cell2Fire simulator from R.

Lookup runs offline with Python 3.10 or later and SQLite FTS5. Paths below start beside this file. From another directory, the absolute path to [scripts/find.py](scripts/find.py) works too.

```sh
python3 -I scripts/find.py fire spread
python3 -I scripts/find.py budbreak bloom date
```

Each match gives a short description and any login requirement. A guide opens by its ID. For example, the guide for Phenology.jl shows how to fit bloom dates to a temperature record and explains why to check the `reached` column before using a date.

```sh
python3 -I scripts/find.py --show phenology-jl
```

The guide includes the version and an example. A maintainer either ran the example or checked it by reading the source and documentation. Neither check measures forecast accuracy. The helper only reads the local catalogue.

For a package or service that was renamed or retired, the notices include replacements and sources.

```sh
python3 -I scripts/find.py --moved PytorchWildlife
```
