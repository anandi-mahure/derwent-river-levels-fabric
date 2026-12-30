# Data source

[Environment Agency real-time flood-monitoring API](https://environment.data.gov.uk/flood-monitoring/doc/reference). Open data, no registration or key.

## Endpoints used

| Need | Path |
| --- | --- |
| Stations | `/id/stations?catchmentName=Derbyshire Derwent&riverName=River Derwent` |
| Readings for one station | `/id/stations/{station}/readings?since={time}&_sorted&_limit={n}` |

## Stations in scope

| Reference | Station | Town |
| --- | --- | --- |
| 4001 | Yorkshire Bridge | Thornhill |
| 4037 | Mytham Bridge | Bamford |
| 4043 | Chatsworth | Carlton Lees |
| 4011 | Matlock | Matlock Bath |
| 4085 | Derby City | Derby |
| 4067 | Church Wilne | Shardlow |

Some stations report more than one measure. Derby City reports level and flow. Yorkshire Bridge has two level measures.

## Limits that shape the design

| Limit | Effect |
| --- | --- |
| History covers about four weeks | Raw files must be kept, because old readings cannot be fetched again from this endpoint |
| `since` is not inclusive | Passing the last loaded time returns only later readings |
| `_sorted` defaults to 500 rows, and 10,000 is the maximum | A response that hits the limit may be cut short, so the run must stop |
| Readings arrive in batches, usually once or twice a day | The watermark must be kept per measure, not one for the whole run |
| Missing values are left out of the JSON | Read `value` as optional |
| Beta service with no service level guarantee | Retry, then fail with a clear message |

The Environment Agency asks users not to poll every station every 15 minutes. This project will run no more than a few times a day.
