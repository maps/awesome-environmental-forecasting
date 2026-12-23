---
name: obisclient-jl
description: OBISClient.jl, a Julia client for the Ocean Biodiversity Information System. Use when fetching marine species records, their licences and citations, or the OBIS bulk export from Julia.
license: CC0-1.0
metadata:
  package: julia:OBISClient
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

An independent client, not run by OBIS. Query results are Tables.jl tables with a fixed set of columns, so `DataFrame(recs)` and `CSV.write` work on them. `flags` is a `Set{String}` per record.

`Pkg.add` installs 0.1.0. The README describes 0.2.0, which is not registered, so `bbox`, `occurrence_grid` and `occurrence_centroid` are undefined after a normal install. Pass `geometry` as a WKT string.

A default query includes quality-flagged records such as `ON_LAND`, so filter on `flags` yourself. Run `estimate_size` before a big pull: above the configured limit the client raises `OBISLargeQueryError`. For those, use `download_exports` and `read_export` with DuckDB loaded. Licences differ between datasets in one result, so check `licenses(recs)` before sharing it.

```julia
using Pkg; Pkg.add("OBISClient")
using OBISClient
println(OBISClient.estimate_size(; scientificname = "Abra alba"))
recs = OBISClient.occurrence("Abra alba"; limit = 50)
OBISClient.nrow(recs)
count(f -> "ON_LAND" in f, recs.flags)
OBISClient.licenses(recs)
print(OBISClient.citations(recs; format = :text))
```

Docs: https://dantebertuzzi.github.io/OBISClient.jl/stable/
