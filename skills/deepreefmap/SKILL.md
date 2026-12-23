---
name: deepreefmap
description: DeepReefMap, 3D maps and benthic cover of coral reefs from handheld video. Use when turning GoPro dive footage into a labelled point cloud, orthomosaic or cover percentages.
license: CC0-1.0
metadata:
  package: github:eceo-epfl/deepreefmap
  version: "1.2.0"
  checked: "2026-12-23"
  example: ran
---

Run it from a clone with `uv`, on Python 3.10 to 3.12. A GPU is strongly recommended. `uv sync` fails on Linux arm64, because the lock file pins `open3d` 0.19.0, which has no build for it. The command below needs no account and uses the clip in the repository.

```bash
git clone --branch v1.2.0 https://github.com/eceo-epfl/deepreefmap && cd deepreefmap
uv sync                      # NVIDIA: add --extra cu126, or cu130 for RTX 50 cards
uv run deepreefmap reconstruct \
  --videos tests/data/reef_clip.mp4 --camera-profile gopro_hero_10 \
  --mapping scsfmlearner --segmentation segformer-b2 --out out
cat out/benthic_cover.json
```

`scsfmlearner` is the quickest and roughest 3D backend. For better geometry use `loger` (manual checkpoint download), `lingbot_map` for long videos, or `vggt_omega` (research use only, gated weights). The default segmentation model `coralscapesv2-vit-b-dpt` needs a Hugging Face login and access to DINOv3; `coralscapesv2-segformer-b5` does not.

Only GoPro Hero 10 (Linear mode) and Hero 12 (4K Wide) profiles ship. For another camera run `deepreefmap calibrate clip.mp4 --name my_camera` first.

Version 1.2.0 filters point clouds harder and changes the default segmentation model, so cover fractions shift from earlier versions. Reprocess a whole time series with one version and one set of flags.

Docs: https://github.com/eceo-epfl/deepreefmap
