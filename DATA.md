# NYC taxi sample data dictionary

| Fields | Meaning |
| --- | --- |
| pickup, dropoff | Local timestamps used for reporting month and duration |
| passengers | Passenger count entered for the trip |
| distance, fare | Trip mileage and base fare in USD |
| payment | Payment type. Blank values are checked. |
| pickup_zone, dropoff_zone | Zone labels. A blank at either end is flagged. |
| color, pickup_borough | Grouping attributes |
| tip, tolls, total | Available USD monetary fields. The sum of visible components does not define one of the six rules. |

Exact source SHA-256: **08d6d71784dbaa2651fee37fc03389754194c05d72d2d19cbc2c799dea6ac09d**.

The sample is distributed by [seaborn-data](https://github.com/mwaskom/seaborn-data/blob/master/README.md) and attributed there to NYC TLC. The seaborn library’s software licence does not establish the licence for each dataset. This repository directs readers to the original files.
