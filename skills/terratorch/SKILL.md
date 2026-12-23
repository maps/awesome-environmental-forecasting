---
name: terratorch
description: TerraTorch, a toolkit for fine-tuning geospatial foundation models such as Prithvi, TerraMind and OlmoEarth. Use when attaching a segmentation, regression or classification head to a pretrained backbone.
license: CC0-1.0
metadata:
  package: pypi:terratorch
  version: "1.2.17"
  checked: "2026-12-23"
  example: ran
---

A model here is a backbone, some necks and a decoder, named in Python or YAML. The result is a Lightning module, so train it with `lightning.Trainer` or `terratorch fit -c config.yaml`.

```python
# pip install terratorch
from terratorch.tasks import SemanticSegmentationTask
task = SemanticSegmentationTask(
    model_factory="EncoderDecoderFactory",
    model_args={
        "backbone": "prithvi_eo_v2_tiny_tl", "backbone_pretrained": True,
        "backbone_bands": ["BLUE", "GREEN", "RED", "NIR_NARROW", "SWIR_1", "SWIR_2"],
        "necks": [{"name": "SelectIndices", "indices": [2, 5, 8, 11]}, {"name": "ReshapeTokensToImage"}],
        "decoder": "FCNDecoder", "num_classes": 2,
    },
    loss="ce", lr=1e-4, freeze_backbone=True)
```

Iterate over `terratorch.BACKBONE_REGISTRY` for backbone names. The four indices choose transformer layers, so change them with the backbone's depth. Class names here keep the `Task` suffix that TorchGeo 0.10 dropped.

The project moved from IBM to https://github.com/torchgeo/terratorch and works with TorchGeo 0.10 from 1.2.14. When serving through vLLM, use 1.2.17 or later: earlier plugins import any class a model's config names.

Docs: https://torchgeo.github.io/terratorch/stable/guide/quick_start/
