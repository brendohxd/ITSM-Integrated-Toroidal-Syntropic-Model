import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

paper = Path(__file__).resolve().parent
source = paper.parents[1] / "Analysis/Lensing/T3Illusion/outputs/static_t3_v1/images.csv"
with source.open(newline="") as handle:
    rows = list(csv.DictReader(handle))
assert len(rows) == 19
lon = [float(row["longitude_deg"]) for row in rows]
lat = [float(row["latitude_deg"]) for row in rows]
time = [float(row["lookback_Lref_over_c"]) for row in rows]
direct, = [i for i, row in enumerate(rows) if all(row[f"n{axis}"] == "0" for axis in "xyz")]
fig, ax = plt.subplots(figsize=(7.0, 3.4), layout="constrained")
points = ax.scatter(lon, lat, c=time, cmap="viridis", s=38, edgecolors="#17212d", linewidths=0.4)
ax.scatter(lon[direct], lat[direct], facecolors="none", edgecolors="black", s=115, linewidths=1.2)
ax.set(xlim=(-185, 185), ylim=(-92, 92), xticks=range(-180,181,60), yticks=range(-90,91,30),
       xlabel="Longitude (degrees)", ylabel="Latitude (degrees)")
ax.grid(alpha=0.24)
ax.set_axisbelow(True)
fig.colorbar(points, ax=ax, label="Lookback time in units of Lref/c")
fig.savefig(paper / "T3_Static_Image_Catalogue_v0.7.2.pdf",
            metadata={"CreationDate": None, "ModDate": None})
