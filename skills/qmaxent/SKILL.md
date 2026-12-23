---
name: qmaxent
description: QMaxent, a QGIS plugin that runs Maxent-style species distribution models through elapid. Use when someone wants a point-and-click SDM inside QGIS 3.44 with spatial cross-validation and survey-site selection.
license: CC0-1.0
metadata:
  package: qgis:qmaxent
  version: "0.2.1"
  checked: "2026-12-23"
  example: read
---

QMaxent runs inside QGIS 3.44 or a later 3.x; its metadata stops at 3.99, so QGIS 4 will not offer it. It uses the Python library elapid, with no Java or maxent.jar. For scripted work call elapid directly.

After installing the plugin, a second step is needed: open QMaxent Dependencies and install the missing Python packages (about 150 MB on Windows). Repeat it once after updating from 0.2.0, then restart QGIS if asked.

The default evaluation is Geographic K-Fold, so AUC is usually not comparable with random splits. With that setting, jackknife test AUC changed in 0.2.1; fitted models did not. Saved models are Python pickles, so load only files you trust. "Export for external Maxent" writes inputs for maxent.jar.

```text
Plugins > Manage and Install Plugins > search "QMaxent" > Install Plugin
Plugins > QMaxent > QMaxent Dependencies > Install / Update Dependencies
Plugins > QMaxent > QMaxent Analysis
  1 Data: presence points and rasters, Check Raster Consistency
  2 Parameters: features Auto, evaluation Geographic K-Fold, then Run Maxent
  4 Results: output cloglog, Run Spatial Projection
```

Docs: https://osgeokr.github.io/qmaxent/manual/
