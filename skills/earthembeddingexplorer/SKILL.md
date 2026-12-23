---
name: earthembeddingexplorer
description: EarthEmbeddingExplorer, a web app that searches 249,000 Sentinel-2 images by text, picture or place. Use when hunting for example sites worldwide, or comparing how embedding models retrieve scenes.
license: CC0-1.0
metadata:
  package: github:OpenGeoScope/EarthEmbeddingExplorer
  version: "none"
  checked: "2026-12-23"
  example: read
---

The index samples about 1% of the world's land, so it finds examples of a landscape and cannot list every occurrence. Try the hosted app first: https://modelscope.ai/studios/Major-TOM/EarthEmbeddingExplorer/

To run it yourself, start with one model:

```bash
git clone https://github.com/OpenGeoScope/EarthEmbeddingExplorer
cd EarthEmbeddingExplorer
pip install -r requirements.txt
export DOWNLOAD_ENDPOINT=modelscope.ai    # or huggingface; the default is modelscope.cn
python app.py --models SigLIP
```

SigLIP suits everyday words and FarSLIP remote-sensing terms; TIPSv2 and Qwen3VL also take text or images. DINOv2, Clay and OlmoEarth take images only, and SatCLIP takes coordinates. Each model brings its own weights and an embedding file; the SigLIP file is 1.2 GB. `configs/config.yaml` points those files at ModelScope whichever endpoint you choose.

For scripted searches skip the app and read the vectors from https://huggingface.co/datasets/Major-TOM/Core-S2RGB-249k-SigLIP, a GeoParquet file under CC-BY-SA-4.0.

Docs: https://github.com/OpenGeoScope/EarthEmbeddingExplorer
