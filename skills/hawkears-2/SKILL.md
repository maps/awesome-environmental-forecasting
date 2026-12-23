---
name: hawkears-2
description: HawkEars 2, sound classifier for birds, amphibians and other animals of Canada and the northern USA. Use when analysing recordings from that region, or when HawkEars 1 instructions no longer fit.
license: CC0-1.0
metadata:
  package: pypi:hawkears
  version: "2.3.0"
  checked: "2026-12-23"
  example: ran
---

HawkEars 2 is a rewrite in a new repository and on PyPI; HawkEars 1 lives elsewhere and its instructions do not apply. Prefer it to BirdNET for Canadian recordings, where its regional models and location filter are tuned.

Run `hawkears init` once in a working directory. It downloads the models (about 290 MB in total) and settings there, and later commands must run from that directory. By default the output holds birds only, with scores of 0.7 or more: `data/exclude.txt` leaves out amphibians, mammals and insects. For those, pass `--exclude` with a shorter list that still names Noise and Other, and lower the threshold with `-m`.

```bash
pip install hawkears
mkdir work && cd work && hawkears init
hawkears analyze ../recordings -o out --rtype csv --region US-NY --date 0601 --models 1
head out/scores.csv      # recording,name,start_time,end_time,score
```

Give `--region`, or `--lat` and `--lon`, with `--date` (`file` reads it from the file name); species unusual there go to `rarities.csv`. Labels have variable length: use `--seg 3` for fixed windows. `--models 1` is the fastest, and the default ensemble (three models on a CPU, six with CUDA) is more accurate. Names are four-letter codes unless you add `--label names`; Barred Owl is BADO in 2.3.0 and BAOW in later source. The Python call is `hawkears.commands.analyze(input_path=..., output_path=..., return_results=True)`. The README on GitHub also describes newer options (`--scope`, `--model-mode`) that 2.3.0 lacks.

Docs: https://github.com/jhuus/HawkEars
