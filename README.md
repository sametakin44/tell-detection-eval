# Tell detection evaluation: code release

Code for the paper *"What accuracy metrics hide in satellite-based tell detection: landscape budgets, inherited labels and modern-village confusion in Upper Mesopotamia and Anatolia"* by Samet Akın, Emirhan Pehlevan, Mehmet Kemal Özdemir and Bjoern H. Menze (manuscript in preparation).

The study trains a per-pixel random forest on Landsat 8/9 seasonal composites and Copernicus GLO-30 terrain features to detect settlement mounds (tells, höyük) in seven regions of Upper Mesopotamia and Anatolia. Its focus is **evaluation**: spatial block cross-validation, transfer between regions, a landscape "inspection budget", simple settlement and relief baselines, and how results depend on which inventory defines a "site".

## What is in this repository

| Folder | Contents |
|---|---|
| `notebooks/` | The 26 Google Colab notebooks that produced every number in the paper, in run order. All outputs have been cleared. |
| `src/feature_registry.py` | The feature-registry module (grid, file names and feature names per region) that notebooks 05–20 import. |
| `paper/` | Scripts that draw the transfer figure, the budget-curve figure and the example-chips figure, plus the summary results they read. |
| `results/` | Summary results of notebooks 20 (`eval17_results.json`) and 21 (`eval18_named_mounds.txt`); no site locations. |
| `PRESPECIFICATION.md` | Hypotheses and decision rules written before each analysis round, with dates, and the deviations. |

**Not included, on purpose:** site coordinates, site polygons, training-sample locations, score rasters and any file derived from EAMENA records. EAMENA's terms restrict the redistribution of site locations because of looting risk, and we apply the same rule to all sources. Everything can be regenerated from the original sources with the notebooks (see *Data sources*).

## Run order

All notebooks run in Google Colab with Google Drive mounted. They read and write under one Drive folder, set at the top of each notebook as `BASE = '/content/drive/MyDrive/Archeological Mound Project'`. Change it if you use another location. Notebooks that call Google Earth Engine need your own Earth Engine project: replace `YOUR_GEE_PROJECT_ID`.

| # | Notebook | What it does | Working name in the project |
|---|---|---|---|
| 01a | `01a_collect_pleiades_wikidata_osm` | Downloads Pleiades, Wikidata and OSM site records for the seven region bounding boxes | dalga1_veri_toplama |
| 01b | `01b_collect_osm_retry` | Retries OSM for regions where Overpass timed out | dalga1_osm_retry |
| 01c | `01c_collect_corona_eamena` | Downloads CORONA Atlas sites and EAMENA records (EAMENA needs your own login; paste your session cookie, never commit it) | dalga1_5_corona_eamena_refetch |
| 02 | `02_merge_site_database` | Reads the Menze & Ur (2012) CSV and KMZ, merges the six sources and deduplicates them with DBSCAN (150 m) | dalga3_master_merge |
| 03 | `03_assign_tiers` | Final tier rule: Tier 1 = every Menze–Ur record or a polygon confirmed by ≥2 sources; Tier 2 = other polygons or multi-source points; Tier 3 = single-source points | dalga3_5_tier_revize |
| 04a | `04a_landsat_composites_legacy_F0` | Legacy Landsat composites (feature set **F0**). The date window spans about 11 years of all months, so its 24 "monthly" slots are near-identical decadal medians. The paper keeps F0 as a documented control. | gee_download |
| 04b | `04b_terrain_features` | GLO-30 elevation, slope, TPI 100/300/500 m and TRI on the composite grid | dalga4_1a_dem |
| 04c | `04c_spectral_indices` | Index module: NDVI, NDWI, BSI, MSAVI, Tasseled Cap brightness, greenness and wetness | dalga4_1b_indices |
| 04d | `04d_feature_registry` | Writes the feature-registry module (also provided as `src/feature_registry.py`) | dalga4_1c_registry |
| 05 | `05_training_samples_and_features` | Training samples: site centres (1a), within-site pixels (1b), a 150–300 m ring (0a) and background (0b); 5 km cells with a 500 m edge buffer. Extracts F0 + terrain features. | v3_step1_training_data_step2_features |
| 06 | `06_ghsl_settlement` | GHSL built-up share within 250 m for every sample, used as the settlement covariate and baseline | eval04_ghsl_settlements_v2 |
| 07 | `07_round1_H1_H4_khabur_pilot` | Round 1 (H1–H4), Khabur pilot: seasonality, village-only negatives, Sentinel-1, context features | eval06_village_seasonality_khabur |
| 08 | `08_round2_budget_rules` | Round 2: adoption rules for context features and village-only negatives at a fixed landscape budget | eval06b_budget_matched |
| 09 | `09_true_monthly_all_regions` | Corrected true-monthly composites (**F1**) for all regions; within-region, Khabur-only and leave-one-region-out transfer | eval07_true_monthly_all_regions |
| 10 | `10_round3_H5_H8_baselines` | Round 3 (H5–H8): F1A and F0R controls, record source, landscape budget against GHSL and TPI baselines, first negative-sampling experiment (superseded by 20), residual correlogram | eval08_v2_baseline_fix |
| 11 | `11_posthoc_H8_split_and_maps` | Post-hoc three-way record-source split and out-of-fold score-map tiles | eval09_h8_maps |
| 12 | `12_negative_proximity_check` | Distance of background negatives to records; sensitivity of the test set | eval10_negative_check |
| 13 | `13_figure_maps` | Draws the first version of the score-map figure (superseded by 19) | eval11_figure2 |
| 14 | `14_review_followups` | Area-matched record-source analysis, recall/precision–budget curves, practical scale | eval12_review_followups |
| 15 | `15_second_region_budget` | Landscape budget in a second region (eastern central Anatolia) | eval13_second_region_budget |
| 16 | `16_study_map_examples_desk_check` | Study-area map and region table, example image chips (Sentinel-2, GLO-30 hillshade) and a blind desk-check sheet (the manual check was not carried out; see notebook 17) | eval14_study_map_chips_deskcheck |
| 17 | `17_unmatched_flags` | What unmatched flags look like: built-up share, relief, slope and distance to the nearest record, with block-bootstrap CIs | eval15_unmatched_flags |
| 18 | `18_review_followups_2` | Learned baselines (RF on terrain only; RF on terrain + built-up share), precision to site footprints and Kvamme's gain, record source inside the Menze–Ur search footprint with size matching, recorded site types and retention by site size | eval16_review_followups |
| 19 | `19_figure_maps_final` | Final score-map figure; locations known only from EAMENA-derived sources are not drawn | eval11b_maps_no_restricted |
| 20 | `20_review_checks` | Distance bands of flags, budget and size control inside the Menze-Ur search area, open-land ranking, negative counts, transfer without elevation, second-region learned baselines, 5 km buffer | eval17_review_checks |
| 21 | `21_site_names_check` | Counts settlement mounds outside the Khabur region by recorded type and name; transfer, within-region and second-region budget results for named mounds | eval18_site_names |

