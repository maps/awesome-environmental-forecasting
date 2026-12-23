---
name: treeoflife-200m-embeddings
description: TreeOfLife-200M Embeddings, BioCLIP vectors for 233 million organism images. Use when training a species classifier, building a similarity index or pulling reference vectors for a taxon without embedding images.
license: CC0-1.0
metadata:
  package: hf-dataset:imageomics/TreeOfLife-200M-Embeddings
  version: "none"
  checked: "2026-12-23"
  example: ran
---

Pick a config by name. `bioclip-2_float16` holds 768-value vectors (346 GB) and `bioclip-2.5-vith14_float16` holds 1024-value vectors (457 GB). The `wolf_sample` and `darwins_finches` configs are about 1 MB each, for trying code out. The project recommends DuckDB, which reads only the parts it needs.

```python
import duckdb

repo = "hf://datasets/imageomics/TreeOfLife-200M-Embeddings"
glob = f"{repo}/demo_subset/wolf_sample/bioclip-2_float16/*.parquet"
print(duckdb.sql(f"""
    SELECT scientific_name, count(*) AS n, any_value(len(emb)) AS dims
    FROM read_parquet('{glob}') GROUP BY 1
"""))
```

For the full set, use `{repo}/bioclip-2_float16/*.parquet`. Single-species queries work remotely. For slices above about 20 MB the card advises downloading the config first with `hf download ... --repo-type dataset --include "bioclip-2_float16/*"`.

The BioCLIP 2.5 vectors are L2-normalised and the BioCLIP 2 vectors are not, so normalise those before cosine similarity. Embed your query image with the same model as the config. Filter on `scientific_name`, because `species` holds only the epithet, and quote `"order"` and `"class"` in SQL. Rows carry an image `uuid` and source URL, with no images. The vectors are CC0; metadata keeps its source licence.

Docs: https://huggingface.co/datasets/imageomics/TreeOfLife-200M-Embeddings
