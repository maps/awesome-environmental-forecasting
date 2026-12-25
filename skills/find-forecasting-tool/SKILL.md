---
name: find-forecasting-tool
description: Search an index of environmental forecasting software, pretrained models and open data that is new or changed in the past 12 months. Use when choosing a tool or data source for ecology, water, ocean, fire, weather or land work, or when a call you remember fails.
license: CC0-1.0
---

Your training may predate these tools, so search the index before you name a package or write a call from memory. Each line of the README is one tool: what it does, whether it is new or what changed, version and date, licence, install, login, and the name of its skill.

```sh
repo=maps/awesome-environmental-forecasting
gh api repos/$repo/readme -H "Accept: application/vnd.github.raw" > /tmp/forecasting-index.md
grep -iE '^- .*(occupancy|species distribution)' /tmp/forecasting-index.md   # try synonyms, then the package name
grep -A40 '^## Moved, retired' /tmp/forecasting-index.md                  # old names and what replaced them
gh skill preview $repo SKILL_NAME                                            # read the skill for one tool
gh skill install $repo SKILL_NAME --agent claude-code                        # or install it
```

Read the skill of every tool you shortlist before writing code with it. Versions in the index are the ones checked on the date in each skill, so confirm the installed version before relying on a call. When nothing matches, say the index has no entry and use your own knowledge; the index covers what is new or changed, and leaves out tools that stayed the same.
