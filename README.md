# Awesome Live Bounty

![Status: curated snapshot](https://img.shields.io/badge/status-curated%20snapshot-blue)
![Verified: 2026-12-03](https://img.shields.io/badge/verified-2026--12--03-green)
![License: MIT](https://img.shields.io/badge/license-MIT-lightgrey)
![Data: JSON + CSV](https://img.shields.io/badge/data-JSON%20%2B%20CSV-orange)

> Most bug bounty lists are graveyards: hundreds of programs, half of them
> dead, paused, swag-only, or gated behind fees and reputation walls.
> This list is the opposite — **small, dated, and honest about friction.**

Every program below was checked on **2026-12-03** and met three rules:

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

Snapshot verified **2026-12-03**, sorted by advertised max payout.

| Program | Platform | Category | Max payout | Status | Submit friction | Verified |
| --- | --- | --- | --- | --- | --- | --- |
| USDT0 | Immunefi | Web3 / Stablecoin infra | $6,000,000 | live | Free to submit; KYC typically required before payout | 2026-12-03 |
| Chainlink | Immunefi | Web3 / Oracle infra | $3,000,000 | live | Free to submit; KYC typically required before payout | 2026-12-03 |
| Scroll | Immunefi | Web3 / L2 | $1,000,000 | live | Free to submit; KYC typically required before payout | 2026-12-03 |
| Safe Foundation | Self-hosted (email) | Web3 / Smart account | $1,000,000 | live | Free; no KYC, fee, reputation, or apply gate found at verification | 2026-12-03 |
| Moonwell | Immunefi | Web3 / Lending | $250,000 | live | Free to submit; KYC typically required before payout | 2026-12-03 |
| Satlayer | Immunefi | Web3 / Restaking | $200,000 | live | Free to submit; KYC typically required before payout | 2026-12-03 |
| Puffer | Immunefi | Web3 / Liquid restaking | $100,000 | live | Free to submit; KYC typically required before payout | 2026-12-03 |
| Microsoft Identity | Microsoft (self-hosted) | Web2 / Identity | $100,000 | live | Free to submit; testing may require your own tenant setup | 2026-12-03 |
| Intmax V3 | Immunefi | Web3 / L2 payments | $21,000 | launching | No KYC found at verification | 2026-12-03 |
| NVIDIA TensorRT-LLM | Intigriti | AI / Inference | $10,000 | paused | Apply-to-join may apply; ID check before payout | 2026-12-05 |
| Spark / Lightspark | Intigriti | Web3 / Bitcoin L2 | $5,000 | live | Free to submit; ID check required before payout | 2026-12-03 |
| GRW Trading | Intigriti | Web2 / Fintech | $3,000 | live | Some tiers may require business KYC; check before hunting | 2026-12-03 |

Platforms: [Immunefi](https://immunefi.com) ·
[Intigriti](https://www.intigriti.com) ·
[Safe](https://safe.global) ·
[Microsoft Bounty Programs](https://www.microsoft.com/en-us/msrc/bounty)

## How to read this list

- **Status `live`** — accepting reports at verification time.
- **Status `launching`** — launch date confirmed (Intmax V3: 2026-12-07);
  fresh programs reward speed because duplicate pressure is lowest early.
- **Status `paused`** — not accepting reports at last check (NVIDIA
  TensorRT-LLM was reported paused again on 2026-12-05; re-check before
  investing time). Kept on the list, clearly flagged, instead of silently
  dropped or silently trusted.
- **Submit friction** is the part other lists hide. A $1M program you cannot
  submit to is worth less than a $5K program you can. Paid submit fees,
  reputation minimums, and KYC-before-you-can-even-report are deal-breakers
  for many hunters — they belong in the table, not in a surprise email.

## Picking a target

- **Biggest ceiling:** USDT0 ($6M) and Chainlink ($3M) — expect elite
  competition and strict severity grading.
- **Best friction-to-ceiling ratio:** Safe Foundation — seven figures with a
  plain email submit path and no gate found at verification.
- **Speed play:** Intmax V3 launching 2026-12-07 — be ready on day one.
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
