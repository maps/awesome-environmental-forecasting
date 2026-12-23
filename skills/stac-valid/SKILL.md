---
name: stac-valid
description: stac-valid, the STAC validator formerly named stac-validator. Use when checking STAC items, collections or whole catalogues from a shell, CI job or Python.
license: CC0-1.0
metadata:
  package: pypi:stac-valid
  version: "4.9.1"
  checked: "2026-12-23"
  example: ran
---

The package was renamed from `stac-validator` in 4.2.0. The old PyPI name is now a stub that installs `stac-valid`, and the old command prints a warning. The Python module is still `stac_validator`.

```python
from stac_validator.fast_validator import FastValidator

v = FastValidator("item.json")
v.run()
print(v.valid)
```

From a shell:

- `stac-valid fast item.json` is the quick check.
- `stac-valid validate item.json --extensions` also checks each declared extension and prints JSON with `valid_stac`.
- `stac-valid batch` handles many files.

For machines without internet access, run `stac-valid prefetch` once with `STAC_VALIDATOR_CACHE_DIR` set, then use `fast` with the same variable. The `validate` and `batch` commands do not read that cache. Pass `--api` to `fast` when the target is the root of a STAC API. Python 3.10 or newer.

Docs: https://staclabs.github.io/stac-validator/
