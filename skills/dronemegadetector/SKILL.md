---
name: dronemegadetector
description: DroneMegaDetector, RF-DETR detector for mammals, people and vehicles in drone imagery. Use when finding or counting animals in aerial survey photos or video.
license: CC0-1.0
metadata:
  package: github:ConservationDronesAI/DroneMegaDetector
  version: "1.1"
  checked: "2026-12-23"
  example: ran
---

The project is a set of scripts plus one 142 MB weights file, trained mostly on drone flights 50 to 120 m above ground. "Animal" means mammal; the authors leave behaviour on birds and other animals undefined.

```bash
git clone https://github.com/ConservationDronesAI/DroneMegaDetector
cd DroneMegaDetector && pip install -r requirements.txt
curl -LO https://github.com/ConservationDronesAI/DroneMegaDetector/releases/download/v1.1/DroneMegaDetector_RFDETRMedium_2026.10.04.pth
python src/inference-batch.py DroneMegaDetector_RFDETRMedium_2026.10.04.pth \
    path/to/folder results.json --threshold 0.3
```

The scripts are under `src/`, although some README commands omit that. `inference-batch.py` takes images and videos, searches folders recursively and writes MegaDetector-format JSON. Its default threshold is 0.005, so filter on `conf` or set `--threshold`. Add `--tiled` when photos are much larger than 1280 pixels; it cuts them into 1280-pixel tiles with 100 pixels of overlap and merges duplicates.

Category IDs are 0 person, 1 animal and 2 vehicle. MegaDetector itself uses 1 animal, 2 person and 3 vehicle, so read `detection_categories` from the file. Videos are sampled at one frame per second unless you pass `--time_sample` or `--frame_sample`.

Docs: https://github.com/ConservationDronesAI/DroneMegaDetector
