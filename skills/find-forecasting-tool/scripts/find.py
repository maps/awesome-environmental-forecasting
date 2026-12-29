"""Local catalogue lookup. The hook returns reference text and never calls a tool."""
import argparse
import json
from pathlib import Path
import re
import shlex
import sqlite3
import sys

HERE = Path(__file__).resolve()
CATALOG = HERE.parents[1] / "references" / "catalog.jsonl"
# Common task words can match an unrelated guide. Keep them for explicit searches.
GENERIC = set("""
and are can could data date dates day days environmental estimate find fix fixing import imports error
package install for forecast forecasts forecasting from give has have how into its like model models month months next observations
one over past predict prediction predictions probability python question series should that
the their these this time tool tools use used using want what when where which will with year years
""".split())


def search(entries, text, context):
    words = list(dict.fromkeys(re.findall(r"[^\W_]+", text.casefold())))
    if context:
        words = [w for w in words if len(w) > 2 and not w.isdigit() and w not in GENERIC]
    if len(words) < (2 if context else 1):
        return []
    # Only token literals reach MATCH. Limit work even for pasted documents.
    terms = words[:128]
    query = " OR ".join(f'"{w}"' for w in terms)
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE VIRTUAL TABLE docs USING fts5(label, summary, description, tokenize='porter unicode61')")
        db.executemany("INSERT INTO docs(rowid, label, summary, description) VALUES (?, ?, ?, ?)", (
            (i, f"{r['name']} {r.get('id', '')}", r["what"], r.get("description", ""))
            for i, r in enumerate(entries) if not context or "guide" in r
        ))
        # Count stems, so "water" and "waters" count once even across fields.
        if context:
            db.execute("CREATE VIRTUAL TABLE tokens USING fts5vocab(docs, instance)")
            db.execute("INSERT INTO docs(rowid, label) VALUES (-1, ?)", (" ".join(terms),))
            eligible = {row[0] for row in db.execute("""
                SELECT doc FROM tokens WHERE doc >= 0
                AND term IN (SELECT term FROM tokens WHERE doc = -1)
                GROUP BY doc HAVING count(DISTINCT term) >= 2
            """)}
            db.execute("DELETE FROM docs WHERE rowid = -1")
        matches = db.execute("""
            SELECT rowid, highlight(docs, 2, char(1), char(2))
            FROM docs WHERE docs MATCH ? ORDER BY rank, label
        """, (query,))
        rows = []
        for i, description in matches:
            if context and i not in eligible:
                continue
            row = entries[i]
            visible = (row["name"] + " " + row["what"]).casefold()
            hits = re.findall(r"\x01(.*?)\x02", description.casefold())
            extra = dict.fromkeys(w for w in hits if w not in visible)
            rows.append(dict(row, extra=", ".join(extra)))
            if len(rows) == (3 if context else 6):
                break
        return rows


def card(row):
    if "guide" not in row:
        return f"{row['name']} ({row['kind']}) | {row['what']}. | {row['link']}"
    evidence = "maintainer ran example" if row["example"] == "ran" else "example checked by reading only"
    extra = f" Guide also mentions {row['extra']}." if row.get("extra") else ""
    return (f"{row['name']} ({row['version']}) | {row['what']}.{extra} | login: {row['login']} "
            f"| {evidence} | --show {row['id']}")


def context_for(rows):
    if not rows:
        return ""
    return "\n".join([
        "Optional environmental catalogue matches by wording. Examples can require local inputs.",
        *map(card, rows),
        f"Local guides: python3 -I {shlex.quote(str(HERE))} --show ID",
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--context", action="store_true", help="read a task from stdin")
    mode.add_argument("--hook", action="store_true", help="UserPromptSubmit JSON on stdin")
    mode.add_argument("--show", metavar="ID", help="full guide, including example and limits")
    mode.add_argument("--moved", metavar="TEXT", help="service changes and retirements")
    parser.add_argument("terms", nargs="*")
    args = parser.parse_args()
    with CATALOG.open(encoding="utf-8") as file:
        items = [json.loads(line) for line in file]
    entries = [r for r in items if "name" in r]
    if args.show:
        row = next((r for r in entries if r.get("id") == args.show), None)
        if not row:
            parser.error("No guide with that ID. Search by name to see the IDs.")
        print(card(row), row["link"],
              f"Release: {row['date']} | Guide checked: {row['checked']}",
              f"Licence: {row['licence']} | Install: {row['install']}", "", row["guide"], sep="\n")
    elif args.moved:
        print("\n".join(r["notice"] for r in items
                        if "notice" in r and args.moved.casefold() in r["notice"].casefold()) or "No notice found.")
    elif args.context or args.hook:
        text = json.load(sys.stdin).get("prompt", "") if args.hook else sys.stdin.read()
        content = context_for(search(entries, text, True))
        if args.hook:
            print(json.dumps({"hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit", "additionalContext": content,
            }} if content else {}))
        elif content:
            print(content)
    elif args.terms:
        rows = search(entries, " ".join(args.terms), False)
        print("\n".join(map(card, rows)) or "No matches in this catalogue.")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
