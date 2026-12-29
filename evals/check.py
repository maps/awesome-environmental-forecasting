# /// script
# requires-python = ">=3.10"
# dependencies = ["certifi", "pyyaml"]
# ///
"""Check the README index and its skills against each other and against the registries.

    uv run evals/check.py             everything, about five minutes
    uv run evals/check.py --offline   README, skills and coverage only
    uv run evals/check.py --only a,b  limit the registry and link checks to these skills
    uv run evals/check.py --write-sections   write the finder skill's section files, then check offline

The files in skills/find-forecasting-tool/sections are generated from the README and the
guides. The check fails when one differs from what --write-sections would write.

Every entry needs a skill except three kinds, whose lines end `skill: none (<kind>)`:
benchmark (it scores tools), list (a page to read) and skill pack (it already is skills).
Every skill needs an entry, except those in STANDALONE.

A link that is wrong fails the check: the page is missing (404, 410) or the host name does
not exist. A server that is down or slow (5xx, 408, a timeout, a dropped connection) is
retried with growing waits and then listed as a warning, which does not fail the check.
A warning means the link was not checked, so run the check again later.

Set GITHUB_TOKEN, or sign in with `gh`, to raise GitHub's rate limit.
"""
import argparse
import concurrent.futures as cf
import json
import os
import re
import socket
import ssl
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import certifi
import yaml

ROOT = Path(__file__).resolve().parent.parent
MAX_LINKS = 500
STANDALONE = {"find-forecasting-tool"}
EXEMPT = {"benchmark", "list", "skill pack"}
SPEC_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
ENTRY = re.compile(
    r"- \[(?P<name>[^\]]+)\]\((?P<link>https?://\S+)\) - (?P<what>[^|]+)\. \| (?P<status>New|Changed: [^|]+) \| "
    r"(?P<version>[^|]+), (?P<date>\d{4}-\d\d-\d\d) \| (?P<licence>[^|]+) \| (?P<install>[^|]+) \| "
    r"login: (?P<login>[^|]+) \| skill: (?P<skill>`[a-z0-9-]+`|none \([a-z ]+\))")
MOVED = re.compile(r"- .+ - .+\. \| use [^|]+ \| \[source\]\(https?://\S+\)")
MOVED_SECTION = "Moved, retired or not yet out"
SECTIONS = Path("skills/find-forecasting-tool/sections")
SLUGS = {
    "Spatial and space-time statistics": "spatial-statistics",
    "Bayesian tools, state-space models and data assimilation": "bayesian-state-space",
    "Time-series and tabular forecasting, including pretrained models": "time-series",
    "Scoring, calibration, backtesting and conformal prediction": "scoring-calibration",
    "Species distributions, occupancy and biodiversity": "species-distributions",
    "Population dynamics, fisheries, movement and conservation planning": "populations-movement",
    "Vegetation, phenology, carbon and soils": "vegetation-carbon-soils",
    "Bioacoustics": "bioacoustics",
    "Camera traps, aerial and underwater imagery, eDNA": "imagery-edna",
    "Hydrology and water quality": "hydrology",
    "Ocean, waves and plankton": "ocean",
    "Fire": "fire",
    "Weather and climate models that anyone can run": "weather-climate-models",
    "Weather and climate data, downscaling and indices": "weather-climate-data",
    "Earth observation models and embeddings": "earth-observation",
    "Open data layers": "open-data",
    "Cloud formats, vector search and geospatial tools": "cloud-geospatial",
    "Biodiversity data clients": "biodiversity-clients",
    "Water, ocean, land and air data clients": "environment-data-clients",
    "Agent skills and MCP servers": "agent-skills-mcp",
    "Benchmarks and living reviews": "benchmarks",
    MOVED_SECTION: "moved-retired",
}
LINK = re.compile(r"https?://[^\s<>`\"']+")


