---
name: opensoundscape
description: OpenSoundscape, Python toolkit for bioacoustic classifiers, spectrograms and sound localisation. Use when training or running a CNN on recordings, locating calls with recorder arrays, or upgrading from 0.12.
license: CC0-1.0
metadata:
  package: pypi:opensoundscape
  version: "0.13.5"
  checked: "2026-12-23"
  example: ran
---

0.13.0 makes spectrograms with torchaudio, so values, features and scores differ from 0.12: recompute everything in a project rather than mixing versions. Models saved earlier load with their old preprocessing, and `use_legacy_spectrogram=True` keeps it for new ones. `CNN` now requires `sample_rate`.

Repeat any localisation done before 0.13.4. `least_squares`, the default, often stopped far from the solution, `gillette` gave wrong positions, and `soundfinder` could pick the wrong one of two candidates.

```python
# pip install opensoundscape
from opensoundscape import Audio, Spectrogram, CNN

spec = Spectrogram.from_audio(Audio.from_file("soundscape.wav", duration=6))
model = CNN(architecture="resnet18", classes=["a", "b"], sample_duration=3, sample_rate=32000)
scores = model.predict(["soundscape.wav"], batch_size=4)   # one row per (file, start_time, end_time)
```

`predict()` returns raw logits unless you set `activation_layer`. A clip that fails to load gives NaN in its row, so count those before averaging. Training defaults changed in 0.13 (AdamW, cosine schedule, counted in steps). `model.save_onnx()` needs `opensoundscape[onnx]` and the `TorchSpectrogramPreprocessor`. For pretrained models use bioacoustics-model-zoo.

Docs: https://opensoundscape.org
