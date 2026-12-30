# Pre-specified hypotheses and decision rules

Before each analysis round, the hypotheses and decision rules were written into the header of that round's notebook, and the notebook was uploaded before it was run. These were internal registrations; they were not deposited on a public registry. The times below are the Google Drive upload times of each notebook and the time its results were first produced (UTC).

| Round | Notebook | Rules written | Results produced |
|---|---|---|---|
| 1 | `notebooks/07_round1_H1_H4_khabur_pilot` | 1 Dec 2026, 07:39 | 1 Dec 2026, 09:12 |
| 2 | `notebooks/08_round2_budget_rules` | 1 Dec 2026, 14:11 (after round-1 results) | 1 Dec 2026, 14:14 |
| 3 | `notebooks/10_round3_H5_H8_baselines` | 4 Dec 2026, 06:24 | 4 Dec 2026, 06:37; rerun 08:02 to fix a tie-handling bug in the baselines, with no rule changed |

The exact wording of every rule is in the first markdown cell of each notebook.

## Rules and outcomes

| Round | Hypothesis or rule | Decision rule | Outcome |
|---|---|---|---|
| 1 | H1 Seasonality (F1 vs F0) | AUC gain ≥ 0.01 with 95% CI > 0 | Material: +0.018 (0.013–0.025) |
| 1 | H2 Village-only negatives | Village false alarms fall ≥ 25% (relative) and loss on tells under villages ≤ 5 points | Met for F1 (−44%, −4.5 points); not met for F0 (−7.7 points) |
| 1 | H3 Sentinel-1 radar | AUC gain ≥ 0.01 (CI > 0) or village false alarms fall ≥ 25% | Not material: +0.003 |
| 1 | H4 Context features | Same as H3 | Material: +0.022 (0.018–0.026) |
| 2 | Adopt context features | 10%-budget recovery up ≥ 3 points (paired CI > 0) and village false alarms up < 3 points | Not adopted: +2.9 points (1.7–4.1) |
| 2 | Adopt village-only negatives | Village false-alarm drop CI < 0 and upper CI bound of the loss on tells under villages ≤ 5 points | Not adopted: loss 5.4 points (2.8–8.2) |
| 3 | H5 Seasonality is material | F1 − F1A AUC ≥ 0.01 with CI > 0 in ≥ 4 of 6 regions | Not supported (2 of 6) |
| 3 | H6 The index correction is material | F0R − F0 AUC, same rule | Not supported (0 of 6) |
| 3 | H7 Signal beyond settlement and relief | Open-land recovery at a 10% budget exceeds the best baseline by ≥ 10 points, CI > 0 | Supported: +38.7 points (34.1–43.4) |
| 3 | H8 Results do not reduce to agreement with the Menze–Ur inventory | Recovery of independent-source sites at a 10% budget at most 10 points below Menze-only sites (lower CI bound ≥ −10 points) | Rule passed (+6.9 points); judged inconclusive after the three-way split |

## Deviations

1. An earlier round used AUC as the primary metric. AUC hid large threshold effects, so later rounds switched to the landscape budget, with newly written rules. The AUC results are still reported.
2. The village-only negative set was planned at 3,000 points, but only 691 locations met the criteria.
3. H8 defined "independent-source" as the union of Menze + independent and independent-only sites. An external review noted that this pools two very different groups, so the three-way split is also reported, as a post-hoc analysis (notebook 11).

## Added later, not pre-specified

- The three-way record-source split (6 Dec 2026, notebook 11).
- The background-negative proximity check (7 Dec 2026, notebook 12).
- The area-matched record-source analysis and the budget curves (8 Dec 2026, notebook 14).
- The second-region landscape budget (notebook 15).
- The study-area map and example chips (9 Dec 2026, notebook 16) and the composition of unmatched flags (9 Dec 2026, notebook 17).
- Learned baselines, precision to site footprints, record source inside the Menze–Ur footprint with size matching, site types and retention by size (9 Dec 2026, notebook 18). Added after external reviews of the draft.
- Budget and size control inside the Menze–Ur search area, distance bands of flags, open-land ranking, negative-sampling experiment with controlled numbers of negatives, transfer without elevation, learned baselines in the second region and the 5 km buffer (26 Dec 2026, notebook 20). Added after a further external review of the draft.
- Results for named mounds outside the Khabur region (30 Dec 2026, notebook 21). Added after a check of the site-type field, which misses most mounds.
