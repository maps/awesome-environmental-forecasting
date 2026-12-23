---
name: echopype
description: echopype, Python processing of scientific echosounder data to calibrated backscatter. Use when converting EK60, EK80, AZFP or BI500 raw files to Sv or MVBS, or when an install gives a version older than 0.12.
license: CC0-1.0
metadata:
  package: pypi:echopype
  version: "0.12.0"
  checked: "2026-12-23"
  example: ran
---

0.12.0 needs Python 3.13 or newer. On Python 3.12 pip installs 0.11.1 without a warning, so check `ep.__version__`. The project moved from OSOceanAcoustics to the echostack-org organisation on GitHub.

0.12.0 adds BI500 files, `channels=` to read only some channels, and `commongrid.resample_to_geometry()`, which follows Echoview's match geometry. `combine_echodata` still works but warns that support ends in 0.12.1.

```python
# pip install echopype      (Python 3.13+)
import urllib.request, echopype as ep

f = "Summer2017-D20170615-T190214.raw"
urllib.request.urlretrieve("https://noaa-wcsd-pds.s3.amazonaws.com/data/raw/Bell_M._Shimada/SH1707/EK60/" + f, f)
ed = ep.open_raw(f, sonar_model="EK60")
ds_Sv = ep.calibrate.compute_Sv(ed)                  # dB; channel, ping_time, range_sample
mvbs = ep.commongrid.compute_MVBS(ds_Sv, range_bin="5m", ping_time_bin="20s")
```

`EchoData` is built on `xarray.DataTree` since 0.10.0. AZFP also needs `xml_path`. For EK80 give `compute_Sv` both `waveform_mode` and `encode_mode`. Bins are strings with units.

Docs: https://echopype.readthedocs.io/en/stable/
