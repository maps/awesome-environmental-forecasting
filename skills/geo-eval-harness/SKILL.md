---
name: geo-eval-harness
description: geo-eval-harness (formerly torchgeo-bench), which tests satellite-image foundation models on shared classification and segmentation datasets. Use when comparing pretrained Earth observation backbones.
license: CC0-1.0
metadata:
  package: pypi:geo-eval-harness
  version: "0.5.0"
  checked: "2026-12-23"
  example: read
---

Version 0.5.0 renamed everything: package and command are `geo-eval-harness`, and the import is `geo_eval_harness`. The `torchgeo-bench` package stops at 0.4.0. Needs Python 3.12 or newer. Commands take plain flags or a YAML file through `--config`.

Data must sit in `./data/` under the folder you run from. There is no setting to move it, so link `data/` to another disk if you need to. `eurosat-spatial` downloads about 2 GB, and some datasets are far larger. List names with `geo-eval-harness datasets` and `geo-eval-harness models`, and check a run with `--dry-run`.

Classification scores a nearest-neighbour and a linear probe on frozen features. Results append to a CSV, so give each study its own `--output-dir`, and add `--resume` to skip finished rows. TerraTorch models (Prithvi, TerraMind, Clay) need the separate source install in the docs.

```sh
pip install geo-eval-harness
geo-eval-harness download eurosat-spatial
geo-eval-harness run --model rcf --dataset eurosat-spatial \
  --batch-size 8 --device cpu --dry-run          # check first
geo-eval-harness run --model timm/resnet50 --dataset eurosat-spatial \
  --output-dir outputs/quickstart                # writes a CSV under outputs/quickstart/models/
```

Docs: https://torchgeo.org/geo-eval-harness/
