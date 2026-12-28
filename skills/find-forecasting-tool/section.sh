#!/bin/sh
# List one section of the index, one short line per tool.
#   sh section.sh             the section names
#   sh section.sh NAME        every tool in the section, with what changed in the older ones
#   sh section.sh NAME new    only the tools marked New
# NAME is the start of a section's name, in any case, such as fire.
root=$(cd "$(dirname "$0")/../.." && pwd)
awk -v want="$1" -v only="$2" -v root="$root" '
  /^## / {
    name = substr($0, 4)
    on = want != "" && index(tolower(name), tolower(want)) == 1
    if (name !~ /^(Skills|Contents|Contributing|Licence)$/) names = names "  " name "\n"
    if (on) { found = 1; print "## " name }
    next
  }
  on && /^- / {
    if (only == "new" && !/\| New \|/ && name !~ /^Moved/) { older++; next }
    sub(/\(http[^)]*\)/, "")
    if (match($0, / \| [^|]*, [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9] \|/)) {
      head = substr($0, 1, RSTART - 1)
      sub(/.*\| login/, " | login")
      $0 = head $0
    }
    print
  }
  END {
    if (want == "") { printf "Sections:\n%s", names; exit 0 }
    if (!found) { printf "No section starts with that. The sections:\n%s", names; exit 1 }
    if (older) print "(" older " older tools with recent changes not shown)"
    print "A tool guide: cat " root "/skills/NAME/SKILL.md, where NAME is the word after skill:"
  }' "$root/README.md"
