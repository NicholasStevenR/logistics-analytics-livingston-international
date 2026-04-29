"""Livingston International - Project 2: CBSA AMPS Penalty Rate & Customs Compliance Monitoring | Seed 1009"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

rng = np.random.default_rng(1009)
NAVY  = "#1B3A5C"
TEAL  = "#00897B"
AMBER = "#FF8F00"
RED   = "#C62828"
LGREY = "#F5F5F5"
SLATE = "#546E7A"

n_months = 24
months = np.arange(1, n_months + 1)
month_labels = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"] * 2

# --- CBSA Customs Release Rate ---
release_rate = rng.normal(0.965, 0.018, n_months)
release_rate = np.clip(release_rate, 0.90, 0.995)
release_rate[2]  = 0.924   # Q1 year-end filing spike
release_rate[14] = 0.918   # new client onboarding dip

# --- CBSA AMPS Penalty Flag Rate ---
amps_rate = rng.normal(0.018, 0.007, n_months)
amps_rate = np.clip(amps_rate, 0.004, 0.055)
amps_rate[2]  = 0.048   # correlated with release dip
amps_rate[3]  = 0.038   # elevated
amps_rate[4]  = 0.021   # resolved after corrective action
amps_rate[14] = 0.041   # second client spike
amps_rate[15] = 0.028   # recovery

fig, axes = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)

# --- Left subplot: CBSA Release Rate ---
ax1 = axes[0]
ax1.set_facecolor(LGREY)
ax1.plot(months, release_rate * 100, color=TEAL, linewidth=2.2, marker="o", markersize=4, label="Release Rate %")
ax1.axhline(97.0, color=NAVY, linewidth=1.8, linestyle="--", label="Livingston Target: 97%")
ax1.fill_between(months, 0, 93, alpha=0.10, color=RED, label="Critical Zone (<93%)")
ax1.set_title("Monthly CBSA Customs Release Rate (%) - Livingston International", fontsize=10, color=NAVY, fontweight="bold")
ax1.set_xlabel("Month", fontsize=9, color=SLATE)
ax1.set_ylabel("Release Rate (%)", fontsize=9, color=SLATE)
ax1.set_xticks(months[::2])
ax1.set_xticklabels(month_labels[::2], fontsize=7, color=SLATE)
ax1.set_ylim(88, 100)
ax1.annotate("Client\nonboarding\ndip", xy=(15, release_rate[14]*100), xytext=(17, 92.5),
             arrowprops=dict(arrowstyle="->", color=AMBER), fontsize=7.5, color=AMBER)
ax1.legend(fontsize=8)
ax1.grid(alpha=0.30, color=SLATE)
ax1.set_xlim(0.5, 24.5)

# --- Right subplot: AMPS Penalty Flag Rate ---
ax2 = axes[1]
ax2.set_facecolor(LGREY)
ax2.plot(months, amps_rate * 100, color=RED, linewidth=2.0, marker="s", markersize=4, label="AMPS Flag Rate %")
ax2.axhline(2.0, color=NAVY, linewidth=1.8, linestyle="--", label="Target: 2.0%")
ax2.fill_between(months, 3.5, 6.0, alpha=0.10, color=RED, label="High AMPS Risk Zone")
ax2.axvline(4.5, color=TEAL, linewidth=1.5, linestyle=":", alpha=0.85)
ax2.text(4.8, 4.8, "Corrective\nprotocol\nactivated", fontsize=7, color=TEAL)
ax2.axvline(15.5, color=TEAL, linewidth=1.5, linestyle=":", alpha=0.85)
ax2.text(15.8, 4.5, "Protocol\nactivated", fontsize=7, color=TEAL)
ax2.set_title("CBSA AMPS Penalty Flag Rate (%) - Monthly Trend", fontsize=10, color=NAVY, fontweight="bold")
ax2.set_xlabel("Month", fontsize=9, color=SLATE)
ax2.set_ylabel("AMPS Flag Rate (%)", fontsize=9, color=SLATE)
ax2.set_xticks(months[::2])
ax2.set_xticklabels(month_labels[::2], fontsize=7, color=SLATE)
ax2.set_ylim(0, 6.5)
ax2.legend(fontsize=8)
ax2.grid(alpha=0.30, color=SLATE)
ax2.set_xlim(0.5, 24.5)

plt.tight_layout(pad=1.2)
plt.savefig(os.path.join(os.path.dirname(__file__), "chart_p2.png"), dpi=150, bbox_inches="tight")
plt.close()
print("chart_p2.png saved.")
