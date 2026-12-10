# Codebook: `rrb_cancellation_daily_2020_2025.csv`

One row per Bank of Canada trading day (a day with 2-, 10- and 30-year benchmark yields), **4 May 2020 – 2 May 2025**: 1,246 rows, 71 columns. Amounts are in C$ millions unless stated otherwise. "Par" is face value. Built by `replication.ipynb` (Step 3).

## Event timing

| Column | Description |
|---|---|
| `date` | Trading day (YYYY-MM-DD) |
| `event_time_td` | Trading days relative to the reaction day (4 Nov 2022 = 0) |
| `post` | 1 from 4 Nov 2022 onward, 0 before |
| `reaction_day` | 1 on 4 Nov 2022 only (the Fall Economic Statement was tabled after the 3 Nov close) |
| `period` | `"pre"` or `"post"` |

## Debt outstanding (rebuilt bond by bond)

| Column | Description |
|---|---|
| `par_lt1y_mn` … `par_over30y_mn` | Par of nominal securities (bonds, T-bills and cash-management bills) by remaining term: <1, 1–3, 3–5, 5–10, 10–20, 20–30, >30 years |
| `tbills_mn` | Par of T-bills and cash-management bills |
| `nominal_total_par_mn` | Par of all nominal securities |
| `rrb_par_total_mn` | Par of all Real Return Bonds |
| `rrb_infadj_total_mn` | RRB float: par × CPI index ratio, summed over RRBs |
| `rrb_n_outstanding` | Number of RRBs outstanding |
| `rrb_infadj_YYYY_mn` | Inflation-adjusted amount of the RRB maturing in year YYYY (2021, 2026, 2031, 2036, 2041, 2044, 2047, 2050, 2054) |
| `rrb_new_issuance_mn` | Increase in RRB par that day (new issuance) |
| `total_marketable_par_mn` | Nominal par + RRB par |
| `total_marketable_infadj_mn` | Nominal par + RRB float |

## GDP and the Greenwood–Vayanos supply factor

| Column | Description |
|---|---|
| `gdp_quarter_value_mn_saar` | Nominal GDP, seasonally adjusted at annual rates (Statistics Canada v62305783), latest quarter-end value |
| `gdp_daily_interp_mn_saar` | Same, linearly interpolated between quarter-ends |
| `avg_maturity_yrs` | Average remaining maturity of marketable debt, weighted by amount (RRBs inflation-adjusted) |
| `debt_to_gdp` | `total_marketable_infadj_mn` / `gdp_daily_interp_mn_saar` (ratio, not %) |
| `S_gv_principal` | Supply factor S = Σ amount × years to maturity / GDP = `avg_maturity_yrs` × `debt_to_gdp` |
| `S_gv_principal_ex_rrb` | S using nominal securities only |
| `rrb_share_of_S_pct` | RRB contribution to S (%) |
| `long_share_10yplus_pct` | Share of debt with 10+ years left (%) |
| `S_gv_payments` | Greenwood–Vayanos (2014) version: every remaining coupon and principal payment × time to payment / GDP (no 30-year cutoff) |

## Counterfactual: RRB issuance continues (Budget 2022 plan)

| Column | Description |
|---|---|
| `cf_rrb_extra_par_mn` | Cumulative extra RRB par: C$300M on 7 Dec 2022, then C$250M a quarter from June 2023, all into the 2054 RRB (C$2.3bn by March 2025) |
| `cf_rrb_infadj_total_mn` | RRB float including the extra issuance |
| `cf_S_gv_principal` | S including the extra issuance |
| `cf_minus_actual_S` | `cf_S_gv_principal` − `S_gv_principal` |

## Canadian yields and spreads (Bank of Canada)

| Column | Description |
|---|---|
| `y2_pct`, `y5_pct`, `y10_pct` | Benchmark bond yields, 2-, 5-, 10-year (%) |
| `y30_long_pct` | Long-term (30-year) benchmark yield (%) |
| `rrb_real_yield_long_pct` | Long-term Real Return Bond real yield (%) |
| `tbill_3m_pct` | 3-month T-bill yield (%) |
| `corra_pct` | CORRA overnight rate (%) |
| `acm_tp2_pct`, `acm_tp5_pct`, `acm_tp10_pct` | Bank of Canada estimates of the term premium, Adrian–Crump–Moench model (%) |
| `breakeven_long_pct` | `y30_long_pct` − `rrb_real_yield_long_pct` (%) |
| `spread_10y_2y_bp`, `spread_30y_2y_bp`, `spread_30y_10y_bp`, `spread_10y_3m_bp` | Term spreads (basis points) |

## U.S. controls (FRED; carried forward over U.S.-only holidays)

| Column | Description |
|---|---|
| `us2_pct`, `us10_pct`, `us30_pct` | Treasury constant-maturity yields, 2-, 10-, 30-year (%) (DGS2, DGS10, DGS30) |
| `us_tips30_real_pct` | 30-year TIPS real yield (%) (DFII30) |
| `us_breakeven30_pct` | `us30_pct` − `us_tips30_real_pct` (%) |
| `vix` | CBOE VIX index (VIXCLS) |
| `wti_usd` | WTI crude oil price, US$ per barrel (DCOILWTICO) |

## Returns

| Column | Description |
|---|---|
| `ret_10y_pct`, `ret_30y_pct` | Daily holding-period return on a constant-maturity 10- / 30-year par bond: price change at the new yield plus carry (%) |
| `rf_daily_pct` | Previous day's 3-month T-bill yield × days elapsed / 365 (%) |
| `xret_10y_pct`, `xret_30y_pct` | Excess returns: return − `rf_daily_pct` (%) |
| `cum_xret_10y_index`, `cum_xret_30y_index` | Cumulative excess return index, 4 May 2020 = 100 |
