# Replication package: the 2022 Real Return Bond cancellation

**Paper:** *Did the announced change in the maturity of Government of Canada debt from the 2022 Real Return Bond Cancellation causally move bond yields?*
**Author:** Rishab Chakraborty, ECON 490, Queen's University (December 2026)

This folder reproduces every table and figure in the paper from the raw public data. All the code is in one notebook, `replication.ipynb`. It runs in under a minute.

## How to run it

1. Install Python 3.10 or later, then the packages:
   ```
   pip install -r requirements.txt
   ```
2. Open the notebook from inside this folder:
   ```
   jupyter notebook replication.ipynb
   ```

The notebook reads only `data/raw/` and `data/inputs/`. It writes everything else to `data/derived/` and `output/`, so you can delete those two folders and run it again from scratch. Step 4 checks that the rebuilt dataset is identical to `data/rrb_cancellation_daily_2020_2025.csv`, the dataset used in the paper. In the last full run, every value matched exactly. The notebook is saved with its outputs, so it can also be read without running it.

## Where each result in the paper comes from

| In the paper | Notebook step | Output file |
|---|---|---|
| Equation (1): daily par outstanding of each security | 1–2 | `data/derived/outstanding_events.csv`, `data/derived/daily_par_outstanding.parquet` |
| The four pre-1998 bonds backed out of table G6 | 2.2 | `data/inputs/manual_levels.csv` (input), printed check |
| Validation against the Bank of Canada's official totals | 2.1, 3.1 | `data/derived/validation_g6.csv`, `data/derived/validation_rrb_infladj.csv` |
| Equations (2)–(7): RRB float, GDP and debt/GDP, supply factor, counterfactual, returns | 3 | `data/derived/rrb_cancellation_daily_2020_2025_rebuilt.csv` (1,246 days × 71 columns) |
| Figure 1: par outstanding by remaining term | 5 | `output/figures/fig1_par_by_maturity_bucket.png/.pdf` |
| Figure 2: RRB float and its share of the supply factor | 5 | `output/figures/fig2_rrb_float.png/.pdf` |
| Figure 3: supply factor, debt/GDP and average maturity | 5 | `output/figures/fig3_supply_factor.png/.pdf` |
| Figure 4: benchmark nominal yields and the long RRB real yield | 5 | `output/figures/fig4_yields.png/.pdf` |
| Figure 5: term spreads and the ACM 10-year term premium | 5 | `output/figures/fig5_term_spreads.png/.pdf` |
| Figure 6: cumulative excess returns | 5 | `output/figures/fig6_excess_returns.png/.pdf` |
| Figure 7: event window | 5 | `output/figures/fig7_event_window.png/.pdf` |
| Table 1: summary statistics | 6 | `output/tables/table1_summary_statistics.csv/.tex` |
| Equations (8)–(9) and Table 2: event regression with placebo p-values | 7 | `output/tables/table2_event_regression.csv/.tex` |
| Counterfactual: +C$2.3 bn of RRB par, S higher by 0.025 (0.8%) by May 2025 | 3, 8 | `output/tables/counterfactual_summary.csv` |

**Supplementary outputs, not in the paper.** These were used in the class presentation, and nothing in the paper depends on them:

- Figure A1: quarterly GDP and its daily interpolation (equation 3) — `output/figures/figA1_gdp_interpolation.png/.pdf`
- Event-day moves within Canada, with placebo p-values — `output/tables/within_canada_event_moves.csv`, `table_within_canada.tex`
- Presentation charts — `output/figures/presentation/`
- RRBs' share of 30-year and of long-term issuance, 1999–2022 — `output/figures/rrb_share_*`, `output/tables/rrb_share_*`

## Folder contents

