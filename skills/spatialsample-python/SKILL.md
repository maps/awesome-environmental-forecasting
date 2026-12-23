---
name: spatialsample-python
description: spatialsample for Python, spatially balanced survey design (GRTS, BAS, LPM) and estimation. Use when choosing field sites, sizing a map accuracy sample, or computing Olofsson area estimates.
license: CC0-1.0
metadata:
  package: pypi:spatialsample
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install spatialsample`. It shares its name with the R tidymodels package, which makes resampling folds; for folds in Python use spatialcv.

```python
import spatialsample as ss

area = ss.Region.from_coords(
    [(0, 0), (1000, 0), (1000, 600), (600, 600), (600, 1000), (0, 1000)])
sites = ss.grts(area, n=50, n_over=10, seed=1)   # 50 base sites, 10 replacements
base = sites.base()
y = 10 + 0.01 * base.xy[:, 0]                    # field measurements go here
est = ss.estimate(base, y)
print(est.mean, est.mean_se)
```

Coordinates are treated as planar and longitude and latitude raise no error, so reproject first. Pass only `sites.base()` to `estimate()`; replacement sites are for locations that crews cannot reach, used in the order given. `est.ci_low` and `est.ci_high` bound the total, so build an interval for the mean from `mean_se`.

`grts()` and `lpm()` also accept an array of candidate sites with a size measure `prob=`. For map accuracy, `olofsson(matrix, mapped_area)` expects map classes in rows and reference classes in columns.

Docs: https://geophilo.com/sdks/spatialsample/
