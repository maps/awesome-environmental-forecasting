---
name: birdnet-analyzer
description: BirdNET-Analyzer, desktop app and command line for finding birds and other animals in recordings. Use when batch-analysing folders, training or evaluating a custom classifier, or upgrading a BirdNET 2.4 project.
license: CC0-1.0
metadata:
  package: pypi:birdnet-analyzer
  version: "3.0.0"
  checked: "2026-12-23"
  example: ran
---

Version 3.0.0 analyses with BirdNET 3.0 by default, and its scores, species names and classes differ from 2.4. To continue a project started with 2.4, pass `birdnet="2.4"` (`--birdnet 2.4`). A classifier runs only with the version it was trained on.

Other changes that break scripts: one combined table for all recordings instead of one per file (`split_tables=True` restores it), the parameters file is `birdnet.analyze-params.csv` and Python writes it only with `save_params=True`, a species list together with a location is an error, and m4a and wma are no longer read.

```python
# pip install birdnet-analyzer     CLI: birdnet-analyze recordings -o results --min_conf 0.5
from birdnet_analyzer import analyze

if __name__ == "__main__":
    analyze("recordings", "results", birdnet="2.4",   # leave out for BirdNET 3.0
            min_conf=0.5, rtype="csv")
```

Weeks run from 1 to 48, four per month. The first 3.0 run downloads about 350 MB. The base install gives `birdnet-analyze`, `birdnet-segments`, `birdnet-species`, `birdnet-train` and `birdnet-evaluate`; install `birdnet_analyzer[embeddings]` for similarity search and `[gui]` for the app. Python 3.11 to 3.13; it cannot be installed on an Intel Mac, where the Docker image is the way in.

Docs: https://birdnet-team.github.io/BirdNET-Analyzer/v3.0.0/breaking-changes.html
