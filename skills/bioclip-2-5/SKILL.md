---
name: bioclip-2-5
description: BioCLIP 2.5 Huge, vision-language model for identifying plants, animals and fungi in images. Use when classifying organisms against your own species list, or embedding biological images.
license: CC0-1.0
metadata:
  package: hf:imageomics/bioclip-2.5-vith14
  version: "2.5"
  checked: "2026-12-23"
  example: read
---

BioCLIP 2.5 Huge (February 2026) is newer than BioCLIP 2, with a larger ViT-H/14 backbone that needs more memory. Install `pip install pybioclip` and name the model yourself: in pybioclip 2.1.6 the default is still BioCLIP 2.

```python
from bioclip import CustomLabelsClassifier

clf = CustomLabelsClassifier(
    ["Danaus plexippus", "Danaus gilippus", "Limenitis archippus"],
    model_str="hf-hub:imageomics/bioclip-2.5-vith14",
    device="cuda",
)
for row in clf.predict("butterfly.jpg", k=3):
    print(row["classification"], row["score"])
```

`TreeOfLifeClassifier`, which names a species with no list from you, supports only BioCLIP and BioCLIP 2. Asked for 2.5 it raises a `ValueError`, so either give 2.5 candidate names as above or use BioCLIP 2 for open-ended identification. Scores are relative to the names you supply, so include every plausible species.

For raw embeddings, load the same `hf-hub:` name with `open_clip.create_model_and_transforms()`. The vectors have 1024 values, against 768 for BioCLIP 2, so the two cannot share an index. Ready-made 2.5 vectors for 233 million images are in `imageomics/TreeOfLife-200M-Embeddings`.

Docs: https://huggingface.co/imageomics/bioclip-2.5-vith14
