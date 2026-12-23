---
name: ednabridge
description: eDNAbridge, R package that turns eDNA tables into Darwin Core Archives and uploads them to a GBIF IPT. Use when publishing metabarcoding results to GBIF from R, or working with Wilderlab data.
license: CC0-1.0
metadata:
  package: github:gbif/eDNAbridge
  version: "0.3.2"
  checked: "2026-12-23"
  example: ran
---

Install with `remotes::install_github("gbif/eDNAbridge")`. Most steps need internet access, because the package fetches the current Darwin Core schema from GBIF.

```r
library(eDNAbridge)
raw <- data.frame(id = c("a1", "a2"), taxon = c("Gadus morhua", "Clupea harengus"),
                  date = c("2026-05-01", "2026-05-02"), lat = c(51.1, 51.2), lon = c(-4.2, -4.3))
occ <- ingest_read_and_map_table(raw, c(occurrenceID = "id", scientificName = "taxon",
  eventDate = "date", decimalLatitude = "lat", decimalLongitude = "lon"))
occ$basisOfRecord <- "MaterialSample"
issues <- val_validate_all_fields(occ)          # stop on rows with error_level "error"
frames <- gen_tibble_to_dwc_frames(occ)
eml <- eml_base() |> eml_set_title("Example eDNA dataset")
meta <- meta_xml_base() |> meta_xml_add_file(type = "core", df = frames$occurrence_core,
                                             location = "occurrence_core.txt")
gen_make_dwc_archive(frames["occurrence_core"], eml, meta, file.path(tempdir(), "dwca.zip"))
```

The mapping reads `Darwin Core term = "your column"`, and unmapped columns are ignored. Check that the zip exists afterwards: when the output folder is on a different disk from `tempdir()`, the function returns the path with only a warning and writes nothing. Write to `tempdir()`, then use `file.copy()`.

`frames` also gains `dna_extension` when you map a `DNA_sequence` column, and `mof_extension` for measurements. Add each with `meta_xml_add_file(type = "extension", ...)`. A publishable EML file needs more `eml_*` calls than the title. `ipt_upload_and_publish()` uploads to an IPT and needs its login. Wilderlab import needs their API keys.

Docs: https://github.com/gbif/eDNAbridge
