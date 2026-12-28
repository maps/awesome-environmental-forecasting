#!/bin/sh
# List one section of the index, one short line per tool.
#   sh section.sh NAME        the New entries
#   sh section.sh NAME all    every entry, with what changed in the older tools
# NAME is the start of a section's name, in any case, such as time-series. With no NAME, list the sections.
root=$(cd "$(dirname "$0")/../.." && pwd)
awk -v want="$1" -v all="$2" -v root="$root" '
  /^## / {
    name = substr($0, 4)
    on = want != "" && index(tolower(name), tolower(want)) == 1
    if (name !~ /^(Skills|Contents|Contributing|Licence)$/) names = names "  " name "\n"
    if (on) { found = 1; print "## " name }
    next
  }
  on && /^- / {
    if (!/\| New \|/ && all == "" && name !~ /^Moved/) { older++; next }
    sub(/\(http[^)]*\)/, "")
    if (match($0, / \| [^|]*, [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9] \|/)) {
      head = substr($0, 1, RSTART - 1)
      sub(/.*\| login/, " | login")
      $0 = head $0
    }
    print
  }
  END {
    if (!found) { printf "Give the start of one of these section names:\n%s", names; exit 1 }
    if (older) print "(" older " older tools with recent changes: add the word all)"
    print "Read the guide of each one you shortlist: cat " root "/skills/NAME/SKILL.md"
  }' "$root/README.md"