def read_readme(text):
    """Return (entries, errors, number of outbound links)."""
    entries, errors, section = [], [], None
    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:]
        if section in (None, "Contents", "Contributing", "Skills", "Licence") or not line.startswith("- "):
            continue
        if section == MOVED_SECTION:
            if not MOVED.fullmatch(line):
                errors.append(f"README line {n}: not in the moved format")
        elif m := ENTRY.fullmatch(line):
            entries.append({**m.groupdict(), "line": n, "section": section})
        else:
            errors.append(f"README line {n}: not in the entry format: {line[:80]}")
    return entries, errors, len(re.findall(r"\]\(https?://", text))


def read_skill(folder):
    """Return (frontmatter, body, errors) for one skill folder."""
    file = folder / "SKILL.md"
    if not file.exists():
        return {}, "", [f"{folder.name}: no SKILL.md"]
    m = re.match(r"---\n(.*?)\n---\n(.*)", file.read_text(), re.S)
    if not m:
        return {}, "", [f"{folder.name}: no frontmatter"]
    try:
        fm = yaml.safe_load(m[1])
    except yaml.YAMLError as err:
        return {}, m[2], [f"{folder.name}: frontmatter is not YAML ({str(err).splitlines()[0]})"]
    bad, name, about, meta = [], fm.get("name"), fm.get("description"), fm.get("metadata", {})
    if name != folder.name:
        bad.append(f"name is {name}")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(name)) or len(str(name)) > 64:
        bad.append("name breaks the Agent Skills naming rule")
    if not isinstance(about, str) or not 1 <= len(about) <= 1024:
        bad.append("description must be text of 1 to 1024 characters")
    if extra := set(fm) - SPEC_FIELDS:
        bad.append(f"fields outside the specification: {sorted(extra)}")
    if not isinstance(meta, dict) or not all(isinstance(v, str) for v in meta.values()):
        bad.append("metadata values must be text")
    if not m[2].strip():
        bad.append("empty body")
    return fm, m[2], [f"{folder.name}: {b}" for b in bad]


def render_sections(text, entries, skills):
    """Return ({file name: text} for every section file, errors)."""
    lines, errors = {}, []
    for e in sorted(entries, key=lambda e: e["status"] != "New"):  # New first, else README order
        line = f"- {e['name']} ({e['status'].split(':')[0]}) - {e['what']}."
        if not e["skill"].startswith("none"):
            slug = e["skill"].strip("`")
            _, found, use = str(skills.get(slug, ({}, ""))[0].get("description")).partition("Use when")
            if slug in skills and not found:
                errors.append(f"{slug}: description has no 'Use when'")
            line += f" {found}{use}".rstrip() + f" | guide: {slug}"
        lines.setdefault(e["section"], []).append(line)
    _, _, moved = text.partition(f"\n## {MOVED_SECTION}\n")
    for line in moved.split("\n## ")[0].splitlines():
        if MOVED.fullmatch(line):  # keep what it was and what to use; drop the links
            line = re.sub(r"\[([^\]]+)\]\(https?://\S+\)", r"\1", line.rpartition(" | ")[0])
            lines.setdefault(MOVED_SECTION, []).append(line)
    errors += [f"section '{s}' has no file name: add it to SLUGS in evals/check.py" for s in lines if s not in SLUGS]
    return {f"{SLUGS[s]}.md": "\n".join([f"# {s}", "", *rows, ""]) for s, rows in lines.items() if s in SLUGS}, errors


def check_sections(root, files):
    """Return an error for each section file on disk that is not what render_sections() gives."""
    folder = root / SECTIONS
    errors = [f"{SECTIONS / name}: out of step with the README or a guide; run uv run evals/check.py --write-sections"
              for name, text in files.items()
              if not (folder / name).exists() or (folder / name).read_text() != text]
    return errors + [f"{SECTIONS / f.name}: no README section makes this file; delete it"
                     for f in sorted(folder.glob("*")) if f.name not in files]


