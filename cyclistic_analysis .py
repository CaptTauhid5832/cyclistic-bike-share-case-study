"""
Cyclistic Bike-Share Case Study - Google Data Analytics Capstone
Question: How do annual members and casual riders use Cyclistic bikes differently?
Data: Divvy_Trips_2019_Q1.csv and Divvy_Trips_2020_Q1.csv (Motivate International Inc. licence)
"""
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAW = sys.argv[1] if len(sys.argv) > 1 else "raw"
OUT = sys.argv[2] if len(sys.argv) > 2 else "output"

# ---------- PREPARE: load ----------
q1_2019 = pd.read_csv(f"{RAW}/Divvy_Trips_2019_Q1.csv")
q1_2020 = pd.read_csv(f"{RAW}/Divvy_Trips_2020_Q1.csv")
print("Raw rows 2019:", len(q1_2019), " 2020:", len(q1_2020))

# ---------- PROCESS: make 2019 columns match 2020 ----------
q1_2019 = q1_2019.rename(columns={
    "trip_id": "ride_id",
    "bikeid": "rideable_type",
    "start_time": "started_at",
    "end_time": "ended_at",
    "from_station_name": "start_station_name",
    "from_station_id": "start_station_id",
    "to_station_name": "end_station_name",
    "to_station_id": "end_station_id",
    "usertype": "member_casual",
})
q1_2019["ride_id"] = q1_2019["ride_id"].astype(str)
q1_2019["rideable_type"] = q1_2019["rideable_type"].astype(str)

# Keep only columns both years share (2020 dropped gender, birthyear, tripduration)
cols = ["ride_id", "rideable_type", "started_at", "ended_at",
        "start_station_name", "start_station_id",
        "end_station_name", "end_station_id", "member_casual"]
trips = pd.concat([q1_2019[cols], q1_2020[cols]], ignore_index=True)

# Same labels in both years
trips["member_casual"] = trips["member_casual"].replace(
    {"Subscriber": "member", "Customer": "casual"})

# Dates and derived fields
trips["started_at"] = pd.to_datetime(trips["started_at"])
trips["ended_at"] = pd.to_datetime(trips["ended_at"])
trips["ride_length_min"] = (trips["ended_at"] - trips["started_at"]).dt.total_seconds() / 60
trips["year"] = trips["started_at"].dt.year
trips["month"] = trips["started_at"].dt.month
trips["day_of_week"] = trips["started_at"].dt.day_name()
trips["hour"] = trips["started_at"].dt.hour

# Remove bad data: bikes taken out of service at HQ, and negative / zero ride times
before = len(trips)
hq = trips["start_station_name"] == "HQ QR"
bad_time = trips["ride_length_min"] <= 0
trips = trips[~hq & ~bad_time].copy()
print(f"Removed {before - len(trips)} rows (HQ QR: {hq.sum()}, ride length <= 0: {bad_time.sum()})")
print("Clean rows:", len(trips))

# ---------- ANALYZE ----------
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
trips["day_of_week"] = pd.Categorical(trips["day_of_week"], categories=days, ordered=True)

summary = trips.groupby("member_casual")["ride_length_min"].agg(
    rides="count", mean="mean", median="median", max="max").round(1)
summary["share_pct"] = (summary["rides"] / summary["rides"].sum() * 100).round(1)
print("\nSummary by rider type:\n", summary)

by_day = trips.groupby(["member_casual", "day_of_week"], observed=True)["ride_length_min"].agg(
    rides="count", median="median").round(1).reset_index()
print("\nBy day:\n", by_day)

by_hour = trips.groupby(["member_casual", "hour"]).size().unstack(0)
weekend = trips["day_of_week"].isin(["Saturday", "Sunday"])
weekend_share = (trips[weekend].groupby("member_casual").size()
                 / trips.groupby("member_casual").size() * 100).round(1)
print("\nWeekend share of rides (%):\n", weekend_share)

long_share = (trips[trips["ride_length_min"] > 30].groupby("member_casual").size()
              / trips.groupby("member_casual").size() * 100).round(1)
print("\nRides over 30 minutes (%):\n", long_share)

by_year = trips.groupby(["year", "member_casual"]).size().unstack()
print("\nRides by year:\n", by_year)

top_casual = trips[trips.member_casual == "casual"]["start_station_name"].value_counts().head(10)
top_member = trips[trips.member_casual == "member"]["start_station_name"].value_counts().head(10)
print("\nTop casual start stations:\n", top_casual)
print("\nTop member start stations:\n", top_member)

# Save tables
import os
os.makedirs(OUT, exist_ok=True)
summary.to_csv(f"{OUT}/summary_by_rider_type.csv")
by_day.to_csv(f"{OUT}/rides_by_day.csv", index=False)
by_hour.to_csv(f"{OUT}/rides_by_hour.csv")
top_casual.to_csv(f"{OUT}/top_casual_stations.csv")
top_member.to_csv(f"{OUT}/top_member_stations.csv")

# ---------- SHARE: charts ----------
COL = {"member": "#2a6fb0", "casual": "#e08a2c"}
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})

def save(fig, name):
    fig.tight_layout()
    fig.savefig(f"{OUT}/{name}.png", dpi=150)
    plt.close(fig)

# 1. Rides by day
pivot = by_day.pivot(index="day_of_week", columns="member_casual", values="rides")
fig, ax = plt.subplots(figsize=(8, 4.5))
pivot[["member", "casual"]].plot(kind="bar", ax=ax, color=[COL["member"], COL["casual"]], width=0.8)
ax.set_title("Number of rides by day of week (Q1 2019 + Q1 2020)")
ax.set_xlabel(""); ax.set_ylabel("Rides"); ax.legend(title="")
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
plt.xticks(rotation=0)
save(fig, "1_rides_by_day")

# 2. Median ride length by day
pivot = by_day.pivot(index="day_of_week", columns="member_casual", values="median")
fig, ax = plt.subplots(figsize=(8, 4.5))
pivot[["member", "casual"]].plot(kind="bar", ax=ax, color=[COL["member"], COL["casual"]], width=0.8)
ax.set_title("Median ride length by day of week")
ax.set_xlabel(""); ax.set_ylabel("Minutes"); ax.legend(title="")
plt.xticks(rotation=0)
save(fig, "2_median_ride_length_by_day")

# 3. Share of each group's rides by hour
share_hour = by_hour / by_hour.sum() * 100
fig, ax = plt.subplots(figsize=(8, 4.5))
for g in ["member", "casual"]:
    ax.plot(share_hour.index, share_hour[g], marker="o", ms=3, color=COL[g], label=g)
ax.set_title("When rides start: share of each group's rides by hour")
ax.set_xlabel("Hour of day"); ax.set_ylabel("% of group's rides"); ax.set_xticks(range(0, 24, 2))
ax.legend(title="")
save(fig, "3_rides_by_hour")

# 4. Ride length distribution (0-60 min)
fig, ax = plt.subplots(figsize=(8, 4.5))
for g in ["member", "casual"]:
    d = trips.loc[(trips.member_casual == g) & (trips.ride_length_min <= 60), "ride_length_min"]
    ax.hist(d, bins=60, density=True, alpha=0.55, color=COL[g], label=g)
ax.set_title("Ride length distribution (rides up to 60 minutes)")
ax.set_xlabel("Minutes"); ax.set_ylabel("Density"); ax.legend(title="")
save(fig, "4_ride_length_distribution")

trips.to_csv(f"{OUT}/cyclistic_q1_2019_2020_clean.csv", index=False)
print("\nDone. Outputs in", OUT)
