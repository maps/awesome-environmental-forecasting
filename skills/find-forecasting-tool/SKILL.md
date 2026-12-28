---
name: find-forecasting-tool
description: Searchable index of environmental forecasting software, pretrained models and open data that is new or changed in the past 12 months, with a short usage guide for each tool. Use when choosing a forecasting method, model or data source for ecology, water, ocean, fire, weather or land work, or when a call you remember fails.
license: CC0-1.0
---

Your training may predate these tools, so search the index before you name a package or write a call from memory.

## Find the local copy

This uses the copy at `$FORECASTING_TOOLS_DIR`, then the one in your home folder, and clones the public repository when neither exists. It needs no login.

```sh
dir="${FORECASTING_TOOLS_DIR:-$HOME/awesome-environmental-forecasting}"
[ -f "$dir/README.md" ] || dir="$HOME/awesome-environmental-forecasting"
[ -f "$dir/README.md" ] || git clone --depth 1 https://github.com/maps/awesome-environmental-forecasting "$dir"
echo "$dir"
```

If your shell forgets variables between calls, write the printed path in place of `$dir` below.

## Search the index

Each line of `README.md` is one tool: what it does, whether it is new or what changed, version and date, licence, install, login, and the name of its skill. Try synonyms, then the package name.

```sh
grep -iE '^- .*(streamflow|river|flood)' "$dir/README.md"
grep -A40 '^## Moved, retired' "$dir/README.md"    # old names and what replaced them
```

## Read the tool's skill

Read the skill of every tool you shortlist before writing code with it. The name is at the end of the tool's line; `chronos` is an example.

```sh
cat "$dir/skills/chronos/SKILL.md"
```

Versions in the index are the ones checked on the date in each skill, so confirm the installed version before relying on a call. When nothing matches, say the index has no entry and use your own knowledge; the index covers what is new or changed, and leaves out tools that stayed the same.

## Optional: install a tool's skill

With the GitHub CLI signed in, you can keep one tool's skill installed for later sessions. Change `claude-code` to the agent you use.

```sh
gh skill preview maps/awesome-environmental-forecasting chronos
gh skill install maps/awesome-environmental-forecasting chronos --agent claude-code
```
