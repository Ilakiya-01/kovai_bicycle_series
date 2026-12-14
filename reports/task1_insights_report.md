# Task 1: Fremont Bridge Bicycle Traffic EDA

## Dataset and data quality

This analysis covers hourly Fremont Bridge counter records from **1 January 2023 through 30 November 2026**, inclusive. After filtering the CSV, there are **34,320 hourly rows**. `Date` was parsed as a datetime, the count columns were converted to numeric values, and rows were sorted chronologically. `Total` is the analyzed count; West and East remain reference columns only.

There are **zero duplicate timestamps** and **zero missing timestamp rows** in the CSV's timezone-naive hourly grid. There are **15 missing `Total` readings**, and the same rows are blank in both sidewalk columns. A blank is unknown, not zero, so missing values were not filled.

Four missing readings are at 02:00 on **12 March 2023, 10 March 2024, 9 March 2025, and 8 March 2026**. These dates match Seattle's spring-forward calendar dates, so the notebook treats them as **likely daylight-saving clock-gap placeholders** and accepts each day's 23 valid hourly readings. This is an assumption: the source CSV and [City of Seattle dataset metadata](https://data.seattle.gov/api/views/65db-xm6k.json) do not explicitly identify a timezone. The source Date is a floating timestamp, which means timezone information is unspecified ([Socrata timestamp documentation](https://support.socrata.com/hc/en-us/articles/4403481607447-Working-with-Date-and-Time)).

The other **11 missing readings** are consecutive hours from **00:00 through 10:00 on 18 April 2023**. That is a counter outage, not one of the flagged spring-forward dates. Its daily total remains missing; no mean, median, carry-forward, or interpolation was used.

The daily table contains **1,430 calendar dates**. It has **1,429 accepted daily totals**: normal days with 24 valid readings and the four flagged likely-DST dates with 23. **18 April 2023** is the only incomplete date and is excluded from daily comparisons and averages.

## Main numerical findings

- The **34,305 observed hourly counts** have a mean of **118.0**, median of **74**, and range of **0 to 951** crossings. There are **485 recorded zero-count hours** and no negative counts.
- Accepted daily totals average **2,832.5 crossings** (median **2,723**); the range is **0 to 6,755**.
- Complete weekdays average **3,149.5 crossings per day**, compared with **2,041.7** on weekends, a difference of **1,107.8 crossings per day**.
- **Tuesday** has the highest average daily traffic (**3,497.5**); **Sunday** has the lowest (**1,911.1**).
- The busiest average hour is **17:00** (**341.1 crossings**). Average counts are also high at 08:00 (**282.0**) and 16:00 (**281.0**); the lowest hourly average is 03:00 (**6.1**).
- **July** has the highest average daily total (**4,062.0**), while December has the lowest (**1,407.9**). December is represented by three years in this filtered data; other months are represented by four.
- The largest observed hourly count is **951**, at **17:00 on 28 May 2026**. The largest accepted daily total is **6,755**. High values were retained; size alone does not establish that a count is an error.

## Visual patterns and interpretation

The [daily traffic chart](../outputs/charts/daily_traffic_over_time.png) shows substantial day-to-day variation. The only excluded daily total is 18 April 2023; the four likely-DST days are included using their 23 available readings. The [28-day rolling average](../outputs/charts/rolling_average_28_day.png) and [weekly average chart](../outputs/charts/weekly_average_daily_traffic.png) smooth some daily variation and make broader movement easier to inspect.

The [weekday/weekend chart](../outputs/charts/weekday_vs_weekend.png) and [weekday chart](../outputs/charts/average_by_weekday.png) show higher average weekday counts than weekend counts, with Tuesday highest and Sunday lowest. The [hourly profile](../outputs/charts/average_by_hour.png) rises in the morning, falls later in the morning, and reaches its highest average at 17:00. The [monthly chart](../outputs/charts/monthly_traffic_pattern.png) shows higher average daily traffic from late spring through summer, peaking in July, followed by lower averages in autumn and winter. The [missing-reading chart](../outputs/charts/missing_hourly_readings.png) distinguishes the four likely DST placeholders from the 11 consecutive outage readings.

## Conclusion

Traffic varies by day of week, hour, and month. Weekday averages exceed weekend averages, the daily pattern has a pronounced late-afternoon peak, and July has the highest monthly average. These are descriptive patterns in this counter dataset, not explanations of why traffic changes. Missing observations remain explicitly missing; only the four likely DST dates use 23 readings, and the 18 April outage is excluded.
