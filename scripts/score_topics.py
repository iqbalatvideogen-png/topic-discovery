#!/usr/bin/env python3
"""Score and rank video topic candidates with the topic-discovery rubric.

Input: CSV or JSON with one row per candidate. Required columns:
  title, relevance, demand, saturation, originality, research, story, visual, educational, feasibility
Optional columns: angle, independent_sources (int, used by the news knockout), notes

Scores are integers 1-5 (saturation is already inverted: 5 = little coverage).
Output: a ranked markdown table (stdout or --out), with knockouts listed.

Examples:
  python3 score_topics.py candidates.csv --profile evergreen
  python3 score_topics.py candidates.json --profile shorts --out research/topic-scorecard.md
  python3 score_topics.py --example > candidates.csv
"""
import argparse
import csv
import json
import sys
from pathlib import Path

CRITERIA = ["relevance", "demand", "saturation", "originality", "research",
            "story", "visual", "educational", "feasibility"]
SHORT = ["Rel", "Dem", "Sat", "Orig", "Res", "Story", "Vis", "Edu", "Feas"]

PROFILES = {
    "evergreen": [15, 15, 10, 10, 10, 10, 10, 10, 10],
    "news":      [15, 20, 5, 10, 20, 10, 5, 10, 5],
    "shorts":    [10, 15, 10, 10, 5, 15, 20, 5, 10],
}

EXAMPLE = """title,angle,relevance,demand,saturation,originality,research,story,visual,educational,feasibility,independent_sources
Why bridges sway,Wind makes structures dance: the physics of resonance told through documented case studies,5,4,3,4,5,4,5,5,4,3
How GPS knows where you are,Clocks in orbit and the timing corrections that keep them honest,4,5,2,3,5,3,4,5,4,4
The longest-running lab experiment,Experiments that outlive their scientists,3,3,4,4,4,4,3,3,5,2
A topic with no sources,Rumour about a secret machine,3,4,5,5,1,4,4,2,3,0
"""


def band(total):
    if total >= 75:
        return "strong"
    if total >= 60:
        return "viable"
    return "park"


def load(path):
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    if p.suffix.lower() == ".json":
        data = json.loads(text)
        if isinstance(data, dict):
            data = data.get("candidates", [])
        return data
    return list(csv.DictReader(text.splitlines()))


def to_int(v, field, title):
    try:
        n = int(float(str(v).strip()))
    except (TypeError, ValueError):
        raise SystemExit(f"error: '{title}': field '{field}' must be a number 1-5, got {v!r}")
    if not 1 <= n <= 5:
        raise SystemExit(f"error: '{title}': field '{field}' must be 1-5, got {n}")
    return n


def knockouts(row, scores, profile):
    reasons = []
    if scores["research"] <= 2:
        reasons.append("research availability <= 2")
    if scores["feasibility"] == 1:
        reasons.append("feasibility = 1")
    if profile == "news":
        src = row.get("independent_sources")
        if src not in (None, "") and int(float(src)) < 2:
            reasons.append("news: fewer than 2 independent sources")
    return reasons


def score_rows(rows, profile):
    weights = PROFILES[profile]
    kept, ko = [], []
    for row in rows:
        title = str(row.get("title", "")).strip() or "(untitled)"
        missing = [c for c in CRITERIA if c not in row or str(row[c]).strip() == ""]
        if missing:
            raise SystemExit(f"error: '{title}' is missing: {', '.join(missing)}")
        scores = {c: to_int(row[c], c, title) for c in CRITERIA}
        total = round(sum(w * scores[c] / 5 for w, c in zip(weights, CRITERIA)), 1)
        item = {"title": title, "angle": str(row.get("angle", "")).strip(), "scores": scores, "total": total}
        reasons = knockouts(row, scores, profile)
        if reasons:
            item["knockout"] = "; ".join(reasons)
            ko.append(item)
        else:
            kept.append(item)
    kept.sort(key=lambda x: (-x["total"], -x["scores"]["research"]))
    return kept, ko


def render(kept, ko, profile):
    lines = [f"# Topic scorecard (profile: {profile}, weights {PROFILES[profile]})", "",
             "| # | Working title | Angle | " + " | ".join(SHORT) + " | Total /100 | Band |",
             "|---|---|---|" + "---|" * len(SHORT) + "---|---|"]
    for i, it in enumerate(kept, 1):
        s = " | ".join(str(it["scores"][c]) for c in CRITERIA)
        lines.append(f"| {i} | {it['title']} | {it['angle']} | {s} | {it['total']} | {band(it['total'])} |")
    lines += ["", "## Knocked out", ""]
    if ko:
        lines += ["| Idea | Rule | Total (for reference) |", "|---|---|---|"]
        for it in ko:
            lines.append(f"| {it['title']} | {it['knockout']} | {it['total']} |")
    else:
        lines.append("None.")
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Rank topic candidates with the topic-discovery rubric.")
    ap.add_argument("input", nargs="?", help="CSV or JSON file of candidates")
    ap.add_argument("--profile", choices=sorted(PROFILES), default="evergreen")
    ap.add_argument("--out", help="write markdown here instead of stdout")
    ap.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    ap.add_argument("--example", action="store_true", help="print an example CSV and exit")
    a = ap.parse_args(argv)
    if a.example:
        sys.stdout.write(EXAMPLE)
        return 0
    if not a.input:
        ap.print_help()
        return 0
    kept, ko = score_rows(load(a.input), a.profile)
    out = json.dumps({"profile": a.profile, "ranked": kept, "knocked_out": ko}, indent=2) if a.json \
        else render(kept, ko, a.profile)
    if a.out:
        Path(a.out).write_text(out, encoding="utf-8")
        print(f"wrote {a.out}")
    else:
        sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
