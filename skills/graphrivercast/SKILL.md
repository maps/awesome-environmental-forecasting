---
name: graphrivercast
description: GraphRiverCast, a small pretrained graph model of discharge, depth and storage on a river network. Use when you have runoff for connected reaches, including ungauged ones, and want a fast routing model.
license: CC0-1.0
metadata:
  package: github:HanchengRen/GraphRiverCast
  version: "2.0.0"
  checked: "2026-12-23"
  example: ran
---

It takes runoff and routes it, so you supply runoff for the whole forecast window. Weights are in the repository (97,000 parameters). `GRC_ColdStart.ckpt` needs no past river state, and `GRC_HotStart.ckpt` needs a history. The licence is CC BY-NC-ND 4.0: no commercial use, and no sharing of modified versions.

No input data ships with it. Put one NetCDF file in the data folder with daily `runoff`, `outflw`, `rivdph` and `storage` by time and reach, eleven CaMa-Flood channel and floodplain fields, and `edge_index`. `data/DATA_GUIDE.md` gives names and units. The file must start on 1 January 2000: the script counts days from that date and ignores the file's own start, so any other start silently reads the wrong days. `--history` defaults to 365 days, the length used in pretraining, and the 60 below is a shorter warm-up for a quick test. The script scales each reach by its own simulated history, so an uncalibrated history gives uncalibrated output. Install `omegaconf` too, which the requirements omit, and keep `torch<2.14` because PyTorch Geometric failed to import on torch 2.16 here.

```bash
git clone https://github.com/HanchengRen/GraphRiverCast && cd GraphRiverCast
pip install "torch<2.14" torch_geometric scipy xarray netCDF4 omegaconf
python -m src.inference --checkpoint checkpoints/pretrain/GRC_ColdStart.ckpt \
    --data-dir data/myriver --start-date 2015-01-01 --history 60 --future 30 \
    --device cpu --output-dir output   # writes output/predictions.nc
```

Docs: https://github.com/HanchengRen/GraphRiverCast/blob/main/MODEL_CARD.md
