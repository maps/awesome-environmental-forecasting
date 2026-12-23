---
name: megadetector-v6
description: MegaDetector V6, animal, person and vehicle detector for camera-trap images. Use when filtering empty camera-trap frames, choosing a V6 variant by size or licence, or replacing a V5 workflow.
license: CC0-1.0
metadata:
  package: github:microsoft/MegaDetector
  version: "6.0"
  checked: "2026-12-23"
  example: ran
---

Run V6 through SPARROW Engine: `pip install sparrow-engine`. The MegaDetector README still shows PytorchWildlife, whose final release prints a notice sending users to SPARROW Engine. V6 has its own repository, microsoft/MegaDetector, since April 2026.

```python
import sparrow_engine as spe

model = "MDV6-apa-rtdetr-c"          # Apache-2.0
spe.download_model(model)
result = spe.detect("photo.jpg", model=model, threshold=0.2)[0]
width, height = result.image_size
for d in result.detections:          # label is animal, person or vehicle
    print(d.label, round(d.confidence, 2), d.bbox.x_min * width, d.bbox.y_min * height)
```

Choose the variant by licence as well as size. `MDV6-mit-yolov9-c` and `-e` are MIT, `MDV6-apa-rtdetr-c` and `-e` are Apache-2.0, and the plain `yolov9`, `yolov10` and `rtdetr` variants are AGPL-3.0. The README reports the highest animal recall for `MDV6-apa-rtdetr-e` and recommends `MDV6-yolov10-c` (2.3M parameters) for laptops.

The repository also holds the `megadetector` command with `detect`, `train` and `validate`. A fresh install fails at import until you add `pip install soundfile librosa "setuptools<82"`. Its boxes are pixel corners, while SPARROW Engine returns fractions.

Docs: https://microsoft.github.io/MegaDetector/
