---
name: weathernext
description: WeatherNext, Google DeepMind's open global weather models. Use when running WeatherNext 2, WeatherNext Cyclones, GenCast or GraphCast yourself, or porting code that imports `graphcast`.
license: CC0-1.0
metadata:
  package: github:google-deepmind/weathernext
  version: "0.3.0"
  checked: "2026-12-23"
  example: ran
---

WeatherNext 2 weights are public since v0.3.0 (August 2026). The repository was `google-deepmind/graphcast`; the package is now `weathernext`, with the older models in `weathernext.weathernext1_graph.graphcast` and `weathernext.weathernext1_gen.gencast`. Pin the tag, because the API carries no stability promise.

```python
# pip install git+https://github.com/google-deepmind/weathernext.git@v0.3.0
import io, urllib.request
from weathernext.utils import checkpoint, fiddle_config_io
from weathernext.weathernext2 import fgn

config = fiddle_config_io.get_fiddle_config_by_name("weathernext2/configs/WeatherNextCyclones_Mini")
url = ("https://storage.googleapis.com/dm_graphcast/weathernext2/params/"
       "WeatherNextCyclones_Mini_%3C2024.npz")          # 227 MB, no login
ckpt = checkpoint.load(io.BytesIO(urllib.request.urlopen(url).read()), fgn.CheckPoint)
print(config.task.input_variables, config.task.input_duration)
```

`<2024` in a file name means trained on data before 2024. The Mini model is 1°; the others are 0.25° in four seeds (`_model1` to `_model4`) and need a TPU or an H100. On a GPU set the mesh transformer's `attention_type` to `triblockdiag_mha`, as the notebook does. `WeatherNext2_<2025` starts from HRES analysis, adds 100 m wind and also forecasts cyclones. Follow the notebook for the rollout. Ready-made forecasts are on Google Cloud and Open-Meteo. Code is Apache-2.0, weights CC-BY-4.0.

Docs: https://github.com/google-deepmind/weathernext/blob/master/docs/weathernext2/wn2_demo.ipynb
