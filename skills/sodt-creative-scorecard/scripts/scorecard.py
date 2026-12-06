#!/usr/bin/env python3
"""Creative Concept Scorecard: compute every figure the report shows.

Reads a tagged one-row-per-ad CSV (and optionally daily frequency rows) and writes
scorecard.json. No third-party packages needed.

  python3 scorecard.py --ads ads_tagged.csv [--daily daily_frequency.csv] \
      --business "Name" --model appointments --result-label "Booked appointments" \
      --start 2026-05-01 --end 2026-10-31 [--platform-spend 123456.78] [--min-results 5] \
      --out scorecard.json
"""
import argparse
import csv
import json
import sys
from collections import OrderedDict

REQUIRED = ["ad_id", "ad_name", "spend", "impressions", "results",
            "concept", "format", "copy_angle", "sub_category"]
PLAYERS = OrderedDict([
    ("Customer Reviews", ("review", "testimonial")),
    ("UGC", ("ugc", "creator", "customer on camera")),
    ("Product Shots", ("product",)),
    ("Informing", ("inform", "demo", "experience", "educat", "founder", "explain")),
])
VALUE_MODELS = {"ecommerce", "nonprofit", "lead_gen", "other", "local", "saas"}

errors, warns = [], []


def num(v):
    if v is None:
        return None
    s = str(v).strip().replace(",", "").replace("$", "")
    if s in ("", "-", "--", "nan", "None", "null"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def r2(v):
    return None if v is None else round(v, 2)


def r4(v):
    return None if v is None else round(v, 4)


def div(a, b):
    return a / b if (a is not None and b) else None


def player_of(text):
    t = (text or "").lower()
    for p, keys in PLAYERS.items():
        if t.startswith(p.lower()) or any(k in t for k in keys):
            return p
    return None


def load_ads(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        errors.append("ads file has no rows")
        return []
    cols = {c.strip() for c in rows[0].keys() if c}
    missing = [c for c in REQUIRED if c not in cols]
    if missing:
        errors.append("ads file is missing columns: " + ", ".join(missing))
        return []
    out = []
    for r in rows:
        r = {k.strip(): (v.strip() if isinstance(v, str) else v) for k, v in r.items() if k}
        for k in ("spend", "impressions", "results", "link_clicks", "landing_page_views", "result_value"):
            r[k] = num(r.get(k))
        r["spend"] = r["spend"] or 0.0
        r["impressions"] = r["impressions"] or 0.0
        r["results"] = r["results"] or 0.0
        r["lane"] = (r.get("lane") or "primary").lower()
        for k in ("concept", "blend", "format", "copy_angle", "sub_category", "market", "tier", "concept_detail"):
            r[k] = (r.get(k) or "").strip()
        r["concept_key"] = ("Blend: " + r["blend"]) if r["blend"] else r["concept"]
        out.append(r)
    return out


def agg(group, key, rows, base, has_lpv, has_clicks, has_value, min_results):
    s = sum(r["spend"] for r in rows)
    imp = sum(r["impressions"] for r in rows)
    res = sum(r["results"] for r in rows)
    clk = sum((r.get("link_clicks") or 0) for r in rows)
    lpv = sum((r.get("landing_page_views") or 0) for r in rows)
    val = sum((r.get("result_value") or 0) for r in rows)
    cpr = div(s, res)
    base_cpr = div(base["spend"], base["results"]) if base else None
    o = OrderedDict(
        group=group, key=key, ads=len(rows), spend=r2(s),
        spend_share=r4(div(s, base["spend"])) if base else None,
        results=round(res, 2) if res % 1 else int(res),
        result_share=r4(div(res, base["results"])) if base else None,
        cpr=r2(cpr),
        cpr_vs_avg=r4(cpr / base_cpr - 1) if (cpr and base_cpr) else None,
        cpm=r2(div(s, imp) * 1000) if imp else None,
        ctr=r4(div(clk, imp)) if (has_clicks and imp) else None,
        lp_cvr=r4(div(res, lpv)) if (has_lpv and lpv) else None,
        thin=res < min_results,
    )
    if has_value:
        o["value"] = r2(val)
        o["roas"] = r2(div(val, s))
        o["avg_value"] = r2(div(val, res))
    return o


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ads", required=True)
    ap.add_argument("--daily")
    ap.add_argument("--business", required=True)
    ap.add_argument("--model", default="other")
    ap.add_argument("--result-label", default="Results")
    ap.add_argument("--currency", default="USD")
    ap.add_argument("--start", required=True)
    ap.add_argument("--end", required=True)
    ap.add_argument("--platform-spend", type=float)
    ap.add_argument("--min-results", type=float, default=5)
    ap.add_argument("--out", default="scorecard.json")
    a = ap.parse_args()

    ads = load_ads(a.ads)
    if errors:
        for e in errors:
            print("ERROR:", e)
        sys.exit(1)

    prim = [r for r in ads if r["lane"] == "primary" and r["spend"] > 0]
    other = [r for r in ads if r["lane"] != "primary" and r["spend"] > 0]
    if not prim:
        print("ERROR: no primary-lane ads with spend")
        sys.exit(1)

    has_lpv = any(r.get("landing_page_views") for r in prim)
    has_clicks = any(r.get("link_clicks") for r in prim)
    has_value = any(r.get("result_value") for r in prim)
    has_market = any(r["market"] for r in prim)
    has_tier = any(r["tier"] for r in prim)
    mr = a.min_results

    # --- checks
    total_spend = sum(r["spend"] for r in prim)
    untagged = [r for r in prim if not r["concept"] or r["concept"].lower() in ("unclassified", "unknown", "?")
                or not r["format"] or not r["copy_angle"] or not r["sub_category"]]
    untagged_spend = sum(r["spend"] for r in untagged)
    if untagged:
        errors.append(f"{len(untagged)} primary ads ({untagged_spend / total_spend:.1%} of spend) are missing a tag: "
                      + ", ".join(r["ad_id"] for r in untagged[:10]))
    unknown_players = sorted({r["concept"] for r in prim if r["concept"] and not player_of(r["concept"])})
    if unknown_players:
        warns.append("concepts that don't map to a Position Player: " + ", ".join(unknown_players))
    all_spend = sum(r["spend"] for r in ads)
    if a.platform_spend:
        gap = abs(all_spend - a.platform_spend) / a.platform_spend
        if gap > 0.01:
            errors.append(f"rows sum to {all_spend:,.2f} but the platform total is {a.platform_spend:,.2f} ({gap:.1%} apart)")
    ids = [r["ad_id"] for r in ads]
    if len(ids) != len(set(ids)):
        errors.append("duplicate ad_id rows: the file should have one row per ad for the whole window")
    if errors:
        for e in errors:
            print("ERROR:", e)
        sys.exit(1)

    base = {"spend": total_spend, "results": sum(r["results"] for r in prim)}
    A = lambda g, k, rs, b=base: agg(g, k, rs, b, has_lpv, has_clicks, has_value, mr)

    def by(rows, f):
        m = OrderedDict()
        for r in rows:
            m.setdefault(f(r), []).append(r)
        return m

    def groups(name, rows, f):
        out = [A(name, k, v) for k, v in by(rows, f).items() if k]
        return sorted(out, key=lambda x: -x["spend"])

    totals = A("total", "Primary", prim)
    rollups = OrderedDict()
    rollups["concept"] = groups("concept", prim, lambda r: r["concept_key"])
    for row in rollups["concept"]:
        row["is_blend"] = row["key"].startswith("Blend: ")
    rollups["format"] = groups("format", prim, lambda r: r["format"])
    rollups["copy_angle"] = groups("copy_angle", prim, lambda r: r["copy_angle"])
    rollups["sub_category"] = groups("sub_category", prim, lambda r: r["sub_category"])
    rollups["concept_format"] = groups("concept_format", prim, lambda r: r["concept_key"] + " · " + r["format"])
    if has_tier:
        rollups["tier_format"] = groups("tier_format", prim, lambda r: (r["tier"] or "—") + " · " + r["format"])
    head_to_head = []
    if has_market:
        rollups["market"] = groups("market", prim, lambda r: r["market"])
        mk = by([r for r in prim if r["market"]], lambda r: r["market"])
        for m, rs in mk.items():
            fm = by(rs, lambda r: r["format"])
            if len(fm) < 2:
                continue
            fmts = [A("market_format", f, v) for f, v in fm.items()]
            mrow = next(x for x in rollups["market"] if x["key"] == m)
            head_to_head.append({"market": m, "market_cpr": mrow["cpr"], "formats": sorted(fmts, key=lambda x: (x["cpr"] is None, x["cpr"] or 0))})
        head_to_head.sort(key=lambda x: (x["market_cpr"] is None, x["market_cpr"] or 0))

    # --- ad table
    avg_cpr = totals["cpr"]
    ad_rows = []
    for r in sorted(prim, key=lambda r: -r["spend"]):
        o = A("ad", r["ad_id"], [r])
        o.update(ad_id=r["ad_id"], ad_name=r["ad_name"], concept=r["concept_key"], concept_detail=r["concept_detail"],
                 format=r["format"], copy_angle=r["copy_angle"], sub_category=r["sub_category"],
                 market=r["market"], tier=r["tier"], status=r.get("status") or "", link=r.get("link") or "",
                 campaign=r.get("campaign") or "", adset=r.get("adset") or "")
        ad_rows.append(o)

    # --- position player coverage (blends count toward each player they contain)
    coverage = []
    for p in PLAYERS:
        rs = [r for r in prim if player_of(r["concept"]) == p
              or (r["blend"] and any(player_of(part) == p for part in r["blend"].split("+")))]
        sp = sum(r["spend"] for r in rs)
        share = sp / total_spend
        status = "Missing" if not rs else ("Thin" if (share < 0.10 or len(rs) < 3) else "Present")
        coverage.append({"player": p, "ads": len(rs), "spend_share": r4(share), "status": status,
                         "results": sum(r["results"] for r in rs),
                         "cpr": r2(div(sp, sum(r["results"] for r in rs)))})

    # --- frequency
    frequency = None
    if a.daily:
        with open(a.daily, newline="", encoding="utf-8-sig") as f:
            drows = list(csv.DictReader(f))
        for d in drows:
            d["frequency"] = num(d.get("frequency"))
            d["spend"] = num(d.get("spend"))
            d["level"] = (d.get("level") or "").strip()
        dates = sorted({d["date"] for d in drows if d.get("date")})
        acct = {d["date"]: d["frequency"] for d in drows if d["level"].lower() == "account"}
        adsets = OrderedDict()
        for d in drows:
            if d["level"].lower().startswith("ad set") or d["level"].lower() == "adset":
                e = adsets.setdefault(d["id"], {"id": d["id"], "name": d.get("name") or d["id"], "days": {}, "spend_7d": 0.0})
                e["days"][d["date"]] = d["frequency"]
                e["spend_7d"] += d["spend"] or 0
        last = dates[-1] if dates else None
        grid = []
        for e in adsets.values():
            e["spend_7d"] = r2(e["spend_7d"])
            e["latest"] = e["days"].get(last)
            e["days_over_2"] = sum(1 for v in e["days"].values() if v is not None and v >= 2)
            grid.append(e)
        grid.sort(key=lambda e: -(e["latest"] or 0))
        latest_vals = [e["latest"] for e in grid if e["latest"] is not None]
        frequency = {
            "dates": dates, "latest_date": last,
            "account": [{"date": d, "frequency": r2(acct.get(d))} for d in dates],
            "account_latest": r2(acct.get(last)) if last else None,
            "adsets": grid,
            "adsets_over_2_latest": sum(1 for v in latest_vals if v >= 2),
            "adset_max_latest": r2(max(latest_vals)) if latest_vals else None,
            "adset_median_latest": r2(sorted(latest_vals)[len(latest_vals) // 2]) if latest_vals else None,
        }
        if not acct:
            warns.append("daily file has no Account rows: the account frequency tile will be empty")

    # --- findings candidates (all computed, for the narrative)
    readable = lambda rs: [x for x in rs if not x["thin"] and x["cpr"] is not None]
    def best(rs):
        rr = readable(rs)
        return min(rr, key=lambda x: x["cpr"]) if rr else None
    def worst(rs):
        rr = readable(rs)
        return max(rr, key=lambda x: x["cpr"]) if rr else None
    fmts = rollups["format"]
    lead_fmt = fmts[0] if fmts else None
    fmt_vs_lead = []
    if lead_fmt and lead_fmt["cpr"]:
        for f in fmts[1:]:
            if f["cpr"]:
                fmt_vs_lead.append({"format": f["key"], "vs": lead_fmt["key"], "gap": r4(f["cpr"] / lead_fmt["cpr"] - 1), "thin": f["thin"]})
    top3 = ad_rows[:3]
    findings = OrderedDict(
        account_cpr=avg_cpr,
        best_concept=best(rollups["concept"]), worst_concept=worst(rollups["concept"]),
        best_format=best(fmts), worst_format=worst(fmts),
        biggest_format=lead_fmt["key"] if lead_fmt else None,
        format_gaps_vs_biggest=fmt_vs_lead,
        best_copy_angle=best(rollups["copy_angle"]), worst_copy_angle=worst(rollups["copy_angle"]),
        best_ad_with_real_volume=best(ad_rows), worst_ad_with_real_volume=worst(ad_rows),
        top3_spend_share=r4(sum(x["spend"] for x in top3) / total_spend),
        top3_result_share=r4(div(sum(x["results"] for x in top3), base["results"])),
        top3_ads=[x["ad_name"] for x in top3],
        overspending_concepts=[x["key"] for x in rollups["concept"]
                               if x["spend_share"] and x["result_share"] is not None and x["result_share"] < x["spend_share"] * 0.8],
        overdelivering_concepts=[x["key"] for x in rollups["concept"]
                                 if x["spend_share"] and x["result_share"] is not None and x["result_share"] > x["spend_share"] * 1.2],
        missing_or_thin_players=[c["player"] + " (" + c["status"] + ")" for c in coverage if c["status"] != "Present"],
        thin_share_of_spend=r4(sum(x["spend"] for x in ad_rows if x["thin"]) / total_spend),
    )
    if frequency:
        findings["account_frequency_latest"] = frequency["account_latest"]
        findings["adsets_over_2_latest"] = frequency["adsets_over_2_latest"]

    other_lanes = []
    for camp, rs in by(other, lambda r: r.get("campaign") or r["lane"]).items():
        o = agg("other", camp, rs, None, has_lpv, has_clicks, has_value, mr)
        other_lanes.append(o)

    out = OrderedDict(
        meta=OrderedDict(business=a.business, model=a.model, result_label=a.result_label, currency=a.currency,
                         start=a.start, end=a.end, min_results=mr, has_value=has_value, has_lpv=has_lpv,
                         has_clicks=has_clicks, has_market=has_market, has_tier=has_tier,
                         ads_in_file=len(ads), primary_ads=len(prim), all_spend=r2(all_spend)),
        totals=totals, rollups=rollups, head_to_head=head_to_head, coverage=coverage,
        frequency=frequency, ads=ad_rows, other_lanes=other_lanes, findings=findings,
    )
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)

    for w in warns:
        print("WARN:", w)
    print(f"OK: {len(prim)} primary ads, spend {total_spend:,.2f}, {base['results']:,.0f} {a.result_label}, "
          f"cost per result {avg_cpr:,.2f}. Wrote {a.out}")


if __name__ == "__main__":
    main()
