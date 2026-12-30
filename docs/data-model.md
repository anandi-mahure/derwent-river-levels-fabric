# Data model

## Lakehouse

| Table | One row is | Notes |
| --- | --- | --- |
| `readings` | One measure at one time | Unique on `measure_id` and `reading_at` |
| `readings_rejected` | One reading that failed a rule | Keeps the original values and adds `reason` |
| `watermarks` | One measure | Latest `reading_at` loaded |

### Rejection rules

| Reason | Rule |
| --- | --- |
| `missing_value` | No value in the API response |
| `future_reading` | `reading_at` is later than the time of the run |

There is no rule for negative levels. Some stations measure against a local datum, so a level below zero can be real.

## Warehouse

| Table | One row is | Key columns |
| --- | --- | --- |
| `fact_reading` | One measure at one time | `date_key`, `measure_key`, `reading_at`, `value` |
| `dim_measure` | One measure at a station | `measure_key`, `measure_id`, station, town, parameter, unit |
| `dim_date` | One day | `date_key`, date, month, year |

Level and flow are in different units. They share a fact table, so every report total must be filtered to one parameter.
