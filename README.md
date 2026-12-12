# Taxi Trip Data Quality Assessment

Catch trip records that could distort reporting, from impossible durations to missing pickup zones.

![Published taxi data quality dashboard with audit counts and reporting readiness](assets/dashboard.jpg)

**Data quality · SQL and Power BI · New York City, March 2019 sample**

[Website case study](https://aalaklabi.com/en/work/taxi-data-quality/) · [Interactive dashboard](https://aalaklabi.com/dashboards/taxi-data-quality/)

Flags can be compared by taxi colour and pickup borough.

The six rules flag **214 of 6,433** records. **96.67%** pass. A single record can fail more than one rule.

| Rule | Condition | Rows |
| --- | --- | ---: |
| No passengers | Passenger count equals zero | 96 |
| Distance/fare conflict | Zero distance and a positive fare | 51 |
| Zone missing | Pickup or drop-off zone is blank | 50 |
| Payment missing | Payment type is blank | 44 |
| Invalid duration | Drop-off occurs at or before pickup | 6 |
| Out-of-scope pickup | Pickup is outside March 2019 | 1 |

The row grain is one trip. The reporting fact groups trip and rule counts by colour and pickup borough. Readiness equals passing trips ÷ all trips in the current selection.

## Reproduce

Download the [exact seaborn sample](https://raw.githubusercontent.com/mwaskom/seaborn-data/de49440879bea4d563ccefe671fd7584cba08983/taxis.csv) and run:

~~~sh
python reproduce.py /path/to/taxis.csv
~~~

The script validates the source checksum, applies the rules, and prints cohort totals. SQL equivalent for the duration rule with timestamp columns:

~~~sql
CASE WHEN dropoff <= pickup THEN 1 ELSE 0 END AS nonpositive_duration
~~~

The data is a teaching subset of TLC records. Non-itemized surcharges limit fare-component reconciliation, so that diagnostic is outside the six-rule pass count. Trip rows and timestamps are available upstream.

[Data dictionary and provenance](DATA.md) · [NYC TLC public data](https://home4.nyc.gov/site/tlc/about/raw-data.page)