```
replication.ipynb          all code: data construction, variables, estimation, tables, figures
README.md                  this file
requirements.txt           Python packages
data/
  rrb_cancellation_daily_2020_2025.csv   the analysis dataset used in the paper
  CODEBOOK.md                            definition and units of every column
  raw/                                   raw downloads, unchanged (see Data sources)
  inputs/manual_levels.csv               the 4 pre-1998 bonds, sized from table G6
  derived/                               written by the notebook
output/
  figures/                               Figures 1-7 (.png, .pdf) and supplementary figures
  tables/                                Tables 1-2 (.csv, .tex) and supplementary tables
```

## Data sources

. Step 0.1 also has optional code (`DOWNLOAD = True`) that fetches the same files through these public APIs so it may slightly differ. 

| File(s) in `data/raw/` | Source | Content | Link |
|---|---|---|---|
| `AUC_BOND_RESULTS.csv` | Bank of Canada, Valet API | Nominal bond auction results | https://www.bankofcanada.ca/valet/observations/group/AUC_BOND_RESULTS/csv |
| `AUC_BOND_RR_RESULTS.csv` | Bank of Canada, Valet API | Real Return Bond auction results | https://www.bankofcanada.ca/valet/observations/group/AUC_BOND_RR_RESULTS/csv |
| `AUC_BOND_U_RESULTS.csv` | Bank of Canada, Valet API | Ultra-long bond auction results | https://www.bankofcanada.ca/valet/observations/group/AUC_BOND_U_RESULTS/csv |
| `AUC_BOND_R_RESULTS_DETAILS.csv` | Bank of Canada, Valet API | Cash-management bond buybacks | https://www.bankofcanada.ca/valet/observations/group/AUC_BOND_R_RESULTS_DETAILS/csv |
| `AUC_BOND_S_RESULTS_REPURCHASE.csv`, `AUC_BOND_S_RESULTS_REPLACEMENT.csv` | Bank of Canada, Valet API | Bond switch operations (bonds taken back / bonds issued) | https://www.bankofcanada.ca/valet/observations/group/AUC_BOND_S_RESULTS_REPURCHASE/csv (and `..._REPLACEMENT`) |
| `AUC_TBILL_RESULTS.csv`, `AUC_TBILL_C_RESULTS_DETAILS.csv` | Bank of Canada, Valet API | Treasury bill and cash-management bill auctions | https://www.bankofcanada.ca/valet/observations/group/AUC_TBILL_RESULTS/csv (and `AUC_TBILL_C_RESULTS_DETAILS`) |
| `GREEN_BOND.csv`, `UKRAINE_SOVEREIGNTY_BOND.csv` | Bank of Canada, Valet API | Syndicated green bonds and the Ukraine Sovereignty Bond | https://www.bankofcanada.ca/valet/observations/group/GREEN_BOND/csv (and `UKRAINE_SOVEREIGNTY_BOND`) |
| `snap_2025-01-02.csv`, `snap_2025-03-03.csv`, `snap_2025-05-02.csv`, `snap_totals_2025.csv` | Bank of Canada, Valet API | Bond-level amounts outstanding, 2025 (the anchor for equation 1) | https://www.bankofcanada.ca/valet/observations/group/GOC_OUTSTANDING_2025/csv |
| `rrb_index_ratio.csv` | Bank of Canada, Valet API | Daily RRB index ratios | https://www.bankofcanada.ca/valet/observations/group/RRB_INDEX_RATIO/csv |
| `valet_daily.csv` | Bank of Canada, Valet API | Benchmark yields `BD.CDN.2YR.DQ.YLD`, `BD.CDN.5YR.DQ.YLD`, `BD.CDN.10YR.DQ.YLD`, `BD.CDN.LONG.DQ.YLD`; long RRB real yield `BD.CDN.RRB.DQ.YLD`; 3-month T-bill `TB.CDN.90D.MID`; CORRA `AVG.INTWO`; ACM term premia `FVI_TP_GOC_2Y_ACM`, `FVI_TP_GOC_5Y_ACM`, `FVI_TP_GOC_10Y_ACM` | https://www.bankofcanada.ca/valet/observations/BD.CDN.10YR.DQ.YLD/csv (replace the series name; several can be joined with commas) |
| `G6_MONTHLY.csv`, `G6_MONTHLY_labels.csv` | Bank of Canada, Banking and Financial Statistics | Government of Canada direct securities and loans by remaining term and type (formerly table G6) | https://www.bankofcanada.ca/rates/banking-and-financial-statistics/government-of-canada-direct-securities-and-loans-classified-by-remaining-term-to-maturity-and-type-of-asset-formerly-g6/ |
| `G7_MONTHLY.csv`, `G7_MONTHLY_labels.csv` | Bank of Canada, Banking and Financial Statistics | Formerly table G7 (downloaded for reference; not used in the results) | https://www.bankofcanada.ca/rates/banking-and-financial-statistics/ |
| `statcan_gdp_nominal_saar_v62305783.csv` | Statistics Canada | Table 36-10-0104-01: GDP at market prices, current dollars, seasonally adjusted at annual rates (SAAR); vector v62305783 | https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3610010401 |
| `fred_DGS2.csv`, `fred_DGS10.csv`, `fred_DGS30.csv` | FRED, Federal Reserve Bank of St. Louis | 2-, 10- and 30-year U.S. Treasury yields | https://fred.stlouisfed.org/series/DGS2 (and DGS10, DGS30) |
| `fred_DFII30.csv` | FRED | 30-year U.S. TIPS real yield | https://fred.stlouisfed.org/series/DFII30 |
| `fred_VIXCLS.csv` | FRED | CBOE VIX | https://fred.stlouisfed.org/series/VIXCLS |
| `fred_DCOILWTICO.csv` | FRED | WTI crude oil price | https://fred.stlouisfed.org/series/DCOILWTICO |