Comments inside the notebooks sometimes refer to other notebooks by their working names (for example `eval07` or `dalga4_1a`); use the table above to map them. `eval05` was an internal audit notebook. It checked that the legacy composite definition in notebook 07 (`comp_pipeline`) and the features in `X.npy` match the original downloads pixel for pixel. It is not included because its result is reproduced by the known-answer checks inside notebooks 07 and 11.

Notebooks 07–18 and 20 accept two environment flags for testing without Earth Engine or Drive: `EVAL08_MOCK=1` generates synthetic inputs and `EVAL08_FAST=1` uses small sample sizes. Results from mock runs are meaningless and are only for checking that the code runs.

## Where each result in the paper comes from

| Paper item | Notebook |
|---|---|
| Site database, tiers, record sources (Section 2, Table 1) | 01a–03, 16 |
| Study-area map (Figure 1) | 16 |
| Feature sets F0, F0R, F1A, F1 (Table 2) | 04a–05, 09, 10 |
| Within-region AUC and transfer (transfer figure) | 09, 10 |
| Landscape budget and baselines, incl. learned baselines (Table 5, budget curves) | 10, 14, 18, 20 |
| Record source / provenance (Table 6, area and size matching, Menze–Ur search area) | 10, 11, 14, 18, 20 |
| Negative sampling and background-negative check | 20, 12 |
| Residual correlogram | 10 |
| Score maps (map figure) | 11, 19 |
| Second-region budget and its learned baselines | 15, 20 |
| Transfer without elevation, 5 km buffer | 20 |
| Example image chips | 16 (figure assembled with `paper/make_fig_examples.py`) |
| Composition of unmatched flags, precision to site footprints, distance bands | 17, 18, 20 |
| Recorded site types, retention by site size (Section 2) | 18 |
| Named mounds outside the Khabur region (Section 2, transfer, second region) | 21 |
| Pre-specified hypotheses (Table 3) | headers of 07, 08 and 10; see `PRESPECIFICATION.md` |

## Data sources

| Source | Access | Licence or terms |
|---|---|---|
| Menze & Ur (2012), Khabur site inventory | Harvard Dataverse, doi:10.7910/DVN/7H8K3N. Put `menze-ur_khabur_sites-data.csv` and `menze-ur_khabur_sites-outlines.kmz` in `BASE/data_and_outputs/khabur_data/`. | CC0 |
| EAMENA database | database.eamena.org (account required) | Terms restrict redistribution of site locations |
| CORONA Atlas of the Middle East | corona.cast.uark.edu (downloaded in 01c) | See the CORONA Atlas terms (the paper's acknowledgements give the attribution) |
| Pleiades | atlantides.org data dumps (downloaded in 01a) | CC BY |
| Wikidata | query.wikidata.org (downloaded in 01a) | CC0 |
| OpenStreetMap | Overpass API (downloaded in 01a/01b) | ODbL |
| Landsat 8/9 Collection 2 Level 2 | Google Earth Engine (`LANDSAT/LC08/C02/T1_L2`, `LANDSAT/LC09/C02/T1_L2`) | USGS, public domain |
| Sentinel-2 Level-2A | Google Earth Engine (`COPERNICUS/S2_SR_HARMONIZED`), example chips only | Copernicus open licence |
| Copernicus GLO-30 DEM | Google Earth Engine (`COPERNICUS/DEM/GLO30`) | Copernicus DEM licence |
| GHSL built-up surface | Google Earth Engine (JRC GHS-BUILT-S) | CC BY 4.0 |

## Software

Python 3 in Google Colab. The main packages are in `requirements.txt`. Colab pre-installs most of them; notebooks that need others install them with `pip` in their first cell.

## Licence

Code: MIT (see `LICENSE`). The summary results in `paper/` and `results/` are released under CC BY 4.0. Data from the sources above keep their own licences.

## Citation

Please cite the paper (details in `CITATION.cff`, to be updated on publication).