def offline(root, write=False):
    """Return (entries, skills, errors, links). With write, write the section files first."""
    text = (root / "README.md").read_text()
    entries, errors, links = read_readme(text)
    if links > MAX_LINKS:
        errors.append(f"README has {links} links; over {MAX_LINKS} it splits into sub-indexes")
    skills, wanted = {}, {}
    for folder in sorted(p for p in (root / "skills").iterdir() if p.is_dir()):
        fm, body, bad = read_skill(folder)
        skills[folder.name] = (fm, body)
        errors += bad
    for e in entries:
        if e["skill"].startswith("none"):
            if e["skill"][6:-1] not in EXEMPT:
                errors.append(f"{e['name']}: '{e['skill']}' is not an exemption")
            continue
        slug = e["skill"].strip("`")
        if slug in wanted:
            errors.append(f"{slug}: two entries name this skill")
        wanted[slug] = e
    errors += [f"{s}: entry has no skill" for s in wanted if s not in skills]
    errors += [f"{s}: skill has no entry" for s in skills if s not in wanted and s not in STANDALONE]
    errors += [f"{s}: missing" for s in STANDALONE if s not in skills]
    for slug, e in wanted.items():
        if slug not in skills:
            continue
        meta = skills[slug][0].get("metadata") or {}
        listed = "none" if e["version"] == "no numbered release" else e["version"]
        if meta.get("version") != listed:
            errors.append(f"{slug}: skill says version {meta.get('version')}, README says {listed}")
        if ":" not in str(meta.get("package")):
            errors.append(f"{slug}: metadata.package missing")
        if meta.get("example") not in ("ran", "read"):
            errors.append(f"{slug}: metadata.example must be ran or read")
        if meta.get("source") and not (re.search(r"@[0-9a-f]{40}$", meta["source"]) and list((root / "skills" / slug).glob("LICEN[CS]E*"))):
            errors.append(f"{slug}: a vendored skill needs source as owner/repo/path@commit and a licence file")
    files, bad = render_sections(text, entries, skills)
    if write:
        (root / SECTIONS).mkdir(parents=True, exist_ok=True)
        for name, content in files.items():
            (root / SECTIONS / name).write_text(content)
    errors += bad + check_sections(root, files)
    return entries, skills, errors, links


TOKEN = os.environ.get("GITHUB_TOKEN")
TLS = ssl.create_default_context(cafile=certifi.where())
GATES = {}
LOCK = threading.Lock()


WAITS = (2, 10, 40)  # seconds between tries
TIMEOUT = 45


class Outage(Exception):
    """A registry could not be asked, so its answer is unknown."""


def down(status):
    """True when the status says the server is down or slow, which says nothing about the link."""
    if isinstance(status, int):
        return status == 408 or status >= 500
    return status.startswith("no answer")


def request(url, method="GET", limit=None):
    """Return (status, body). Status is an HTTP code, "no such host" or "no answer (reason)".

    A busy, failing or silent server is tried again after each wait in WAITS."""
    host = urllib.parse.urlsplit(url).netloc
    with LOCK:
        gate = GATES.setdefault(host, threading.Semaphore(4))
    headers = {"User-Agent": "Mozilla/5.0 (compatible; list-link-check)", "Accept": "*/*"}
    if TOKEN and host == "api.github.com":
        headers["Authorization"] = f"Bearer {TOKEN}"
    status = "no answer"
    for wait in (*WAITS, None):
        with gate:
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=headers, method=method), timeout=TIMEOUT, context=TLS) as r:
                    return r.status, b"" if method == "HEAD" else r.read(limit)
            except urllib.error.HTTPError as err:
                status = err.code
                err.close()
                if status != 429 and not down(status):
                    return status, b""
            except Exception as err:
                reason = getattr(err, "reason", err)
                status = "no such host" if isinstance(reason, socket.gaierror) else f"no answer ({reason})"
        if wait is not None:
            time.sleep(wait)
    return status, b""


def fetch(url, limit=None):
    """request() for a registry: raise Outage when the server is down, slow or rate-limiting."""
    status, body = request(url, limit=limit)
    if status == 429 or down(status):
        raise Outage(f"{url} answers {status}")
    return status, body


def get_json(url):
    status, body = fetch(url)
    return json.loads(body) if status == 200 else None


