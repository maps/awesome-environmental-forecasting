---
name: birdnet-3-0-model
description: BirdNET 3.0 weights for sound recordings, 11,709 animal species and 16 other sounds. Use when choosing or upgrading a bird sound model, setting BirdNET thresholds, or checking whether BirdNET may be used commercially.
license: CC0-1.0
metadata:
  package: zenodo:24362980
  version: "3.0.1"
  checked: "2026-12-23"
  example: ran
---

What you may remember is BirdNET 2.4: 6,522 classes, 48 kHz, non-commercial. BirdNET 3.0 (November 2026) has 11,725 classes, including insects, amphibians and mammals, takes 32 kHz audio of variable length, and its weights are Apache-2.0 with an acceptable use policy. On the WABAD benchmark its average precision is 0.552 against 0.272 for 2.4.

Scores, labels and embeddings (1280 values) do not carry over from 2.4 or from the 3.0 previews. Set thresholds again and analyse a whole project with one version. Match species by scientific name, since names changed and some species were split.

```python
# pip install birdnet
import birdnet

if __name__ == "__main__":            # worker processes import the script again
    model = birdnet.load("acoustic", "3.0", "onnx", precision="fp16")   # 174 MB; fp32 is 345 MB
    result = model.predict("soundscape.wav", default_confidence_threshold=0.5)
    print(result.to_dataframe().head())
    print(model.encode("soundscape.wav").embeddings.shape)   # files, segments, 1280
```

Confidence is a score, so check it against listened clips. Replace model files downloaded before 19 November 2026: release 3.0.1 fixes NaN on silent audio. For Android, iOS or a plain ONNX runtime, take the files from Zenodo.

Docs: https://github.com/birdnet-team/birdnet-V3.0-dev
