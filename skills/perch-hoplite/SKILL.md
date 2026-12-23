---
name: perch-hoplite
description: perch-hoplite, a database of sound embeddings with vector search and active learning. Use when searching recordings for similar sounds, training a classifier from few examples, or opening a pre-1.0 database.
license: CC0-1.0
metadata:
  package: pypi:perch-hoplite
  version: "1.0.2"
  checked: "2026-12-23"
  example: ran
---

1.0.0 changed the schema and the interface. A database now holds deployments, recordings, windows (with embeddings) and annotations, and you filter by their metadata. Convert an older database with the notebook `perch_hoplite/agile/99_migrate_db.ipynb` before opening it.

Start with the notebooks in `perch_hoplite/agile` to embed audio and review results. TensorFlow is optional since 1.0. Install `perch-hoplite[tf]` to train classifiers, to convert an old database, or to embed with Perch or BirdNET; storing and searching work without it.

```python
# pip install perch-hoplite
import os, numpy as np
from ml_collections import config_dict
from perch_hoplite.db import brutalism, datatypes, sqlite_usearch_impl as su

os.makedirs("hoplite_db", exist_ok=True)
db = su.SQLiteUSearchDB.create("hoplite_db", usearch_cfg=su.get_default_usearch_config(embedding_dim=16))
dep = db.insert_deployment(name="site1", project="demo", latitude=51.0, longitude=-4.0)
rec = db.insert_recording(filename="a.wav", deployment_id=dep)
ids = [db.insert_window(rec, [5.0 * i, 5.0 * i + 5], np.random.randn(16).astype("float32")) for i in range(20)]
db.insert_annotation(rec, [0.0, 5.0], "wren", datatypes.LabelType.POSITIVE, "me")
db.commit()
hits = brutalism.brute_search(db, db.get_embedding(ids[0]), 5, np.dot)
print([(h.window_id, h.sort_score) for h in hits])
db.match_window_ids(deployments_filter=config_dict.create(eq=dict(name="site1")))
```

Search returns one `TopKSearchResults` object in 1.0.2; the docs still unpack two values. Nothing is saved until `commit()`. Set `embedding_dim` to the model's size, 1536 for Perch v2.

Docs: https://github.com/google-research/perch-hoplite/blob/main/perch_hoplite/db/README.md
