---
name: bacpipe
description: bacpipe, one interface to about 27 bioacoustic models with clustering, probing and a dashboard. Use when comparing embeddings from BirdNET, Perch, BirdMAE, bat or whale models on the same recordings.
license: CC0-1.0
metadata:
  package: pypi:bacpipe
  version: "1.3.6"
  checked: "2026-12-23"
  example: ran
---

Choose bacpipe to compare many models on one dataset; for a single model its own package is lighter. `bacpipe.play()` runs the whole pipeline and opens the dashboard. Set `bacpipe.config.audio_dir` and `.models` first, or it runs on bundled test audio.

To use `Embedder` directly, fetch the checkpoint with `ensure_models_exist()` first; the README example leaves that out and stops with a missing file.

```python
# pip install bacpipe      (Python 3.11 or 3.12)
import bacpipe

if __name__ == "__main__":
    bacpipe.ensure_models_exist(model_names=["birdnet"])
    em = bacpipe.Embedder("birdnet")
    x = em.get_embeddings_from_model("soundscape.wav")     # (windows, 1024)
    # many models: bacpipe.run_pipeline_for_models(models=["birdnet", "perch_v2"], audio_dir="audio")
```

`"birdnet"` is BirdNET 2.4 and `"birdnet_v3"` is 3.0. Checkpoints go to `bacpipe_model_checkpoints` in the working directory. The Linux package needs CUDA wheels that exist for x86-64 only, so ARM Linux fails to install. Audio on a server: `audio_dir = "ssh /path/on/server"` plus `ssh_configs` in the settings. Each model keeps its own licence.

Docs: https://bacpipe.readthedocs.io/en/latest/
