---
name: bioacoustics-model-zoo
description: bioacoustics-model-zoo, pretrained sound models with one predict and embed interface. Use when applying BirdNET, Perch, HawkEars, BirdSet or BatDetect2 through OpenSoundscape, or when scores moved after an upgrade.
license: CC0-1.0
metadata:
  package: pypi:bioacoustics-model-zoo
  version: "0.14.2"
  checked: "2026-12-23"
  example: ran
---

0.14.0 aligned each model with its authors' own code, so outputs changed: BirdNET 2.4 uses the full-precision checkpoint, Perch removes DC offset, and Perch pads short clips on both sides. Recompute embeddings and thresholds from earlier versions.

`BirdNETGeomodel` and `BirdNET_V3` call `torch.jit.load`, which PyTorch 2.16 removed, so a fresh install fails with an AttributeError until you pin `torch<2.16`.

```python
# pip install "bioacoustics-model-zoo[birdnet]" "torch<2.16"
import bioacoustics_model_zoo as bmz

model = bmz.BirdNET_V2()
scores = model.predict([bmz.birds_path])           # DataFrame of logits per 3 s clip
emb = model.embed([bmz.birds_path])                # 1024 values per clip
geo = bmz.BirdNETGeomodel()
likely = geo.get_species_list(51.2, -4.1, week=20, threshold=0.1)
```

Install the extra for each family: `[perch]`, `[hawkears]` (HawkEars 1), `[hawkears2]`, `[birdset]` or `[all]`. `bmz.list_models()` lists the classes. The geomodel is version 4.0, where week runs from 1 to 48. Model licences differ from the package's MIT; BirdNET 2.4 is non-commercial.

Docs: https://github.com/kitzeslab/bioacoustics-model-zoo
