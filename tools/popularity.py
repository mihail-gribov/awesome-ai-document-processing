#!/usr/bin/env python3
"""Collect popularity of the list's rows and render it into README.

collect  - snapshot stars / downloads / last update of every linked row into a
           history file (one line per row per day), kept outside the working tree.
render   - rewrite the Popularity cells (current value plus change over ~30 days once
           history is long enough) and write data/popularity.jsonl and data/list.json.
traffic  - append this repository's GitHub traffic (owner token needed) to a file
           outside the repository.
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(os.environ.get("LIST_ROOT") or Path(__file__).resolve().parent.parent)
README = ROOT / "README.md"
REPO_HISTORY = ROOT / "data" / "popularity.jsonl"
LIST_JSON = ROOT / "data" / "list.json"
REPO = "mihail-gribov/awesome-ai-document-processing"

ROW = re.compile(r"^\| \[(?P<name>[^\]]+)\]\((?P<url>https://[^)]+)\)")
# a tool listed a second time without a link: "| GLiNER (see Document extraction) |"
SEE = re.compile(r"^\| (?P<name>[^|\[]+?) \(see [^)|]+\)")
CELL = re.compile(r"^(<?[\d.]+[kM]?) (★|↓/mo)(?: \([+−-]?\d+%\))?$")
GH = re.compile(r"https://github\.com/([^/]+/[^/#?]+)")
HF = re.compile(r"https://huggingface\.co/((?:datasets/)?[^/]+/[^/#?]+)")


def gh_api(path):
    r = subprocess.run(["gh", "api", path], capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 else None


def hf_api(path):
    try:
        with urllib.request.urlopen(f"https://huggingface.co/api/{path}", timeout=30) as f:
            return json.load(f)
    except Exception:
        return None


def measure(url):
    """Return (kind, value, updated) for a GitHub repo or HF model/dataset link."""
    if m := GH.match(url):
        d = gh_api(f"repos/{m.group(1)}")
        if d:
            return "stars", d["stargazers_count"], (d.get("pushed_at") or "")[:10]
    elif m := HF.match(url):
        p = m.group(1)
        d = hf_api(p if p.startswith("datasets/") else f"models/{p}")
        if d:
            return "downloads", d.get("downloads") or 0, (d.get("lastModified") or "")[:10]
    return None


def rows():
    """Yield (section, name, url, line) for table rows that link a tool."""
    section = ""
    for line in README.read_text().split("\n"):
        if line.startswith("## ") or line.startswith("### "):
            section = line.lstrip("# ").strip()
        if m := ROW.match(line):
            yield section, m.group("name"), m.group("url"), line


def load_history(path):
    path = Path(path)
    if not path.exists():
        return []
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]


def collect(args):
    today = dt.date.today().isoformat()
    history = Path(args.history)
    hist = load_history(history)
    done = {(h["date"], h["url"]) for h in hist}
    items, new = [], []
    for section, name, url, line in rows():
        links = re.findall(r"\]\((https://[^)]+)\)", line.split("|")[1])
        parts = [measure(u) for u in links]
        got = parts[0]
        if got and len(parts) > 1 and all(x and x[0] == got[0] == "downloads" for x in parts):
            # a row naming several models of one family: sum their downloads
            got = ("downloads", sum(x[1] for x in parts), max(x[2] for x in parts))
        item = {"section": section, "name": name, "url": url}
        if got:
            kind, value, updated = got
            item.update(kind=kind, value=value, updated=updated)
            if (today, url) not in done:
                new.append({"date": today, "url": url, "kind": kind, "value": value, "updated": updated})
                done.add((today, url))
        items.append(item)
    history.parent.mkdir(parents=True, exist_ok=True)
    with history.open("a") as f:
        for h in new:
            f.write(json.dumps(h, ensure_ascii=False) + "\n")
    (history.parent / "list-latest.json").write_text(
        json.dumps({"date": today, "items": items}, ensure_ascii=False, indent=1) + "\n")
    print(f"collect {today}: {len(items)} rows, {len(new)} new snapshots")


def fmt(kind, n):
    if kind == "stars":
        return (f"{n / 1000:.1f}k" if n < 1000 else f"{round(n / 1000)}k") + " ★"
    if n >= 9e5:
        s = f"{n / 1e6:.1f}M"
    elif n >= 1e4:
        s = f"{round(n / 1e3)}k"
    elif n >= 100:
        s = f"{n / 1e3:.1f}k"
    else:
        s = "<0.1k"
    return s + " ↓/mo"


def change(series, today):
    """Percent change against the snapshot closest to 30 days ago (25-35 days back)."""
    if not series:
        return None
    last_d, last_v = series[-1]
    target = today - dt.timedelta(days=30)
    old = [(abs((d - target).days), v) for d, v in series if 25 <= (today - d).days <= 35]
    if not old:
        return None
    base = min(old)[1]
    if not base:
        return None
    return round(100 * (last_v - base) / base)


def render(args):
    today = dt.date.today()
    history = Path(args.history)
    hist = load_history(history)
    by_url = {}
    for h in hist:
        by_url.setdefault(h["url"], []).append((dt.date.fromisoformat(h["date"]), h["value"], h["kind"]))
    url_of = {name: url for _, name, url, _ in rows()}
    out, changes = [], 0
    for line in README.read_text().split("\n"):
        m = ROW.match(line)
        see = SEE.match(line)
        url = m.group("url") if m else url_of.get(see.group("name")) if see else None
        cells = line.split("|")
        if url in by_url and len(cells) > 3 and CELL.match(cells[-2].strip()):
            s = sorted(by_url[url])
            kind = s[-1][2]
            cell = fmt(kind, s[-1][1])
            pct = change([(d, v) for d, v, _ in s], today)
            if pct is not None:
                changes += 1
                cell += f" ({pct:+d}%)".replace("-", "−")
            cells[-2] = f" {cell} "
            line = "|".join(cells)
        out.append(line)
    text = "\n".join(out)
    note = "; the change in brackets is against about 30 days earlier" if changes else ""
    text = re.sub(r"Stars and downloads are a snapshot of \d{4}-\d{2}-\d{2}[^\n]*",
                  f"Stars and downloads are a snapshot of {today.isoformat()}{note}.", text)
    README.write_text(text)
    REPO_HISTORY.parent.mkdir(exist_ok=True)
    REPO_HISTORY.write_text(history.read_text() if history.exists() else "")
    latest = history.parent / "list-latest.json"
    if latest.exists():
        LIST_JSON.write_text(latest.read_text())
    print("render done")


def traffic(args):
    today = dt.date.today().isoformat()
    rec = {"date": today}
    for k in ("views", "clones"):
        d = gh_api(f"repos/{REPO}/traffic/{k}")
        if d:
            rec[k] = {"count": d["count"], "uniques": d["uniques"], "days": d.get(k, [])}
    rec["referrers"] = gh_api(f"repos/{REPO}/traffic/popular/referrers") or []
    rec["paths"] = gh_api(f"repos/{REPO}/traffic/popular/paths") or []
    meta = gh_api(f"repos/{REPO}") or {}
    rec["stars"], rec["forks"] = meta.get("stargazers_count"), meta.get("forks_count")
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and any(json.loads(x).get("date") == today for x in out.read_text().splitlines() if x.strip()):
        print(f"traffic {today}: already recorded")
        return
    with out.open("a") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"traffic {today}: views {rec.get('views', {}).get('count')}, stars {rec['stars']}")


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, fn in (("collect", collect), ("render", render)):
        c = sub.add_parser(name)
        c.add_argument("--history", required=True)
        c.set_defaults(fn=fn)
    t = sub.add_parser("traffic")
    t.add_argument("--out", required=True)
    t.set_defaults(fn=traffic)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
