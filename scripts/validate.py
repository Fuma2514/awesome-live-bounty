#!/usr/bin/env python3
"""Validate Awesome Live Bounty data and README consistency.

Stdlib only, offline: checks schema, JSON/CSV parity, README table
consistency, and URL *format* (it does not fetch URLs — liveness is a
human re-verification job, see CONTRIBUTING.md).

Usage: python3 scripts/validate.py
Exit code 0 = all checks passed.
"""

import csv
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["name", "platform", "category", "max_payout_usd", "status",
            "submit_friction", "verified_at", "url", "notes"]
STATUSES = {"live", "launching", "recheck", "paused", "closed"}
errors = []


def check(cond, msg):
    if not cond:
        errors.append(msg)


def main():
    data = json.loads((ROOT / "data/programs.json").read_text())
    programs = data.get("programs", [])
    check(len(programs) >= 1, "programs list is empty")

    names = [p.get("name") for p in programs]
    check(len(names) == len(set(names)), "duplicate program names")

    payouts = []
    for p in programs:
        label = p.get("name", "<unnamed>")
        for field in REQUIRED:
            check(field in p and p[field] not in ("", None),
                  f"{label}: missing/empty field {field}")
        check(p.get("status") in STATUSES,
              f"{label}: invalid status {p.get('status')!r}")
        check(isinstance(p.get("max_payout_usd"), int)
              and p["max_payout_usd"] > 0,
              f"{label}: max_payout_usd must be a positive int")
        payouts.append(p.get("max_payout_usd", 0))
        try:
            date.fromisoformat(p["verified_at"])
        except (ValueError, KeyError, TypeError):
            check(False, f"{label}: verified_at not ISO date")
        u = urlparse(p.get("url", ""))
        check(u.scheme == "https" and "." in u.netloc,
              f"{label}: url not a valid https URL: {p.get('url')!r}")
    check(payouts == sorted(payouts, reverse=True),
          "programs not sorted by max_payout_usd descending")

    # CSV parity with JSON
    with open(ROOT / "data/programs.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    check(len(rows) == len(programs),
          f"CSV rows {len(rows)} != JSON programs {len(programs)}")
    for row, p in zip(rows, programs):
        for field in REQUIRED:
            check(str(row[field]) == str(p[field]),
                  f"CSV/JSON mismatch {p['name']}.{field}: "
                  f"{row[field]!r} != {p[field]!r}")

    # README consistency: every program row present with payout + date
    readme = (ROOT / "README.md").read_text()
    for p in programs:
        check(f"| {p['name']} |" in readme,
              f"README missing table row for {p['name']}")
        check(f"${p['max_payout_usd']:,}" in readme,
              f"README missing payout ${p['max_payout_usd']:,} "
              f"for {p['name']}")
        check(p["verified_at"] in readme,
              f"README missing verified date for {p['name']}")

    # Every URL in README must be well-formed https (format only, offline)
    for url in re.findall(r"https?://[^\s)\"']+", readme):
        u = urlparse(url.rstrip(".,"))
        check(u.scheme == "https" and "." in u.netloc,
              f"README malformed/non-https URL: {url}")

    if errors:
        print(f"FAIL ({len(errors)} problem(s)):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: {len(programs)} programs, JSON/CSV/README consistent, "
          f"all URLs well-formed https.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
