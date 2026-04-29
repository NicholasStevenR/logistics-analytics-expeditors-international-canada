"""
Expeditors International Canada -- Project 1
Chart Pair B: Trans-Pacific Ocean Rate (Contract vs. Spot) & Transit Time
Seed: 1054 | Run 10
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1054)
months = np.arange(1, 25)
contract = 2750 + rng.normal(0, 55, 24)
spot     = 2900 + rng.normal(0, 180, 24)
spot[8]  = 4600; spot[9] = 4100; spot[20] = 4200
contract = np.clip(contract, 2400, 3200); spot = np.clip(spot, 2600, 5000)
transit = 25.8 + rng.normal(0, 0.7, 24)
transit[0] = 27.8; transit[12] = 29.3; transit[8] = 27.1
transit = np.clip(transit, 22, 32)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.plot(months, contract, color=TEAL, lw=2, marker='o', markersize=4, label='Contract rate')
ax1.plot(months, spot, color=RED, lw=2, marker='s', markersize=4, ls='--', label='Spot rate')
ax1.fill_between(months, contract, spot, where=(spot > contract), alpha=0.12, color=RED, label='Spot premium')
ax1.annotate('Sept Y1\nUSD 4,600/TEU\nBlank sailings', xy=(9, 4600), xytext=(11, 4750),
             arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=7.5)
ax1.annotate('Sept Y2\nUSD 4,200/TEU', xy=(21, 4200), xytext=(18, 4500),
             arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=7.5)
ax1.set_title("Trans-Pacific Ocean Rate -- Contract vs. Spot (USD/TEU)", color=NAVY, fontweight='bold', fontsize=10.5)
ax1.set_xlabel("Month", color=SLATE); ax1.set_ylabel("Rate (USD/TEU)", color=SLATE)
ax1.tick_params(colors=SLATE); ax1.legend(fontsize=8)
for sp in ax1.spines.values(): sp.set_edgecolor(SLATE)
bar_colors_tr = [RED if v > 28 else TEAL for v in transit]
ax2.bar(months, transit, color=bar_colors_tr, alpha=0.85, edgecolor=NAVY, linewidth=0.5)
ax2.axhline(26.0, color=AMBER, lw=1.5, ls='--', label='26-day target')
ax2.axhline(28.0, color=RED,   lw=1.0, ls=':',  label='28-day threshold')
ax2.set_ylim(20, 34)
ax2.annotate('Jan Y2\n29.3 days\nWinter port', xy=(13, 29.3), xytext=(15.5, 31),
             arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=7.5)
ax2.set_title("Monthly Average Transit Time vs. 26-Day Target", color=NAVY, fontweight='bold', fontsize=10.5)
ax2.set_xlabel("Month", color=SLATE); ax2.set_ylabel("Transit Time (days)", color=SLATE)
ax2.tick_params(colors=SLATE); ax2.legend(fontsize=8)
for sp in ax2.spines.values(): sp.set_edgecolor(SLATE)
plt.suptitle("Expeditors International Canada -- Trans-Pacific Ocean Rate & Transit Time Performance",
             color=NAVY, fontweight='bold', fontsize=11, y=1.01)
plt.tight_layout()
out = os.path.join(os.path.dirname(__file__), "chart_p1.png")
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("Saved:", out)
