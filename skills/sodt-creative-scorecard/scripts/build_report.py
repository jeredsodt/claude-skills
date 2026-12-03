#!/usr/bin/env python3
"""Render the SODT Digital Creative Concept Scorecard HTML.

  python3 build_report.py --data scorecard.json --narrative narrative.json --out "Creative Concept Scorecard - Name.html"

Checks the narrative before building: every dollar figure and percentage it quotes
should be one the scorecard computed. Unmatched figures are printed so they can be fixed.
"""
import argparse
import json
import os
import re
import sys

BOOKING_URL = "https://calendly.com/sodtdigital/60-minute-consultation"
HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "assets", "report-template.html")
BANNED = ["free audit", "free review", "free account review", "free teardown", "audit", "guarantee"]


def numbers(obj, acc):
    if isinstance(obj, bool):
        return acc
    if isinstance(obj, (int, float)):
        acc.add(float(obj))
    elif isinstance(obj, dict):
        for v in obj.values():
            numbers(v, acc)
    elif isinstance(obj, list):
        for v in obj:
            numbers(v, acc)
    return acc


def text_of(n):
    parts = [n.get("headline", ""), n.get("takeaway", "")]
    for k in ("working", "not_working", "next_round"):
        for it in n.get(k, []) or []:
            parts += [it.get("title", ""), it.get("detail", "")]
    for it in n.get("hypotheses", []) or []:
        parts += [it.get("name", ""), it.get("angle", ""), it.get("gap", "")]
    return "\n".join(parts)


def check(narr, data):
    vals = numbers(data, set())
    txt = text_of(narr)
    problems = []
    for m in re.finditer(r"([-+]?)([$£€]?)(\d[\d,]*(?:\.\d+)?)(x|%)?", txt):
        sign, cur, digits, suffix = m.groups()
        if not cur and not suffix:
            continue
        dec = len(digits.split(".")[1]) if "." in digits else 0
        v = float(digits.replace(",", ""))
        if sign == "-":
            v = -v
        ok = False
        for x in vals:
            if suffix == "%":
                cands = [x * 100]
            else:
                cands = [x]
            for c in cands:
                if round(c, dec) == v or (sign == "" and round(abs(c), dec) == v):
                    ok = True
                    break
            if ok:
                break
        if not ok:
            problems.append(m.group(0))
    low = txt.lower()
    words = [w for w in BANNED if re.search(r"\b" + re.escape(w) + r"\b", low)]
    return problems, words


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--narrative", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--booking-url", default=BOOKING_URL)
    a = ap.parse_args()

    with open(a.data, encoding="utf-8") as f:
        data = json.load(f)
    with open(a.narrative, encoding="utf-8") as f:
        narr = json.load(f)

    problems, words = check(narr, data)
    for p in problems:
        print("UNMATCHED NUMBER:", p, "- not found in scorecard.json; fix or remove it")
    for w in words:
        print("WORDING:", repr(w), "- this product is a scorecard; don't call it an audit, a review, free, or promise results")

    with open(TEMPLATE, encoding="utf-8") as f:
        html = f.read()
    safe = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    html = (html.replace("__DATA__", safe(data))
                .replace("__NARRATIVE__", safe(narr))
                .replace("__BOOKING_URL__", a.booking_url))
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Wrote {a.out}" + (" (fix the flags above and rebuild)" if problems or words else ""))
    sys.exit(0)


if __name__ == "__main__":
    main()
