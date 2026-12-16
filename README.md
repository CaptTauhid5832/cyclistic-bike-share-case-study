# Cyclistic Bike-Share Case Study
**Google Data Analytics Professional Certificate – Capstone (Track A, Case 1)**
Tools: Python (pandas, matplotlib)

---

## Summary
Annual members and casual riders use Cyclistic in very different ways. Members ride short, quick trips on weekdays at commuting hours. Casual riders take long, leisure rides, mostly on weekends and in the afternoon, starting near the lakefront and tourist sites. Marketing should present membership as the cheaper way to keep doing the rides casual riders already take, and reach them where and when they ride.

---

## 1. Ask
**Business task:** Find out how annual members and casual riders use Cyclistic bikes differently, so the marketing team can design a strategy to turn casual riders into annual members.

**Stakeholders:** Lily Moreno (Director of Marketing), the Cyclistic marketing analytics team, and the Cyclistic executive team.

**Question assigned to me:** How do annual members and casual riders use Cyclistic bikes differently?

---

## 2. Prepare
**Data source:** Divvy trip data, made public by Motivate International Inc. under its data licence agreement. The data is first-party, collected by the bike-share system itself, so it is reliable, original and cited.

**Files used:**
| File | Rows | Columns |
|---|---|---|
| Divvy_Trips_2019_Q1.csv | 365,069 | 12 |
| Divvy_Trips_2020_Q1.csv | 426,887 | 13 |

**Limits of the data:**
- It covers only January–March (winter), so total rides and the casual share are lower than in summer.
- It contains no personal information, so it is not possible to tell whether casual riders live in Chicago or have bought several single passes.
- The 2020 file dropped gender and birth year, so those were not used.

---

## 3. Process
Steps taken in Python:
1. **Matched column names.** The 2019 columns were renamed to the 2020 names (for example `trip_id` → `ride_id`, `start_time` → `started_at`, `usertype` → `member_casual`).
2. **Matched rider labels.** 2019 used "Subscriber" and "Customer"; these were changed to "member" and "casual".
3. **Kept shared columns** and stacked both quarters into one table.
4. **Added new fields:** `ride_length_min` (end time minus start time), `day_of_week`, `hour`, `month`, `year`.
5. **Removed bad data:** 3,767 rows where bikes were taken out of service at the "HQ QR" station for quality checks. This also removed all 210 rides with a zero or negative length.

**Result:** 788,189 clean rides.

---

## 4. Analyze

### Overall
| Rider type | Rides | Share of rides | Median ride | Rides over 30 min | Rides on weekends |
|---|---|---|---|---|---|
| Member | 720,312 | 91.4% | 8.5 min | 4.0% | 16.6% |
| Casual | 67,877 | 8.6% | 23.2 min | 35.5% | 47.3% |

The median is used instead of the mean because a small number of very long rentals (bikes kept for days) push the mean up. The mean is 89.5 minutes for casual riders, which does not describe a typical ride.

### Findings
1. **Casual riders ride almost three times longer.** Median ride is 23.2 minutes for casual riders against 8.5 minutes for members. More than a third of casual rides last over 30 minutes; only 4% of member rides do.
2. **Members ride on weekdays; casual riders ride on weekends.** Member rides fall by about half on Saturday and Sunday. Casual rides peak on Sunday (18,652) and Saturday (13,473), and nearly half of all casual rides (47.3%) happen at the weekend.
3. **Members ride at commuting hours.** Member rides peak at 8 am and 5 pm. Casual rides build through the day and peak between 1 pm and 4 pm, with no morning rush.
4. **They start from different places.** Members start near train stations and offices in the Loop (Canal St & Adams St, Clinton St & Washington Blvd). Casual riders start at the lakefront and visitor attractions (Streeter Dr & Grand Ave, Lake Shore Dr & Monroe St, Shedd Aquarium, Millennium Park).
5. **Casual riding is growing.** Casual rides almost doubled from Q1 2019 (23,163) to Q1 2020 (44,714). Member rides grew by about 11%.

---

## 5. Share

![Rides by day of week](1_rides_by_day.png)
*Members ride mostly on weekdays. Casual riders ride most on weekends.*

![Median ride length by day](2_median_ride_length_by_day.png)
*Casual rides are much longer every day of the week, and longest on Sunday.*

![Rides by hour](3_rides_by_hour.png)
*Members have morning and evening commute peaks. Casual riders ride in the afternoon.*

![Ride length distribution](4_ride_length_distribution.png)
*Most member rides are under 15 minutes. Casual rides are spread out to much longer times.*

**Top 5 start stations**
| Casual riders | Rides | Members | Rides |
|---|---|---|---|
| Streeter Dr & Grand Ave | 2,749 | Canal St & Adams St | 13,799 |
| Lake Shore Dr & Monroe St | 2,732 | Clinton St & Washington Blvd | 13,434 |
| Shedd Aquarium | 1,832 | Clinton St & Madison St | 12,891 |
| Millennium Park | 1,406 | Kingsbury St & Kinzie St | 8,720 |
| Michigan Ave & Oak St | 1,017 | Columbus Dr & Randolph St | 8,515 |

---

## 6. Act – Recommendations
1. **Launch a weekend or leisure membership.** Casual riders ride mostly on weekends and for long periods. A lower-priced weekend plan gives them an easy first step towards a full annual membership.
2. **Show the savings on long rides.** Casual riders pay by time and their rides are long. Use the app and the station screens to show how much a typical 25-minute weekend ride would cost with a membership compared with single passes.
3. **Target the lakefront and attractions.** Put membership offers at the top casual stations (Streeter Dr & Grand Ave, Lake Shore Dr & Monroe St, Shedd Aquarium, Millennium Park), and time digital ads for weekend afternoons.
4. **Run campaigns in spring and summer.** Casual riding is already growing in winter and will be much higher in warm months. That is the best time to convert riders.

**Next steps for further analysis:** Add the full 12 months of data to see seasonal patterns, and, if possible, link rides to anonymous rider IDs to find casual riders who ride often enough to save money with a membership.

---

## Files in this project
- `README.md` – this case study
- `cyclistic_analysis.py` – full cleaning and analysis code
- `summary_by_rider_type.csv`, `rides_by_day.csv`, `rides_by_hour.csv`, `top_casual_stations.csv`, `top_member_stations.csv` – result tables
- Chart images (`1_` to `4_` .png)

To run the code, put the two Divvy CSV files in a folder named `raw` and run:
```
python cyclistic_analysis.py raw output
```
