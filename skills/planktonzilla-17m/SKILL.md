---
name: planktonzilla-17m
description: Planktonzilla-17M, 17.4 million labelled plankton images from 15 datasets with harmonised WoRMS taxonomy. Use when training or testing plankton classifiers across instruments, or looking for labelled plankton images.
license: CC0-1.0
metadata:
  package: hf-dataset:project-oceania/planktonzilla-17M
  version: "none"
  checked: "2026-12-23"
  example: ran
---

The dataset is 94 GB of images in 189 Parquet files, with one `train` split. Query the labels first with DuckDB, which skips the image column, or pass `streaming=True` to `datasets.load_dataset("project-oceania/planktonzilla-17M")`.

```python
import duckdb

shard = "hf://datasets/project-oceania/planktonzilla-17M/data/train-00000-of-*.parquet"
print(duckdb.sql(f"""
    SELECT dataset, count(*) AS n, count(DISTINCT proposed_label) AS labels
    FROM read_parquet('{shard}') GROUP BY dataset
"""))
```

The first file holds only `global_uvp5` images, so the first rows of a stream do not represent the whole set. Filter on `dataset`, or sample across files. You have to make your own test split, and splitting by source dataset tests transfer between instruments.

Use `proposed_label` for the harmonised class, `original_label` for the source's own, and `aphia_ID` for the WoRMS identifier. `plankton` and `root_class` separate organisms from detritus and artefacts. Coordinates are filled only where the source gave them.

Each image keeps its source licence, and most sources are CC-BY-NC-4.0, so check the card's table before commercial use. The matching CLIP models under `project-oceania` need a Hugging Face login and the authors' approval.

Docs: https://huggingface.co/datasets/project-oceania/planktonzilla-17M
