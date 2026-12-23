---
name: torchgeo
description: TorchGeo, PyTorch datasets, samplers, models and training tasks for geospatial data. Use when training on rasters and labels with different grids, sampling image time series, or updating pre-0.10 code.
license: CC0-1.0
metadata:
  package: pypi:torchgeo
  version: "0.10.1"
  checked: "2026-12-23"
  example: ran
---

Combine datasets with `&` (overlap) and `|` (union); TorchGeo reprojects them to a shared grid. Release 0.10 redesigned sampling and renamed the training classes.

```python
# pip install torchgeo
from torch.utils.data import DataLoader
from torchgeo.datasets import RasterDataset, stack_samples
from torchgeo.samplers import GriddedPatchSampler, SequentialPeriodSampler
from torchgeo.tasks import SemanticSegmentation
class Scenes(RasterDataset):
    filename_glob = "scene_*.tif"
    filename_regex = r"scene_(?P<date>\d{4})"
    date_format = "%Y"
ds = Scenes("data", time_series=True)                       # samples are (time, band, y, x)
sampler = GriddedPatchSampler(ds, size=64, stride=64) @ SequentialPeriodSampler(ds, freq="Y")
loader = DataLoader(ds, sampler=sampler, batch_size=2, collate_fn=stack_samples)
task = SemanticSegmentation(model="unet", backbone="resnet18", in_channels=3, task="multiclass", num_classes=5)
```

`@` crosses a spatial sampler with a temporal one. In older code, change `torchgeo.trainers.SemanticSegmentationTask` to `torchgeo.tasks.SemanticSegmentation`, `RandomGeoSampler` to `RandomPatchSampler` and `GridGeoSampler` to `GriddedPatchSampler`. The old names still work with a deprecation warning.

Docs: https://docs.torchgeo.org/en/latest/
