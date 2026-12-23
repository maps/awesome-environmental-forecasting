---
name: planktonclass
description: planktonclass, a command-line toolkit that trains and serves phytoplankton image classifiers. Use when classifying FlowCam, FlowCyto, ZooScan or PI10 images, or training on your own labelled plankton.
license: CC0-1.0
metadata:
  package: pypi:planktonclass
  version: "0.1.5"
  checked: "2026-12-23"
  example: ran
---

Everything runs through a project folder and the `planktonclass` command. Use Python 3.10, 3.11 or 3.12. This demo trains a small model on the CPU and writes predictions under `models/<timestamp>/`.

```bash
pip install planktonclass          # "planktonclass[gpu]" for CUDA
planktonclass init plk --demo      # sample images and config
planktonclass validate-config plk
planktonclass train plk --quick
planktonclass report plk
```

For your own data, run `init` without `--demo` and put images in `data/images/<class>/`. To start from a published model, run `planktonclass pretrained my_project --model FlowCam`; the other names are FlowCyto, ZooScan and PI10. Check which checkpoint file you have before loading it: FlowCam and ZooScan ship `final_model.h5`, FlowCyto and PI10 ship `best_model.keras`, and new training saves `best_model.keras` when a validation split exists.

`planktonclass api` serves predictions at `http://127.0.0.1:5000/ui`. The 0.1.5 package on PyPI carries an Apache-2.0 licence. The GitHub repository changed to AGPL-3.0 on 7 September 2026, three days after that release, so code taken from there comes with a duty to share your source if you offer a modified version over a network.

Docs: https://planktonclass.readthedocs.io/en/latest/
