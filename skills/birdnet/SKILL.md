---
name: birdnet
description: birdnet, Python package that runs BirdNET 3.0, BirdNET 2.4 and Perch v2 on audio. Use when detecting species or extracting embeddings from recordings in code, or listing species expected at a place and week.
license: CC0-1.0
metadata:
  package: pypi:birdnet
  version: "1.8.0"
  checked: "2026-12-23"
  example: ran
---

Load a model by type, version and backend, then call `predict` or `encode`; the classes and functions of the 0.1 releases are gone. Use BirdNET-Analyzer instead for a desktop app or command line.

Processes start with spawn since 1.0.0, so any script that calls an acoustic model needs the main guard. The base install runs 3.0 on ONNX; TensorFlow became the extra `birdnet[tf]` in 1.1.0. Python 3.11 or newer.

```python
# pip install birdnet
import birdnet

if __name__ == "__main__":
    model = birdnet.load("acoustic", "3.0", "onnx", precision="fp16")
    result = model.predict("soundscape.wav", top_k=5, default_confidence_threshold=0.5)
    df = result.to_dataframe()      # input, start_time, end_time, species_name, confidence
    emb = model.encode("soundscape.wav").embeddings
```

Paths can be a file, a folder or a list. Limit species with `custom_species_list`, whose labels read `Scientific name_Common name`. By default `predict` keeps at most 5 species per 3-second segment and scores of 0.1 or more.

For the location filter load `geo = birdnet.load("geo", "4.0", "onnx")`, then pass `model.species_list_for(geo.predict(lat, lon, week=20, min_confidence=0.1))` as `custom_species_list`; weeks run from 1 to 48. Labels from geo 3.0 raise a `ValueError` in BirdNET 3.0, and an empty list keeps every species. The 2.4 weights are CC BY-NC-SA, the 3.0 weights Apache-2.0. Do not compare 3.0 scores made before 1.5.0, which used a preview model.

Docs: https://birdnet-team.github.io/birdnet/stable/
