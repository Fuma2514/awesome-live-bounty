# Research notes (2026-12-05)

Why this repo exists and what it is not. Internal notes; safe to publish.

## What already exists (web search, 2026-12-05)

- `djadmin/awesome-bug-bounty` — ~5,993 stars, ~1,094 forks. A flat,
  alphabetical list of 300+ programs plus write-ups. No payout column, no
  status, no verification dates, no submit-friction info. This is the
  incumbent "awesome list" for the niche, and its staleness is the gap.
- `ngalongc/bug-bounty-reference` — ~4,038 stars. Write-ups by bug type,
  not programs.
- `vavkamil/awesome-bugbounty-tools` — tools list, not programs.
- `devanshbatham/awesome-bugbounty-writeups` — write-ups, not programs.
- `Hack-with-Github/Awesome-Hacking` — ~126K stars, meta-list of lists;
  links out to djadmin for bug bounty.
- Topic context: `bug-bounty` topic repos hold 400K+ combined stars;
  curated lists in security reliably attract stars (Awesome-OSINT-List
  ~4,701; nahamsec beginner resources ~11,687).

## Exact-name / exact-concept check

- Search `awesome-live-bug-bounty GitHub repository` (2026-12-05) returned
  no repo with that name — results were djadmin and Awesome-Hacking.
- No result matched the exact concept: a *small* list of programs verified
  live + paying on a stated date, with submit friction (fees/KYC/reputation
  gates) as a first-class column, backed by JSON/CSV data files.
- That is evidence of absence in search results, not proof of worldwide
  uniqueness. Do not claim "the only" anywhere.

## README patterns from high-star lists

1. One-line promise above the fold (Awesome-Hacking: "A collection of
   awesome lists for hackers...").
2. Table of contents with anchor links.
3. Uniform entry format, scannable tables over prose walls.
4. Badges for status/license; honest badges only.
5. Contributing section — lists grow through PRs, and contributors star.

## Differentiation chosen

Name: `awesome-live-bounty` (shorter than awesome-live-bug-bounty,
"live" is the differentiator). Angle: anti-graveyard curation —
dated verification, payout ceilings, friction column, structured data
(JSON/CSV) other tools can consume, and a validator keeping the three
representations (JSON, CSV, README) in sync.
