---
name: sparrow-engine
description: SPARROW Engine, ONNX runtime for MegaDetector, species classifiers and bioacoustic models. Use when detecting or classifying wildlife in camera-trap images, video or audio, or when porting PytorchWildlife code.
license: CC0-1.0
metadata:
  package: pypi:sparrow-engine
  version: "0.1.34"
  checked: "2026-12-23"
  example: ran
---

Use this in place of PytorchWildlife, whose 1.3.1 release says it is the last one. It runs the same models without PyTorch. Install with `pip install sparrow-engine`, or `sparrow-engine-gpu` for CUDA; keep one of the two per environment. Wheels cover Linux x86_64, macOS arm64 and Windows, on Python 3.11 or newer.

```python
import sparrow_engine as spe

for m in spe.zoo_models():                       # catalogue with licences
    print(m.id, m.task, m.license, m.downloadable)
spe.download_model("MDV6-yolov10-c")
results = spe.detect("photo.jpg", model="MDV6-yolov10-c", threshold=0.2)
for d in results[0].detections:
    print(d.label, d.confidence, d.bbox.x_min, d.bbox.y_min, d.bbox.x_max, d.bbox.y_max)
spe.export(results, "megadet", "out.json", model_id="MDV6-yolov10-c")
```

Download each model first: inference raises "Model manifest not found" when the model is missing, and the default detector is `MDV6-yolov10-e`. Models go to `~/.sparrow-engine/models` or to `SPARROW_ENGINE_MODEL_DIR`. Boxes are fractions of the image, so multiply by `results[0].image_size` (width, height) for pixels. `detect` always returns a list and accepts a path, a folder or a NumPy array, read as RGB unless you pass `channel_order="bgr"`. A folder is read at its top level only; pass `recursive=True` for subfolders. Image files that fail are skipped, so compare the number of results with the number of images.

`spe.pipeline(path, detector=..., classifier=...)` detects and then names species. Only catalogue entries with `downloadable` true can be fetched; Google's SpeciesNet and MegaDetector V5 are listed as links only. Model licences differ; `MDV6-yolov10-c` is AGPL-3.0. The `spe` command line tool comes from Homebrew or the GitHub release.

Docs: https://github.com/microsoft/SPARROW-Engine/blob/main/docs/user-manual.md
