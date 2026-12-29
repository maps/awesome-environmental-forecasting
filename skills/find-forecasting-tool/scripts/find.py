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
SUBJECTS = CATALOG.with_name("subjects.tsv")


def words(text):
    return re.findall(r"[^\W_]+", text.casefold())


def subjects():
    for line in SUBJECTS.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            aliases, ids = line.split("\t")
            for alias in aliases.split("|"):
                yield alias, ids.split()


def overlap(phrase, line):
    # A measurement can be written as "soil carbon" or "carbon in the soil".
    if f" {phrase} " in line:
        return True
    parts = phrase.split()
    if len(parts) != 2:
        return False
    a, b = map(re.escape, parts)
    gap = r" (?:\w+ ){0,3}"
    return re.search(f" (?:{a}{gap}{b}|{b}{gap}{a}) ", line) is not None


def opening(entries, text):
    # Keep decimal points inside measurements. Ignore instructions outside the question.
    sentences = re.split(r"(?<=[?!])|\.(?=\s)|\n", text)
    questions = [s for s in sentences if s.endswith("?")]
    lines = []
    for s in questions or sentences:
        line = " " + " ".join(words(s)) + " "
        # The biological event shares a word with the astronomical tide.
        lines.append(re.sub(r"\bred tides?\b", "", line))
    matches = []
    for alias, ids in subjects():
        phrase = " ".join(words(alias))
        if any(overlap(phrase, line) for line in lines):
            matches.append((len(phrase.split()), alias, ids))
    if not matches:
        return []
    # Longer phrases identify a more specific subject. Keep catalogue order within a tie.
    size = max(n for n, _, _ in matches)
    selected = {uid: alias for n, alias, ids in matches if n == size for uid in ids}
    return [dict(r, subject=selected[r["id"]]) for r in entries if r.get("id") in selected][:3]


def search(entries, text):
    terms = list(dict.fromkeys(words(text)))[:128]
    if not terms:
        return []
    # Only token literals reach MATCH.
    query = " OR ".join(f'"{w}"' for w in terms)
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE VIRTUAL TABLE docs USING fts5(label, summary, description, tokenize='porter unicode61')")
        db.executemany("INSERT INTO docs(rowid, label, summary, description) VALUES (?, ?, ?, ?)", (
            (i, f"{r['name']} {r.get('id', '')}", r["what"], r.get("description", ""))
            for i, r in enumerate(entries)
        ))
        matches = db.execute("""
            SELECT rowid, highlight(docs, 2, char(1), char(2))
            FROM docs WHERE docs MATCH ? ORDER BY rank, label
        """, (query,))
        rows = []
        for i, description in matches:
            row = entries[i]
            visible = (row["name"] + " " + row["what"]).casefold()
            hits = re.findall(r"\x01(.*?)\x02", description.casefold())
            extra = dict.fromkeys(w for w in hits if w not in visible)
            rows.append(dict(row, extra=", ".join(extra)))
            if len(rows) == 6:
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
        "Optional catalogue entries on this subject. Coverage and inputs vary.",
        *(f"[{row['subject']}] {card(row)}" for row in rows),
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
        content = context_for(opening(entries, text))
        if args.hook:
            print(json.dumps({"hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit", "additionalContext": content,
            }} if content else {}))
        elif content:
            print(content)
    elif args.terms:
        rows = search(entries, " ".join(args.terms))
        print("\n".join(map(card, rows)) or "No matches in this catalogue.")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