def in_registry(package, version):
    """Return (error or None, newest version or None)."""
    kind, name = package.split(":", 1)
    free = version == "none"
    versions, latest = None, None
    if kind == "pypi":
        if d := get_json(f"https://pypi.org/pypi/{name}/json"):
            versions, latest = {v for v, files in d["releases"].items() if files}, d["info"]["version"]
    elif kind == "cran":
        if d := get_json(f"https://crandb.r-pkg.org/{name}/all"):
            versions, latest = set(d["versions"]), d["latest"]
        status, body = fetch(f"https://cran.r-project.org/web/packages/{name}/DESCRIPTION")
        if status != 200:
            return f"{package} is not on CRAN today", None
        latest = re.search(r"^Version:\s*(\S+)", body.decode("utf-8", "replace"), re.M)[1]
        versions = (versions or set()) | {latest}
    elif kind == "r-universe":
        universe, pkg = name.split("/")
        if d := get_json(f"https://{universe}.r-universe.dev/api/packages/{pkg}"):
            versions, latest = {d["Version"]}, d["Version"]
    elif kind == "npm":
        if d := get_json(f"https://registry.npmjs.org/{name.replace('/', '%2F')}"):
            versions, latest = set(d["versions"]), d["dist-tags"]["latest"]
    elif kind == "julia":
        status, body = fetch(f"https://raw.githubusercontent.com/JuliaRegistries/General/master/{name[0].upper()}/{name}/Versions.toml")
        if status == 200:
            found = re.findall(r'^\["([^"]+)"\]', body.decode(), re.M)
            versions, latest = set(found), max(found, key=lambda v: [int(x) for x in re.findall(r"\d+", v)])
    elif kind == "conda-forge":
        if d := get_json(f"https://api.anaconda.org/package/conda-forge/{name}"):
            versions, latest = set(d["versions"]), d["latest_version"]
    elif kind == "duckdb":
        status, body = fetch(f"https://raw.githubusercontent.com/duckdb/community-extensions/main/extensions/{name}/description.yml")
        if status == 200:
            latest = str(yaml.safe_load(body)["extension"]["version"])
            versions = {latest}
    elif kind == "qgis":
        status, body = fetch(f"https://plugins.qgis.org/plugins/{name}/")
        if status == 200:
            versions = set(re.findall(r"\d+(?:\.\d+)+", body.decode("utf-8", "replace")))
    elif kind == "github":
        if get_json(f"https://api.github.com/repos/{name}"):
            versions = set()
            for page in ("tags", "releases"):
                for r in get_json(f"https://api.github.com/repos/{name}/{page}?per_page=100") or []:
                    versions |= set(re.findall(r"\d+(?:\.\d+)+\S*", r.get("tag_name") or r["name"]))
            if not free and version not in versions:
                for file in ("DESCRIPTION", "pyproject.toml", "Project.toml", "package.json", "Cargo.toml", "setup.py", "CITATION.cff"):
                    status, body = fetch(f"https://raw.githubusercontent.com/{name}/HEAD/{file}")
                    if status == 200 and re.search(rf"^\W*version\W+{re.escape(version)}\W*$", body.decode("utf-8", "replace"), re.M | re.I):
                        versions.add(version)
    elif kind in ("hf", "hf-dataset"):
        if get_json(f"https://huggingface.co/api/{'datasets' if kind == 'hf-dataset' else 'models'}/{name}"):
            return None, None
    elif kind == "zenodo":
        if d := get_json(f"https://zenodo.org/api/records/{name}"):
            return None, None
    elif kind == "url":
        _, error, _, warning = bad_link(name)
        if warning:
            raise Outage(warning)
        return error, None
    else:
        return f"{package}: unknown registry", None
    if versions is None:
        return f"{package} not found in its registry", None
    if not free and version not in versions:
        return f"{package} has no version {version}", latest
    return None, latest


def registry_check(package, version):
    """in_registry(), with an outage as a warning: return (error or None, newest version or None, warning or None)."""
    try:
        return (*in_registry(package, version), None)
    except Outage as outage:
        return None, None, f"{package} could not be checked: {outage}"


