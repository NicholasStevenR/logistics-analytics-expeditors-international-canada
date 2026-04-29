"""
Expeditors International Canada -- Project 2
Chart Pair F: Cargo Insurance Claim Rate & Loss Ratio by Mode
Seed: 1055 | Run 10
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1055)
months = np.arange(1, 25)
claim_rate = 2.1 + rng.normal(0, 0.28, 24)
claim_rate[10] = 4.7; claim_rate[11] = 3.8; claim_rate[22] = 4.3
claim_rate = np.clip(claim_rate, 0.7, 6.0)
modes = ['Air', 'Ocean FCL', 'LCL', 'Road']
actual_lr = [0.67, 0.38, 0.56, 0.48]; target_lr = [0.62, 0.44, 0.52, 0.50]
x_lr = np.arange(len(modes))
bar_colors_lr = [RED if a > t else TEAL for a, t in zip(actual_lr, target_lr)]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.plot(months, claim_rate, color=TEAL, lw=2, marker='o', markersize=4, label='Claim Rate')
ax1.axhline(2.0, color=AMBER, lw=1.5, ls='--', label='2.0% ICC target')
ax1.axhline(4.5, color=RED,   lw=1.0, ls=':',  label='4.5% high-risk')
ax1.fill_between(months, 4.5, 7, alpha=0.10, color=RED)
ax1.set_ylim(0, 7)
ax1.annotate('Nov Y1\n4.7%\nHoliday cargo', xy=(11, 4.7), xytext=(13.5, 5.3),
             arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=7.5)
ax1.annotate('Nov Y2\n4.3%\nHoliday cargo', xy=(23, 4.3), xytext=(20, 5.2),
             arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=7.5)
ax1.set_title("Monthly Cargo Claim Rate vs. 2.0% ICC Target", color=NAVY, fontweight='bold', fontsize=10.5)
ax1.set_xlabel("Month", color=SLATE); ax1.set_ylabel("Claim Rate (%)", color=SLATE)
ax1.tick_params(colors=SLATE); ax1.legend(fontsize=8)
for sp in ax1.spines.values(): sp.set_edgecolor(SLATE)
ax2.bar(x_lr - 0.2, actual_lr, 0.35, color=bar_colors_lr, alpha=0.85, edgecolor=NAVY, linewidth=0.5, label='Actual')
ax2.bar(x_lr + 0.2, target_lr, 0.35, color=SLATE, alpha=0.5, edgecolor=NAVY, linewidth=0.5, label='Target')
ax2.plot(x_lr, target_lr, color=AMBER, lw=1.5, ls='--', marker='D', markersize=5, label='Target line')
ax2.set_xticks(x_lr); ax2.set_xticklabels(modes, color=SLATE)
ax2.set_ylim(0, 1.0)
for i, (a, t) in enumerate(zip(actual_lr, target_lr)):
    lbl = str(a) + (' >' if a > t else ' <')
    ax2.text(i - 0.2, a + 0.02, lbl, ha='center', fontsize=8, color=RED if a > t else TEAL)
ax2.set_title("Loss Ratio by Transport Mode vs. Target", color=NAVY, fontweight='bold', fontsize=10.5)
ax2.set_xlabel("Mode", color=SLATE); ax2.set_ylabel("Loss Ratio", color=SLATE)
ax2.tick_params(colors=SLATE); ax2.legend(fontsize=8)
for sp in ax2.spines.values(): sp.set_edgecolor(SLATE)
plt.suptitle("Expeditors International Canada -- Cargo Insurance Claim Rate & Loss Ratio by Mode",
             color=NAVY, fontweight='bold', fontsize=11, y=1.01)
plt.tight_layout()
out = os.path.join(os.path.dirname(__file__), "chart_p2.png")
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("Saved:", out)
