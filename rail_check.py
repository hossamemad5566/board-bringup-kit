#!/usr/bin/env python3
"""Check measured power rails against their limits and write a bring-up report.

Usage: python3 rail_check.py rails.csv [-o report.md]

CSV columns: rail, nominal_v, tol_pct, measured_v, r_to_gnd_ohm, note
Leave measured_v empty for a rail you have not powered yet.
Exit code: 0 all pass, 1 a rail failed, 2 the file could not be read.
"""
import argparse
import csv
import sys

REQUIRED = ("rail", "nominal_v", "tol_pct", "measured_v", "r_to_gnd_ohm")
SHORT_OHM = 5.0  # below this, treat the rail as a possible short


def number(row, key, line):
    text = (row.get(key) or "").strip()
    if not text:
        return None
    try:
        return float(text)
    except ValueError:
        raise ValueError(f"line {line}: {key} is not a number: {text!r}")


def check(row, line):
    name = (row["rail"] or "").strip() or f"line {line}"
    nominal = number(row, "nominal_v", line)
    tol = number(row, "tol_pct", line)
    measured = number(row, "measured_v", line)
    ohms = number(row, "r_to_gnd_ohm", line)
    if nominal is None or tol is None:
        raise ValueError(f"line {line}: {name} needs nominal_v and tol_pct")
    margin = abs(nominal) * tol / 100
    low, high = nominal - margin, nominal + margin
    if measured is not None:
        # tiny allowance so a reading exactly on the limit still passes
        status = "PASS" if low - 1e-9 <= measured <= high + 1e-9 else "FAIL"
    elif ohms is not None and ohms < SHORT_OHM:
        status = "SHORT?"
    else:
        status = "NOT POWERED"
    return dict(name=name, low=low, high=high, measured=measured, ohms=ohms,
                status=status, note=(row.get("note") or "").strip())


def report(results):
    def cell(v, fmt):
        return "-" if v is None else format(v, fmt)
    lines = ["# Power rail report", "",
             "| Rail | Limits (V) | Measured (V) | R to GND (ohm) | Result | Note |",
             "| --- | --- | --- | --- | --- | --- |"]
    for r in results:
        note = r["note"].replace("|", "/")
        lines.append(f"| {r['name']} | {r['low']:.3f} to {r['high']:.3f} | {cell(r['measured'], '.3f')} "
                     f"| {cell(r['ohms'], 'g')} | {r['status']} | {note} |")
    bad = [r["name"] for r in results if r["status"] in ("FAIL", "SHORT?")]
    waiting = [r["name"] for r in results if r["status"] == "NOT POWERED"]
    lines += ["", f"Problems: {', '.join(bad) if bad else 'none'}",
              f"Not powered yet: {', '.join(waiting) if waiting else 'none'}", ""]
    return "\n".join(lines), bool(bad)


def main():
    ap = argparse.ArgumentParser(description="Check measured power rails against their limits.")
    ap.add_argument("csv")
    ap.add_argument("-o", "--output", help="write the Markdown report to this file")
    args = ap.parse_args()
    try:
        with open(args.csv, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
            if missing:
                raise ValueError(f"missing columns: {', '.join(missing)}")
            results = [check(row, reader.line_num) for row in reader]
        if not results:
            raise ValueError("no rails in the file")
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    text, failed = report(results)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text)
    print(text)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
