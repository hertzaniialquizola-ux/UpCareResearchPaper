# START HERE — UP CARe Validation Project Status

## 2026-08-12 (later) — ACAG downloader + calibration literature review added

Both non-blocked prep items from the section below are now started:

- **`scripts/download_acag_pm25.py`** — pulls ACAG satellite PM2.5 data (the same
  product used in the Davao paper) from the public AWS Open Data bucket
  `satpmdata` (no AWS account needed). Has a `--discover` mode to list actual
  bucket contents first, since the exact internal file naming couldn't be
  confirmed without direct S3 access — run `--discover` before `--download`.
  Needs `pip install boto3`. Not yet run against real data.
- **`docs/low_cost_sensor_calibration_literature.md`** — review of established
  low-cost PM2.5 sensor calibration methods (linear regression, RH-adjusted
  multi-linear regression, site-specific correction factors, ML calibration),
  with sourced links. Key takeaway: RH-adjusted MLR is the realistic method for
  a 12-week timeline, and RH data will need to be secured alongside whatever
  sensor PM2.5 data UP CARe shares — worth asking about in a follow-up if RH
  isn't part of their default data export.

Still waiting on Hizon/Lustro and STS eligibility replies — nothing above
required their response.

## 2026-08-12 — Repo scaffolded, outreach sent

**Where this stands:**

- Outreach email sent to Dr. John Richard Hizon (Program Leader) and Dr. Julius Rhoan
  Lustro (Project Leader), UP Diliman Mechanical Engineering, requesting access to
  UP CARe sensor network data and asking about data history, continuity, and whether
  a bounded sub-project (validation for a handful of sites over a fixed window) would
  be workable.
- Eligibility question also sent to sts@societyforscience.org: whether a project built
  on data shared by Hizon/Lustro's lab would still count as an individual STS entry,
  and confirming no lingering eligibility issue from the separate PM2.5 paper now
  becoming a co-authored book chapter.
- This repo was created ahead of a response so setup time isn't lost once data
  arrives. **No sensor data exists in this repo yet** — folders are placeholders.

**What's genuinely blocked on a reply:**

- Data inventory script (needs real data to describe)
- Any validation/calibration analysis
- The Sept 5 go/no-go call on whether Nov 5 (Regeneron STS 2027 deadline) is
  realistic

**What is NOT blocked and can happen now:**

- Reference/comparison data prep — start pulling the ACAG satellite PM2.5 product for
  the relevant regions/years, and check for any EPA-style reference monitors near known
  UP CARe sensor sites.
- Background research on low-cost PM sensor calibration methodology generally
  (PurpleAir, Clarity, and similar networks have published calibration approaches
  worth reviewing before designing this analysis).
- Repo/doc hygiene — keep this file updated as replies come in.

## Milestone timeline (placeholder — real dates depend on Hizon/Lustro reply)

| Target | Milestone |
|---|---|
| ~Aug 20 | Hizon/Lustro reply + STS eligibility answer received |
| ~Sept 5 | Data inventory script run; go/no-go call on Nov 5 feasibility |
| ~Oct 1 | Core analysis done, first draft of results |
| ~Oct 20 | Write-up drafted (STS 20-page limit + AI-disclosure requirements) |
| Nov 5, 8:00 PM ET | Regeneron STS 2027 submission deadline |

If the Sept 5 go/no-go says no, the target shifts to "research experience now,
possible submission later" (ISEF / spring 2027 / journal route) rather than forcing
Nov 5.

## Next update

Add a new dated section above this one each time something material changes —
reply received, data received, go/no-go decision made, etc. Keep old entries; don't
overwrite.
