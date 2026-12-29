---
name: find-forecasting-tool
description: Find software or data by the environmental forecast question, even without a package name. Covers water, oceans, ecology, weather, land, air and fire. Useful when weighing options, looking for observations, checking whether a model returns the quantity of interest or tracking a changed API.
license: CC0-1.0
---

# Find a forecasting tool

The catalogue includes recent releases and changed interfaces. You can look up a measurement or an output in ordinary words. For example, the two entries for river water temperature distinguish daily records in R from a Python client that needs Python 3.13.

Lookup runs offline with Python 3.10 or later and SQLite FTS5. Paths below start beside this file. From another directory, the absolute path to [scripts/find.py](scripts/find.py) works too.

```sh
python3 -I scripts/find.py river gauge water temperature
python3 -I scripts/find.py threshold crossing consecutive steps
```

Each match gives a short description and any login requirement. A guide opens by its ID. For example, Bantham's guide shows the call for a threshold event and explains why only the last 512 steps of history count.

```sh
python3 -I scripts/find.py --show bantham
```

The guide includes the version and an example. A maintainer either ran the example or checked it by reading the source and documentation. Neither check measures forecast accuracy. The helper only reads the local catalogue.

For a service that changed address, the notices include replacements and sources.

```sh
python3 -I scripts/find.py --moved waterservices.usgs.gov
```
