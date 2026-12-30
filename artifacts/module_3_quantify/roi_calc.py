#!/usr/bin/env python3
"""Compute the ROI streams in 07_roi_model.md from an assumptions CSV.

CONFIDENTIALITY: do not commit client financial values. Keep the real inputs in a
private copy OUTSIDE the repository (or a file named *.private.csv, which is
git-ignored) and pass its path:  python -I roi_calc.py /path/to/inputs.csv
The committed roi_assumptions.csv must stay blank.

Behaviour: blank values stay blank and nothing is defaulted. A stream is computed
only if all its inputs are present. Inputs are validated (numeric, ratios in
[0, 1], positive whole-year horizon); invalid input stops the run with a message.
Totals are flagged PARTIAL when a benefit stream is missing.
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
WC_NAME = "W1 working-capital release (one time, not P&L)"
WC = (["AP-14", "AP-15"], lambda p: p["AP-14"] * p["AP-15"])
RATIOS = {"AP-02", "AP-03", "AP-04", "AP-08", "AP-11", "AP-13", "AP-16", "AP-21"}  # must lie in [0, 1]
ANY_SIGN = {"AP-06"}  # margin per unit may be negative
DEFAULT_PATH = Path(__file__).resolve().parent / "roi_assumptions.csv"


def parse_column(rows, col, errors):
    out = {}
    for row in rows:
        raw = (row.get(col) or "").strip()
        if not raw:
            continue
        pid = row["param_id"]
        try:
            out[pid] = float(raw)
        except ValueError:
            errors.append(f"{pid} {col}: '{raw}' is not a number")
    return out


def validate(vals, col, errors):
    for pid, v in vals.items():
        if pid in RATIOS and not 0 <= v <= 1:
            errors.append(f"{pid} {col}: {v} must be between 0 and 1")
        elif pid == "AP-19" and (v < 1 or v != int(v)):
            errors.append(f"{pid} {col}: {v} must be a whole number of years, at least 1")
        elif pid == "AP-20" and v <= -1:
            errors.append(f"{pid} {col}: {v} must be greater than -1")
        elif pid not in RATIOS and pid not in ANY_SIGN and pid not in ("AP-19", "AP-20") and v < 0:
            errors.append(f"{pid} {col}: {v} must not be negative")


def load(path):
    errors = []
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    cols = {c: parse_column(rows, c, errors) for c in ("value", "low", "high")}
    for c, vals in cols.items():
        validate(vals, c, errors)
    p = cols["value"]
    if "AP-02" in p and "AP-03" in p and p["AP-03"] > p["AP-02"]:
        errors.append("AP-03 (reduction) must not exceed AP-02 (baseline unplanned stop share)")
    for pid in set(cols["low"]) & set(cols["high"]):
        if cols["low"][pid] > cols["high"][pid]:
            errors.append(f"{pid}: low is greater than high")
    return p, cols["low"], cols["high"], errors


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
        out["missing"][WC_NAME] = m
    out["net_missing"] = missing(["AP-18", "AP-21"], p)
    out["full_missing"] = missing(["AP-17", "AP-19", "AP-20"], p)
    out["partial"] = bool(set(out["missing"]) - {WC_NAME})
    if out["streams"] and not out["net_missing"]:
        out["net"] = p["AP-21"] * sum(out["streams"].values()) - p["AP-18"]
        if not out["full_missing"]:
            T, r = int(p["AP-19"]), p["AP-20"]
            out["npv"] = -p["AP-17"] + sum(out["net"] / (1 + r) ** t for t in range(1, T + 1))
            out["payback"] = p["AP-17"] / out["net"] if out["net"] > 0 else None
            out["roi"] = (T * out["net"] - p["AP-17"]) / p["AP-17"] if p["AP-17"] else None
    return out


def main(path):
    p, low, high, errors = load(path)
    if errors:
        print("INPUT ERROR: nothing computed.")
        for e in errors:
            print("  - " + e)
        sys.exit(2)
    if not p:
        print("NOT COMPUTABLE: no values entered. Nothing is defaulted.")
        return
    res = compute(p)
    for name, v in res["streams"].items():
        print(f"{name}: {v:,.2f} per year")
    for name, m in res["missing"].items():
        print(f"NOT COMPUTABLE: {name}; missing {', '.join(m)}")
    if res["wc"] is not None:
        print(f"{WC_NAME}: {res['wc']:,.2f} (reported separately; not in NPV or ROI)")
    tag = " (PARTIAL: some benefit streams missing)" if res["partial"] else ""
    if not res["streams"]:
        print("NOT COMPUTABLE: net recurring benefit; no benefit stream has all its inputs")
        return
    if res["net_missing"]:
        print(f"NOT COMPUTABLE: net recurring benefit; missing {', '.join(res['net_missing'])}")
        return
    print(f"Net recurring benefit per year{tag}: {res['net']:,.2f}")
    if res["full_missing"]:
        print(f"NOT COMPUTABLE: NPV, payback, ROI; missing {', '.join(res['full_missing'])}")
    else:
        print(f"NPV of P&L effects{tag}: {res['npv']:,.2f}")
        print("Payback (years): " + (f"{res['payback']:.2f}" if res["payback"] is not None else "n/a (net not positive)"))
        print("Simple ROI: " + (f"{res['roi']:.2f}" if res["roi"] is not None else "n/a (one-time cost is zero)"))
    swings = []
    for pid in sorted(set(low) & set(high) & set(p)):
        r = {}
        for label, v in (("low", low[pid]), ("high", high[pid])):
            r[label] = compute({**p, pid: v})
        nets = [r[k].get("net") for k in ("low", "high")]
        if None not in nets:
            npvs = [r[k].get("npv") for k in ("low", "high")]
            swings.append((abs(nets[1] - nets[0]), pid, nets, npvs))
    if swings:
        print("One-way sensitivity (largest swing in net recurring benefit first):")
        for sw, pid, nets, npvs in sorted(swings, reverse=True):
            npv_txt = f" | NPV low {npvs[0]:,.2f} high {npvs[1]:,.2f}" if None not in npvs else ""
            print(f"  {pid}: net low {nets[0]:,.2f} high {nets[1]:,.2f} | swing {sw:,.2f}{npv_txt}")
    else:
        print("Sensitivity: no entered input has both low and high values.")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PATH)