def bad_link(url):
    """Return (url, error or None, refused, warning or None)."""
    status, _ = request(url, "HEAD")
    if status != 200:
        status, _ = request(url, limit=1000)
    # An API address given without its parameters answers 400 or 422, which shows it is there.
    if isinstance(status, int) and (status < 400 or status in (400, 422)):
        return url, None, False, None
    if status in (401, 403, 405, 406, 429):
        return url, None, True, None
    if down(status):
        return url, None, False, f"{url} could not be checked: {status} after {len(WAITS) + 1} tries"
    return url, f"{url} answers {status}", False, None


def finish(errors, warnings):
    """Print the warnings, the errors and the result. Return the exit code: warnings alone pass."""
    for w in warnings:
        print("WARN", w)
    for e in errors:
        print("FAIL", e)
    print("FAILED" if errors else "PASSED", f"with {len(errors)} errors and {len(warnings)} warnings")
    return 1 if errors else 0


def main():
    global TOKEN
    args = argparse.ArgumentParser()
    args.add_argument("--offline", action="store_true")
    args.add_argument("--only", default="")
    args.add_argument("--write-sections", action="store_true")
    args = args.parse_args()
    entries, skills, errors, links = offline(ROOT, args.write_sections)
    warnings = []
    ran = sum((fm.get("metadata") or {}).get("example") == "ran" for fm, _ in skills.values())
    vendored = sum(bool((fm.get("metadata") or {}).get("source")) for fm, _ in skills.values())
    print(f"{len(entries)} entries, {links} links in the README (limit {MAX_LINKS})")
    print(f"{len(skills)} skills, {vendored} vendored, {ran} with an example that was run")
    if not (args.offline or args.write_sections):
        if not TOKEN:
            TOKEN = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True).stdout.strip() or None
        only = set(filter(None, args.only.split(",")))
        chosen = {s: v for s, v in skills.items() if not only or s in only}
        packages = {s: (fm["metadata"]["package"], fm["metadata"]["version"]) for s, (fm, _) in chosen.items()
                    if {"package", "version"} <= set(fm.get("metadata") or {})}
        text = "" if only else (ROOT / "README.md").read_text()
        urls = set(re.findall(r"\]\((https?://\S+?)\)(?=[\s|.,;:]|$)", text))
        for _, body in chosen.values():
            prose = re.sub(r"```.*?```", "", body, flags=re.S)
            urls |= {u.rstrip(".,;:").removesuffix(")") if u.count("(") < u.count(")") else u.rstrip(".,;:") for u in LINK.findall(prose)}
        urls = {re.sub(r"(github\.com/[^/]+/[^/@]+)@.*", r"\1", u) for u in urls  # git+https://...@tag
                if "{" not in u and not re.match(r"https?://(localhost|127\.)", u)}
        with cf.ThreadPoolExecutor(16) as pool:
            registry = pool.map(lambda kv: (kv[0], *registry_check(*kv[1])), packages.items())
            answers = pool.map(bad_link, sorted(urls))
            checked = 0
            for slug, err, latest, warning in registry:
                checked += err is None and warning is None
                if err:
                    errors.append(f"{slug}: {err}")
                elif warning:
                    warnings.append(f"{slug}: {warning}")
                elif latest and packages[slug][1] not in (latest, "none"):
                    print(f"note: {slug} lists {packages[slug][1]}, newest is {latest}")
            print(f"{checked} of {len(packages)} packages and versions found in their registry")
            refused = []
            for url, err, blocked, warning in answers:
                if err:
                    errors.append(err)
                if warning:
                    warnings.append(warning)
                if blocked:
                    refused.append(url)
        print(f"{len(urls)} links requested, {len(refused)} refused a script, {len(warnings)} not checked because a server was down or slow")
        for url in refused:
            print("  refused:", url)
    return finish(errors, warnings)


if __name__ == "__main__":
    sys.exit(main())
