---
name: roda-mcp-server
description: roda-mcp-server, MCP server for the Registry of Open Data on AWS. Use when looking for an open dataset on S3, its bucket layout, licence or STAC endpoint, before writing code to read it.
license: CC0-1.0
metadata:
  package: pypi:awslabs.roda-mcp-server
  version: "0.1.9"
  checked: "2026-12-23"
  example: ran
---

Search first, then use the returned `slug` in the other tools. `search_datasets` takes a plain query with optional `tags`, `organization` and `license_type`. `get_dataset_details` gives buckets and access terms, `preview_dataset` lists objects in the bucket, `sample_dataset` reads the first 100 KB of one file, and `search_stac_endpoints` finds datasets with a STAC catalogue. Search ranks loosely and reports hundreds of matches, so check the description and licence of each hit.

It finds and samples data. Read the data itself with xarray, GDAL or DuckDB on the S3 path. Buckets marked requester-pays need AWS credentials and cost money. AWS labels the server for development and evaluation.

```sh
claude mcp add roda-mcp -- uvx awslabs.roda-mcp-server@latest
```

Docs: https://github.com/awslabs/mcp/tree/main/src/roda-mcp-server
