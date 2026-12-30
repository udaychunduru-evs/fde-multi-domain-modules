#!/usr/bin/env python3
"""Compute the ROI streams in 07_roi_model.md from roi_assumptions.csv.

Reads only roi_assumptions.csv (same folder). Blank values stay blank:
nothing is defaulted. A stream is computed only if all its inputs are present.
Totals are flagged PARTIAL when a benefit stream is missing.
Run: python -I roi_calc.py [path/to/roi_assumptions.csv]
"""
import csv
import sys
from pathlib import Path

STREAMS = {  # name: (inputs, function)
    "B1 output value (P&L, recurring)": (["AP-01", "AP-03", "AP-04", "AP-05", "AP-06"], lambda p: p["AP-01"] * p["AP-03"] * p["AP-04"] * p["AP-05"] * p["AP-06"]),
    "B2 avoided variable cost (P&L, recurring)": (["AP-07", "AP-08", "AP-09"], lambda p: p["AP-07"] * p["AP-08"] * p["AP-09"]),
    "B3 capacity released (P&L, recurring)": (["AP-10", "AP-11", "AP-12", "AP-13"], lambda p: p["AP-10"] * p["AP-11"] * p["AP-12"] * p["AP-13"]),
    "B4 buffer carrying saving (P&L, recurring)": (["AP-14", "AP-15", "AP-16"], lambda p: p["AP-14"] * p["AP-15"] * p["AP-16"]),
}
WC = (["AP-14", "AP-15"], lambda p: p["AP-14"] * p["AP-15"])
DEFAULT_PATH = Path(__file__).resolve().parent / "roi_assumptions.csv"


def load(path):
    params, meta = {}, {}
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            meta[row["param_id"]] = row
            for col in ("value", "low", "high"):
                raw = (row.get(col) or "").strip()
                if raw:
                    params.setdefault(col, {})[row["param_id"]] = float(raw)
    return params.get("value", {}), params.get("low", {}), params.get("high", {}), meta


def missing(need, p):
    return [n for n in need if n not in p]


def compute(p):
    out = {"streams": {}, "missing": {}}
    for name, (need, fn) in STREAMS.items():
        m = missing(need, p)
        if m:
            out["missing"][name] = m
        else:
            out["streams"][name] = fn(p)
    m = missing(WC[0], p)
    out["wc"] = None if m else WC[1](p)
    if m:
        out["missing"]["W1 working-capital release (one time, not P&L)"] = m
    need = ["AP-17", "AP-18", "AP-19", "AP-20", "AP-21"]
    m = missing(need, p)
    out["cost_missing"] = m
    if out["streams"] and not m:
        net = p["AP-21"] * sum(out["streams"].values()) - p["AP-18"]
        out["net"] = net
        T, r = p["AP-19"], p["AP-20"]
        out["npv"] = -p["AP-17"] + sum(net / (1 + r) ** t for t in range(1, int(T) + 1))
        out["payback"] = p["AP-17"] / net if net > 0 else None
        out["roi"] = (T * net - p["AP-17"]) / p["AP-17"] if p["AP-17"] else None
        out["partial"] = bool(out["missing"].keys() - {"W1 working-capital release (one time, not P&L)"})
    return out


def main(path):
    p, low, high, _ = load(path)
    if not p:
        print("NOT COMPUTABLE: roi_assumptions.csv has no values. Nothing is defaulted.")
        return
    res = compute(p)
    for name, v in res["streams"].items():
        print(f"{name}: {v:,.2f} per year")
    for name, m in res["missing"].items():
        print(f"NOT COMPUTABLE: {name}; missing {', '.join(m)}")
    if res["wc"] is not None:
        print(f"W1 working-capital release (one time, not P&L): {res['wc']:,.2f} (reported separately)")
    if "net" not in res:
        print(f"NOT COMPUTABLE: totals; need at least one benefit stream and {', '.join(res['cost_missing']) or 'costs'}")
        return
    tag = " (PARTIAL: some benefit streams missing)" if res["partial"] else ""
    print(f"Net recurring benefit per year{tag}: {res['net']:,.2f}")
    print(f"NPV of P&L effects{tag}: {res['npv']:,.2f}")
    print("Payback (years): " + (f"{res['payback']:.2f}" if res["payback"] else "n/a (net not positive)"))
    print("Simple ROI: " + (f"{res['roi']:.2f}" if res["roi"] is not None else "n/a"))
    swings = []
    for pid in sorted(set(low) & set(high)):
        vals = {}
        for label, v in (("low", low[pid]), ("high", high[pid])):
            q = dict(p)
            q[pid] = v
            r2 = compute(q)
            vals[label] = r2.get("net")
        if None not in vals.values():
            swings.append((abs(vals["high"] - vals["low"]), pid, vals["low"], vals["high"]))
    if swings:
        print("One-way sensitivity on net recurring benefit (largest swing first):")
        for sw, pid, lo, hi in sorted(swings, reverse=True):
            print(f"  {pid}: low {lo:,.2f} | high {hi:,.2f} | swing {sw:,.2f}")
    else:
        print("Sensitivity: no input has both low and high values.")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PATH)
