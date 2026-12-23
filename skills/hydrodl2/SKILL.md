---
name: hydrodl2
description: hydrodl2, differentiable HBV models as PyTorch modules. Use when training a network to predict HBV parameters or backpropagating through a rainfall-runoff model, for non-commercial work.
license: CC0-1.0
metadata:
  package: pypi:hydrodl2
  version: "1.4.1"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install hydrodl2`. The licence from Penn State allows non-commercial use only; commercial use needs their written consent.

```python
import torch, hydrodl2

print(hydrodl2.available_models())        # hbv, hbv_1_1p, hbv_2, hbv_2_hourly, hbv_adj ...
model = hydrodl2.load_model("hbv")(device=torch.device("cpu"))
days, basins = 200, 3
forcing = torch.rand(days, basins, 3) * torch.tensor([10.0, 20.0, 4.0])
raw = torch.zeros(days, basins, model.learnable_param_count, requires_grad=True)
out = model({"x_phy": forcing}, raw)
out["streamflow"].mean().backward()
```

`load_model()` returns the class, so instantiate it. Forcing has shape time, basin, variable in the order `prcp`, `tmean`, `pet`. Pass the raw network output as parameters: the model applies the sigmoid and scales to HBV ranges itself. `streamflow` comes back as time, basin, 1.

By default all parameters are static, taken from the last time step, and nothing is spun up. Pass a `config` dictionary with `warmup`, `nmul` and `dynamic_params` (`{"Hbv": ["parBETA"]}`) to change that; `dynamic_params` is required once you give a config. For full training loops use the group's companion package, generic_deltamodel.

Docs: https://github.com/mhpi/hydrodl2/tree/master/docs
