---
name: edna2dwc
description: edna2dwc, command line tool that converts eDNA results into a Darwin Core Archive for GBIF and OBIS. Use when publishing metabarcoding data from Excel, QIIME 2, BIOM, phyloseq or CSV files.
license: CC0-1.0
metadata:
  package: github:intertidalagency/edna2dwc
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Install with `uv tool install git+https://github.com/intertidalagency/edna2dwc`, then run `edna2dwc doctor`. Work in one directory per dataset. You write a short script that reads the source files into plain tables under `tables/`, keyed by `featureID` and `sampleID`; the tool does the rest.

```bash
edna2dwc inspect data/
edna2dwc init --dataset-id my-survey-2026 --scan data/
python read_inputs.py        # yours: writes tables/counts.csv, taxonomy.csv, samples.csv
edna2dwc record-step --config conversion.yaml --script read_inputs.py \
  --command "python scripts/read_inputs.py" --raw data/counts.csv
edna2dwc assemble --counts tables/counts.csv --features tables/taxonomy.csv --samples tables/samples.csv
edna2dwc resolve-taxonomy    # looks names up in WoRMS and GBIF
edna2dwc build               # repeat until REVIEW.md says it finished
edna2dwc evaluate archive/
```

`build` stops with `needs_decision` until `answers.yaml` holds the title, creators, abstract, licence, contacts, publication date and what each marker amplifies. Those answers belong to the researcher. Leave a missing coordinate, date or taxon blank and report it. Never fill in the `confirmed` field yourself.

Keep `--dataset-id` stable, because it starts every `occurrenceID`. `evaluate --gbif` uploads the archive to GBIF and needs an account.

The project ships a fuller skill: https://github.com/intertidalagency/edna2dwc/blob/main/skills/convert-edna-to-dwc/SKILL.md

Docs: https://github.com/intertidalagency/edna2dwc/blob/main/docs/quickstart.md
