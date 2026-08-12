# UP CARe Sensor Network Validation

Independent validation of the UP CARe (DOST-funded) 36-sensor low-cost air-quality
monitoring network, deployed nationwide across the Philippines since mid-2025, against
reference-grade and/or satellite-derived PM2.5 data.

Led by Dr. John Richard Hizon (Program Leader) and Dr. Julius Rhoan Lustro (Project
Leader), UP Diliman Department of Mechanical Engineering.

**Status:** pre-data. Outreach sent to Hizon/Lustro (Aug 2026) requesting sensor data
access; this repo is scaffolded ahead of a response so no time is lost once data arrives.
See `START_HERE.md` for current status and next steps.

## Background

This project grew out of a separate paper, "Satellite-Derived PM2.5 Exposure and
Pediatric Asthma Prevalence Across Philippine Regions, 2013-2022" (repo:
`pm10-asthma-davao`), which included a Davao City ground-station-vs-satellite PM2.5
validation as Part II. That methodology — and the associated experience with
satellite-product version drift (ACAG V6.GL.02.04 vs V6GL03) — transfers directly to
validating a low-cost sensor network against reference-grade/satellite data.

This is a separate, standalone project: different data source, different research
question, and a different (possibly collaborative) authorship situation, so it is kept
in its own repo rather than as a branch of `pm10-asthma-davao`.

## Intended target

Regeneron STS 2027 (deadline Nov 5, 2026, 8:00 PM ET) — contingent on data access and
timeline feasibility. If that's not realistic, this becomes an ISEF / spring 2027
project instead. See `START_HERE.md` for the go/no-go plan.

## Repo structure

- `data/raw/` — sensor data and reference/satellite comparison data, as received
  (gitignored if large or restricted; see `.gitignore`)
- `data/processed/` — cleaned/merged datasets ready for analysis
- `scripts/` — analysis code, starting with a data inventory script once real data
  arrives
- `outputs/figures/` — generated plots
- `outputs/tables/` — generated tables
- `docs/` — notes, correspondence summaries, methodology writeups

## Status tracking

See `START_HERE.md` for the current state of outreach, data access, and the Nov 5
go/no-go timeline.
