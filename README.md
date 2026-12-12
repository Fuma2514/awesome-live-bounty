# Awesome Live Bounty

![Status: curated snapshot](https://img.shields.io/badge/status-curated%20snapshot-blue)
![Verified: 2026-12-08](https://img.shields.io/badge/verified-2026--12--08-green)
![License: MIT](https://img.shields.io/badge/license-MIT-lightgrey)
![Data: JSON + CSV](https://img.shields.io/badge/data-JSON%20%2B%20CSV-orange)

> Most bug bounty lists are graveyards: hundreds of programs, half of them
> dead, paused, swag-only, or gated behind fees and reputation walls.
> This list is the opposite — **small, dated, and honest about friction.**

Every program below was checked on **2026-12-08** and met three rules:

1. **Live** (or with a confirmed launch date) at verification time.
2. **Pays money** — no swag-only, no points-only.
3. **Submit friction stated up front** — fees, KYC, reputation gates, and
   apply-to-join walls are called out before you burn a weekend.

> ⚠️ **Re-check before you hunt.** Payouts, scope, and status change without
> notice. "Max payout" is the advertised ceiling, not a typical reward.
> Links point to the hosting platform — search the program name there for
> the official, current program page.

## Contents

- [Programs](#programs)
- [How to read this list](#how-to-read-this-list)
- [Picking a target](#picking-a-target)
- [Data files](#data-files)
- [Contributing](#contributing)
- [License](#license)

## Programs

Snapshot verified **2026-12-08**, sorted by advertised max payout.

| Program | Platform | Category | Max payout | Status | Submit friction | Verified |
| --- | --- | --- | --- | --- | --- | --- |
| USDT0 | Immunefi | Web3 / Stablecoin infra | $6,000,000 | live | Free to submit; KYC required before payout; PoC required | 2026-12-08 |
| Chainlink | Immunefi | Web3 / Oracle infra | $3,000,000 | live | Free to submit; KYC required before payout; PoC required | 2026-12-08 |
| Safe Foundation | Self-hosted (email) | Web3 / Smart account | $1,000,000 | live | Refundable bond: lock 1337 SAFE for 30 days per submission, then plain-text email, no attachments | 2026-12-08 |
| Scroll | Sherlock | Web3 / L2 | $250,000 | live | Sherlock deposit: most programs ask 250 USDC per report (default, refund rules apply); no KYC to submit, program may require it before payout | 2026-12-08 |
| Moonwell | Sherlock | Web3 / Lending | $250,000 | live | Sherlock deposit: most programs ask 250 USDC per report (default, refund rules apply); no KYC to submit, program may require it before payout | 2026-12-08 |
| Satlayer | Sherlock | Web3 / Restaking | $200,000 | live | Sherlock deposit: most programs ask 250 USDC per report (default, refund rules apply); no KYC to submit, program may require it before payout | 2026-12-08 |
| Puffer | Sherlock | Web3 / Liquid restaking | $100,000 | live | Sherlock deposit: most programs ask 250 USDC per report (default, refund rules apply); no KYC to submit, program may require it before payout | 2026-12-08 |
| Microsoft Identity | Microsoft (self-hosted) | Web2 / Identity | $100,000 | live | Free to submit via MSRC portal; testing may require your own tenant setup | 2026-12-08 |
| Intmax V3 | Immunefi | Web3 / L2 payments | $21,000 | live | Free to submit; KYC not required; PoC required | 2026-12-08 |
| NVIDIA TensorRT-LLM | Intigriti | AI / Inference | $10,000 | closed | Closed: no longer listed as a public program (closed 2026-12-01); do not hunt | 2026-12-08 |
| Spark / Lightspark | Intigriti | Web3 / Bitcoin L2 | $5,000 | live | Free to submit with Intigriti account; ID check required before payout | 2026-12-08 |
| GRW Trading | YesWeHack | Web2 / Fintech | $3,000 | live | Free to submit with YesWeHack account; self-register, required user-agent; B2B storefront flows may need business KYC | 2026-12-08 |

Platforms: [Immunefi](https://immunefi.com) ·
[Sherlock](https://audits.sherlock.xyz) ·
[Intigriti](https://www.intigriti.com) ·
[YesWeHack](https://yeswehack.com) ·
[Safe](https://docs.safefoundation.org/security/bug-bounty) ·
[Microsoft Bounty Programs](https://www.microsoft.com/en-us/msrc/bounty-programs)

## How to read this list

- **Status `live`** — accepting reports at verification time.
- **Status `launching`** — launch date confirmed; fresh programs reward
  speed because duplicate pressure is lowest early.
- **Status `paused` / `closed`** — not accepting reports at last check
  (NVIDIA TensorRT-LLM closed 2026-12-01, no longer a public program).
  Kept on the list, clearly flagged, instead of silently dropped or
  silently trusted.
- **Submit friction** is the part other lists hide. A $1M program you cannot
  submit to is worth less than a $5K program you can. Paid submit fees,
  reputation minimums, and KYC-before-you-can-even-report are deal-breakers
  for many hunters — they belong in the table, not in a surprise email.

## Picking a target

- **Biggest ceiling:** USDT0 ($6M) and Chainlink ($3M) — expect elite
  competition and strict severity grading.
- **Seven figures, new gate:** Safe Foundation relaunched with a refundable
  1337 SAFE bond locked 30 days per submission — no longer a plain free
  email path. Bond first, then email, or the report is dropped.
- **Speed play:** Intmax V3 is live until 2026-12-20 23:00 UTC, $21,000
  pool, no KYC — deadline is the whole game.
- **Deposit-gated:** Scroll, Moonwell, Satlayer, and Puffer are on Sherlock
  (migrated 2026-12-03), where most programs ask a 250 USDC deposit per
  report. Scroll's ceiling is now $250,000, not the old $1M Immunefi listing.
- **Smaller, quieter pools:** Spark / Lightspark and GRW Trading — less
  duplicate pressure, realistic first payouts. Note Spark's Immunefi listing
  was paused; the live path was Intigriti. Platform choice matters.

## Data files

The table above is generated from structured data, so you can build on it:

- [`data/programs.json`](data/programs.json) — full records with notes
- [`data/programs.csv`](data/programs.csv) — same data, spreadsheet-ready
- [`scripts/validate.py`](scripts/validate.py) — stdlib-only validator:
  checks schema, JSON/CSV parity, README consistency, and URL format

```bash
python3 scripts/validate.py
```

## Contributing

Program launched, paused, or changed its payout? PRs welcome — see
[CONTRIBUTING.md](CONTRIBUTING.md). Every change needs a source link and a
fresh `verified_at` date. No source, no merge.

## License

[MIT](LICENSE). Program names and trademarks belong to their owners; this
list is independent curation, not endorsement.

## Go further

- **TriageDesk** ($19, coming soon) — the full offline bounty ops desk:
  pipeline, EV scoring, stale flags, follow-up reminders, and SubmitGate
  built in. One HTML file, no account. No similar product found in our
  research. The listing is still a draft and not live yet, so it cannot be
  bought today: https://fuma251.gumroad.com/l/vyndbk — this section will be
  updated once it opens.
- **Sponsor** — if this list saved you time, sponsorship keeps it
  maintained: https://github.com/sponsors/Fuma2514 (visible once GitHub
  Sponsors is active for the account).
