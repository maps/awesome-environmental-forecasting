---
name: ceh-biomonitoring
description: ceh-biomonitoring, UKCEH command line and R package for bird, bat and light-trap moth pipelines. Use when taking recorder or camera-trap files from detection to expert checks and a site report.
license: CC0-1.0
metadata:
  package: github:NERC-CEH/ceh-biomonitoring
  version: "0.5.10"
  checked: "2026-12-23"
  example: ran
---

The toolkit wraps existing models (BirdNET or Perch, BatDetect2, insect image models) and adds what comes around them: species lists, sampling for expert checks, report tables, videos. It is not on PyPI. The installer fetches its own Python and keeps everything in one folder, `CEHBIO_HOME`; name the pipelines you want (`birds`, `bats`, `images`, `all`).

Make a species list first, since every pipeline uses it. `cehbio species-list` builds one from GBIF records, which a person should check. For bats and birds, calls of unlisted species are flagged and kept unless you add `--set species_list_action=remove`.

```bash
git clone https://github.com/NERC-CEH/ceh-biomonitoring.git && cd ceh-biomonitoring
./install.sh bats          # puts cehbio in ~/.local/bin; add that to PATH if the installer says so
cehbio species-list --taxon bats --lat 51.60 --lon -1.12 --since 2015 --out bats.csv
cehbio examples run bats
cehbio run bats --folder /data/recordings --project my-woods --deployment wood-1 \
    --set species_list=bats.csv --max-files 20
cehbio status
```

Results go to `ceh-biomonitoring-results/bats/my-woods/wood-1/` in the home folder. Remove `--max-files` for the full run. The birds pipeline still uses BirdNET 2.4. BirdNET 2.4, BatDetect2 and the moth species models are non-commercial, and the moth-or-not model states no licence for its weights; Perch v2 may be used commercially. In R, install with `remotes::install_github("NERC-CEH/ceh-biomonitoring", subdir = "r")`.

Docs: https://github.com/NERC-CEH/ceh-biomonitoring