The data are included only so the results can be replicated. They remain subject to each provider's terms of use.

## Construction

- **Par outstanding by bond (equation 1).** The Bank of Canada does not publish daily amounts outstanding for each bond, so each bond's level is rebuilt from every auction, buyback, switch and syndication. Each operation's row usually reports the bond's amount outstanding afterwards, and the levels are pinned to those figures and to the official bond-level snapshot of 2 January 2025. Gaps are filled by adding back or subtracting each operation's amount. Levels reported before April 2020 are dropped when a later official level exists, because the pre-2020 switch records are incomplete.
- **Four bonds entered by hand** (`data/inputs/manual_levels.csv`). These are the 10.5% (March 2021), 9.75% (June 2021) and 9.25% (June 2022) bonds and the 4.25% RRB (December 2021). They were outstanding in 2020, but they were issued before the Bank's online auction records begin and matured before the 2025 snapshot, so no Valet record mentions them. In each bond's maturity month, the G6 total falls by that bond's par amount. Step 2.2 reproduces this.
- **RRBs** enter at par × the Bank's daily index ratio (equation 2).
- **Supply factor (equations 3–5).** S = Σ amount × years to maturity / nominal GDP (Greenwood and Vayanos 2014). Quarterly GDP (SAAR) is placed at quarter-end and linearly interpolated to daily values.
- **Counterfactual.** RRB issuance continues at the Budget 2022 pace: C$300M in December 2022, then C$250M a quarter, all into the 2054 RRB.
- **Event regression (equations 8–9, Table 2).** OLS of each daily change on a reaction-day dummy (4 November 2022; or 4 and 7 November, reported as the cumulative effect), the matching U.S. series, ΔVIX and Δln WTI, over 1,245 daily changes. The placebo p-value is the share of other one-day (two-day) windows whose residual is at least as large in absolute value.

## Validation

- Bond-level snapshots on 2 January, 3 March and 2 May 2025: every bond matches the official amount.
- Table G6 month-end totals, April 2020 – May 2025: largest gap C$3.1 million on totals of about C$1.2 trillion.
- RRB inflation adjustment vs table G6: largest gap C$59 million on about C$19 billion.
