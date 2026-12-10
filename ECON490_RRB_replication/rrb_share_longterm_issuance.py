"""RRB share of long-term Government of Canada bond issuance (10-year and 30-year sectors), 1999 - 3 Nov 2022.
Usage (from the replication folder): python3 rrb_share_longterm_issuance.py
Long-term = bonds with 9 or more years to maturity when auctioned. In the auction data no bond is auctioned with
between 5.5 and 9 years left, so this cleanly captures the 10-year sector, the 30-year sector, ultra-long bonds and RRBs.
Writes output/figures/rrb_share_longterm_issuance.png/.pdf and output/tables/rrb_share_longterm_issuance.csv."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAW, FIG, TAB = Path("data/raw"), Path("output/figures"), Path("output/tables")
CUTOFF = pd.Timestamp("2022-11-03")


def col(d, suffix):
    c = [x for x in d.columns if x.endswith(suffix)]
    return d[c[0]] if c else pd.Series(np.nan, index=d.index)


rows = []
for f, kind in [("AUC_BOND_RESULTS", "nominal"), ("AUC_BOND_U_RESULTS", "nominal"), ("AUC_BOND_RR_RESULTS", "rrb")]:
    d = pd.read_csv(RAW / f"{f}.csv")
    dt = pd.to_datetime(col(d, "_ISSUE_DATE").fillna(col(d, "_AUCTION_DATE")))
    rows.append(pd.DataFrame({"date": dt, "maturity": pd.to_datetime(col(d, "_MATURITY_DATE")),
                              "amount_mn": pd.to_numeric(col(d, "_AMOUNT"), errors="coerce"), "kind": kind}))
a = pd.concat(rows).dropna(subset=["date", "maturity", "amount_mn"])
a["term"] = (a.maturity - a.date).dt.days / 365.25
a = a[(a.term >= 9) & (a.date >= "1999-01-01") & (a.date <= CUTOFF)].copy()
a["type"] = np.where(a.kind == "rrb", "Real Return Bonds", np.where(a.term >= 20, "Nominal 30-year and ultra-long", "Nominal 10-year"))
y = a.assign(year=a.date.dt.year).pivot_table(index="year", columns="type", values="amount_mn", aggfunc="sum").fillna(0) / 1000
y = y[["Nominal 10-year", "Nominal 30-year and ultra-long", "Real Return Bonds"]]
y["Long-term total"] = y.sum(axis=1)
y["RRB share (%)"] = 100 * y["Real Return Bonds"] / y["Long-term total"]
TAB.mkdir(parents=True, exist_ok=True); FIG.mkdir(parents=True, exist_ok=True)
y.round(2).to_csv(TAB / "rrb_share_longterm_issuance.csv")

TEAL, DTEAL, RED, SLATE, INK, GRID = "#7FB9B6", "#0E7C7B", "#C8102E", "#5B6770", "#1B2631", "#E1E7E8"
plt.rcParams.update({"font.size": 12, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#9AA5AD",
                     "xtick.color": SLATE, "ytick.color": SLATE, "axes.labelcolor": SLATE, "legend.frameon": False,
                     "axes.titlesize": 13.5, "axes.titleweight": "bold", "axes.titlecolor": INK, "axes.titlelocation": "left"})
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.0, 8.0), sharex=True, gridspec_kw={"height_ratios": [1.1, 1]})
x = y.index.values
ax1.plot(x, y["RRB share (%)"], color=RED, lw=2.6, marker="o", ms=5)
ax1.fill_between(x, 0, y["RRB share (%)"], color=RED, alpha=0.10)
ax1.set_ylim(0, 20); ax1.set_ylabel("%"); ax1.grid(axis="y", color=GRID)
ax1.set_title("RRBs' share of long-term Government of Canada bond issuance")
avg = y.loc[1999:2019, "RRB share (%)"].mean()
ax1.axhline(avg, color=SLATE, lw=1, ls=(0, (3, 3)))
ax1.text(1999.2, avg + 1.3, f"1999–2019 average: {avg:.0f}%", color=SLATE, fontsize=11)
low = y.loc[2020:2022, "RRB share (%)"]
ax1.annotate(f"{low.min():.1f}%", xy=(low.idxmin(), low.min()), xytext=(2017.4, 4.6),
             color=RED, fontsize=12, fontweight="bold", arrowprops=dict(arrowstyle="-", color=RED, lw=1))
bottom = np.zeros(len(x))
for c_, colr in [("Nominal 10-year", TEAL), ("Nominal 30-year and ultra-long", DTEAL), ("Real Return Bonds", RED)]:
    ax2.bar(x, y[c_], bottom=bottom, color=colr, label=c_)
    bottom += y[c_].values
ax2.set_ylabel("C$ bn issued"); ax2.grid(axis="y", color=GRID)
ax2.set_title("Long-term issuance by type (C$ bn)", fontsize=12.5)
ax2.legend(loc="upper left", fontsize=10.5)
ax2.set_xticks(range(1999, 2023, 3)); ax2.set_xlim(1998.4, 2022.6)
fig.text(0.01, 0.005, "Long-term = 9+ years to maturity at auction (10-year, 30-year, ultra-long, RRBs).\n2022 runs to the cancellation (3 Nov). Source: Bank of Canada auction results.",
         fontsize=8.5, color=SLATE)
fig.tight_layout(rect=(0, 0.045, 1, 1))
fig.savefig(FIG / "rrb_share_longterm_issuance.png", dpi=300); fig.savefig(FIG / "rrb_share_longterm_issuance.pdf")
print(y.round(1).to_string())
