---
name: deepforest
description: DeepForest, tree crown, bird and livestock detection in aerial images. Use when finding or counting objects in drone or aircraft imagery, or porting DeepForest 1.x code.
license: CC0-1.0
metadata:
  package: pypi:deepforest
  version: "2.1.0"
  checked: "2026-12-23"
  example: ran
---

Load a pretrained model by its Hugging Face name, then predict on the whole image in overlapping tiles.

```python
from deepforest import main, get_data

m = main.deepforest()
m.load_model("weecology/deepforest-tree")
boxes = m.predict_tile(path=get_data("OSBS_029.png"), patch_size=400, patch_overlap=0.05)
print(len(boxes))     # columns xmin, ymin, xmax, ymax, label, score, geometry
```

`predict_tile()` returns `None` when it finds nothing, so test for that before `len()` when you loop over images. It keeps every box scoring above 0.1 (`score_thresh` in the config), which is low for counting.

Version 2 removed many 1.x names. `load_model()` replaces `use_release()` and `use_bird_release()`, `path` replaces `raster_path`, `plot_results` replaces `plot_predictions`, and `image_to_geo_coordinates()` replaces `boxes_to_shapefile`. Set class counts and labels in the config. Training transforms go in `augmentations`, and since 2.1.0 they are Kornia transforms, so convert any Albumentations pipeline.

The project calls its models a starting point for further training. Its bird model reached about 65% recall and 50% precision on new sites, so compare counts with hand labels from your own images and try several `patch_size` values. Read a training config before you run it, because `train.scheduler.params.lr_lambda` is passed to `eval()`.

Docs: https://deepforest.readthedocs.io/en/latest/
