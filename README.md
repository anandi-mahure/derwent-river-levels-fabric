# River Derwent Levels on Microsoft Fabric

River level readings from the Environment Agency API, loaded into a Fabric Lakehouse, modelled in a Warehouse and reported in Power BI.

**Status: in progress.** The design, test data and tests are in place. The pipeline is not built yet, so there are no results here. Numbers will be added only after they are measured.

## The question

Which stations on the Derbyshire Derwent are higher than normal for them, and how fresh is the reading behind that answer?

## Planned design

```
Environment Agency API
        |   Data Factory pipeline, on a schedule
        v
Lakehouse files      raw JSON, never edited
        |   PySpark notebook
        v
Lakehouse tables     one row per reading; bad rows set aside with a reason
        |   T-SQL
        v
Warehouse            star schema
        |
        v
Power BI             level against normal, and data freshness
```

## Progress

| Milestone | Delivers | Status |
| --- | --- | --- |
| 1. Ingest | API to raw files, one station and then six | Not started |
| 2. Clean | Checked Delta table, one row per reading | Not started |
| 3. Incremental | Only new readings, on a schedule | Not started |
| 4. Model | T-SQL star schema and load procedure | Not started |
| 5. Report | Power BI report and a failure test | Not started |

What "done" means for each one is in [`docs/milestones.md`](docs/milestones.md).

## Three things about this data

- **There is more than one River Derwent.** Filtering on river name returns 26 stations across Derbyshire, Yorkshire, Cumbria and the North East. Only 6 are in the Derbyshire Derwent catchment, so the filter has to use the catchment.
- **Readings arrive late and in batches.** A reading is taken about every 15 minutes, but often sent once or twice a day. "Latest" is not the same as "now".
- **A reading can have no value.** The API leaves the field out rather than sending a null.

Sources and limits are in [`docs/data-source.md`](docs/data-source.md).

## Repository

| Folder | What it holds |
| --- | --- |
| [`src/river_levels/`](src/river_levels) | Logic that can be tested without Fabric |
| [`tests/`](tests) | The rules each function must meet |
| [`pipelines/`](pipelines) | Data Factory pipeline exports |
| [`notebooks/`](notebooks) | Fabric PySpark notebooks |
| [`sql/`](sql) | T-SQL for the Warehouse |
| [`docs/`](docs) | Data source, data model, decisions, milestones |

## Run the tests

Needs Python 3.10 to 3.12 and Java 17.

```bash
pip install -r requirements.txt
pytest
```

The tests were written before the code. A test for a function that is not built yet shows as `xfailed`. Once the function works, the test fails until its marker is removed, so progress cannot be overstated.

## Data licence

This uses Environment Agency flood and river level data from the real-time data API (Beta), under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). It is a portfolio project and must not be used for flood warnings.

---

Anandi Mahure. [Portfolio](https://anandi-mahure.netlify.app) | [LinkedIn](https://www.linkedin.com/in/anandi-mahure/)
