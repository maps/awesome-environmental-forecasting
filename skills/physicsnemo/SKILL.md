---
name: physicsnemo
description: PhysicsNeMo, NVIDIA's PyTorch framework for physics AI models. Use when training weather, downscaling or diffusion models with it, or fixing imports written for version 1 or for `modulus`.
license: CC0-1.0
metadata:
  package: pypi:nvidia-physicsnemo
  version: "2.3.0"
  checked: "2026-12-23"
  example: ran
---

Version 2.0 moved most import paths. Versions 2.0 to 2.2 could still accept the old ones if you switched on `physicsnemo.compat`; 2.3 removed it. To run pretrained weather models, use Earth2Studio; PhysicsNeMo is for training.

```python
# pip install nvidia-physicsnemo
import torch
from physicsnemo.core import Module
from physicsnemo.diffusion.preconditioners import EDMPrecondSuperResolution

net = EDMPrecondSuperResolution(img_resolution=32, img_in_channels=4, img_out_channels=2,
                                model_type="SongUNet", model_channels=32, channel_mult=[1, 2])
out = net(torch.randn(1, 2, 32, 32), torch.randn(1, 4, 32, 32), torch.tensor([1.0]))
net.save("net.mdlus")
net = Module.from_checkpoint("net.mdlus")
```

Current homes of what older code imports:

- `Module`, `ModelMetaData`: `physicsnemo.core`
- layers: `physicsnemo.nn`
- `SongUNet` and other diffusion networks: `physicsnemo.models.diffusion_unets`
- diffusion losses: `physicsnemo.diffusion.metrics`
- diffusion samplers: `physicsnemo.diffusion.samplers`
- `save_checkpoint`, `load_checkpoint`: `physicsnemo.utils.checkpoint`
- loggers: `physicsnemo.utils.logging`
- `ShardTensor`: `physicsnemo.domain_parallel`
- symbolic PDEs: `physicsnemo.sym`, with the `[sym]` extra

The migration guide lists every move. The project ships a fuller skill: https://github.com/NVIDIA/physicsnemo/tree/main/skills/physicsnemo-discover

Docs: https://github.com/NVIDIA/physicsnemo/blob/main/v2.0-MIGRATION-GUIDE.md
