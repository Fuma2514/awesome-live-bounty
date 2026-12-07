# Contributing

Thanks for keeping this list alive. It stays useful only if every row is
true, dated, and sourced.

## Adding or updating a program

1. Edit `data/programs.json` first — it is the source of truth.
2. Mirror the same change in `data/programs.csv` and the README table.
3. Run the validator before opening a PR:

   ```bash
   python3 scripts/validate.py
   ```

## Rules

- **Source required.** Link the official program page (or platform listing)
  in your PR description. Aggregator sites and tweets alone are not enough.
- **Fresh date.** Set `verified_at` to the day you actually checked.
- **Pays money only.** No swag-only or points-only programs.
- **State the friction.** Submit fees, KYC, reputation minimums,
  apply-to-join, ID checks — if a hunter hits a wall, it goes in the row.
- **Dead programs get removed or flagged**, never silently left as `live`.
  Use `status: "recheck"` when signals conflict, and explain in `notes`.
- **Max payout** is the advertised ceiling in USD. If the program advertises
  another currency, say so in `notes`.

## What gets rejected

- Programs with no public scope or rules of engagement
- "Bounties" that require a deposit to submit
- Rows copied from other lists without re-verification
