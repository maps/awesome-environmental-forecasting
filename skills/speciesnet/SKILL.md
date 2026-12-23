---
name: speciesnet
description: SpeciesNet, Google's open camera-trap classifier for about 2,000 animal labels worldwide. Use when naming species in camera-trap images, or when code that reads SpeciesNet output stops working.
license: CC0-1.0
metadata:
  package: pypi:speciesnet
  version: "5.0.6"
  checked: "2026-12-23"
  example: ran
---

Version 5.0.6 changed the output file. Labels used to be one per image. They now sit on each detected box, people and vehicles included, so a photo of two species can carry two names. Read `predictions[i]["detections"][j]["processed_classification"]`, which holds `class`, `score` and `source`. The image-level `prediction` and `prediction_score` fields are gone. Boxes below 0.1 confidence are listed without a class, so an image with no box above that has no label at all: count those as empty yourself.

Always pass the location. `--country` takes a three-letter code, and US images can add `--admin1_region`. SpeciesNet rolls a species it does not expect there up to a broader group: African elephants labelled as from GBR came back as "mammal", while `raw_classifications` still said elephant at 0.99. Look at the raw field when a common local animal comes back vague. Class strings hold an ID, five taxonomic ranks and a common name, separated by semicolons.

```bash
pip install speciesnet
python -m speciesnet.scripts.run_model --folders images \
    --predictions_json out.json --country KEN
```

Docs: https://github.com/google/cameratrapai
