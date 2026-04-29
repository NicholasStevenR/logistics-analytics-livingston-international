"""Livingston International - Project 1: CUSMA/CETA Rules of Origin Utilization — HS Classification & FTA Duty Analysis | Seed 1008"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

rng = np.random.default_rng(1008)
NAVY  = "#1B3A5C"
TEAL  = "#00897B"
AMBER = "#FF8F00"
RED   = "#C62828"
LGREY = "#F5F5F5"
SLATE = "#546E7A"

# --- Top 10 HS chapters for Livingston's customs brokerage portfolio ---
hs_chapters = [
    "Ch.87\nVehicles",    "Ch.84\nMachinery",   "Ch.85\nElectrical",
    "Ch.62\nWoven App.",  "Ch.94\nFurniture",    "Ch.73\nIron/Steel",
    "Ch.39\nPlastics",    "Ch.95\nToys/Sports",  "Ch.64\nFootwear",
    "Ch.42\nLeather"
]
import_volumes = rng.integers(350, 2500, 10)
import_volumes[0] = 2420
import_volumes[1] = 1850
import_volumes[2] = 1680

# --- FTA preferential tariff utilization vs. eligible rate ---
fta_eligible_pct = [0.95, 0.88, 0.92, 0.73, 0.84, 0.91, 0.78, 0.65, 0.70, 0.60]
fta_utilized_pct = [0.81, 0.76, 0.83, 0.52, 0.71, 0.80, 0.61, 0.44, 0.53, 0.38]
categories = ["Vehicles","Machinery","Electrical","Woven App.","Furniture",
               "Iron/Steel","Plastics","Toys","Footwear","Leather"]

fig, axes = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)

# --- Left subplot: Import volume by HS chapter ---
ax1 = axes[0]
ax1.set_facecolor(LGREY)
bars = ax1.barh(hs_chapters, import_volumes, color=NAVY, alpha=0.80, height=0.65)
bars[0].set_color(TEAL)
bars[1].set_color(TEAL)
ax1.set_title("Top 10 HS Chapters - Livingston International Import Portfolio", fontsize=10, color=NAVY, fontweight="bold")
ax1.set_xlabel("Annual Shipment Volume", fontsize=9, color=SLATE)
ax1.set_ylabel("HS Chapter", fontsize=9, color=SLATE)
for bar, val in zip(bars, import_volumes):
    ax1.text(val + 20, bar.get_y() + bar.get_height()/2, str(val),
             va="center", fontsize=7.5, color=NAVY)
ax1.grid(axis="x", alpha=0.30, color=SLATE)
ax1.tick_params(axis="y", labelsize=7.5)

# --- Right subplot: FTA eligible vs. utilized ---
ax2 = axes[1]
ax2.set_facecolor(LGREY)
x_pos = np.arange(len(categories))
width = 0.38
ax2.bar(x_pos - width/2, [v * 100 for v in fta_eligible_pct], width,
        color=NAVY, alpha=0.80, label="FTA Eligible (%)")
ax2.bar(x_pos + width/2, [v * 100 for v in fta_utilized_pct], width,
        color=TEAL, alpha=0.80, label="FTA Utilized (%)")
ax2.set_title("CUSMA/CETA Preferential Tariff Utilization vs. Eligible Rate", fontsize=10, color=NAVY, fontweight="bold")
ax2.set_xlabel("Commodity Category", fontsize=9, color=SLATE)
ax2.set_ylabel("Percentage of Shipments", fontsize=9, color=SLATE)
ax2.set_xticks(x_pos)
ax2.set_xticklabels(categories, rotation=40, ha="right", fontsize=7.5, color=SLATE)
ax2.legend(fontsize=8)
ax2.set_ylim(0, 105)
ax2.grid(axis="y", alpha=0.30, color=SLATE)
ax2.annotate("21 pt gap\nutilization\nopportunity", xy=(3, fta_utilized_pct[3]*100), xytext=(5, 45),
             arrowprops=dict(arrowstyle="->", color=RED), fontsize=7.5, color=RED)

plt.tight_layout(pad=1.2)
plt.savefig(os.path.join(os.path.dirname(__file__), "chart_p1.png"), dpi=150, bbox_inches="tight")
plt.close()
print("chart_p1.png saved.")
