# Decisions

Each entry says what was chosen, what was rejected and why.

## 1. Filter by catchment, not river name

River name alone returns 26 stations in four parts of England. Adding the catchment leaves the 6 on the Derbyshire Derwent.

## 2. Keep raw responses unchanged

The API holds about four weeks of readings. If a cleaning rule turns out to be wrong, the raw file is the only way to rebuild older data.

## 3. One watermark per measure

Stations report at different times. With one watermark for the whole run, a station that reports late would have its readings skipped.

## 4. Set bad rows aside, do not delete them

A deleted row cannot be counted or explained. A rejected row with a reason can.

## 5. Stop when a response hits the row limit

A full page may have been cut short. Loading it and moving the watermark would lose the missing readings without any error.

## Open

- Lakehouse only, or Lakehouse and Warehouse? To be reviewed after milestone 4.
- How is "normal" defined with a short history? To be decided before milestone 5.
