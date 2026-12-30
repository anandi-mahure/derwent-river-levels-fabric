# Milestones

A milestone is done when every check passes and the evidence is in the repository.

## 1. Ingest

- [ ] `ingest.py` passes its tests
- [ ] Data Factory pipeline copies one station to raw files
- [ ] The same pipeline loops over all six stations from a list
- [ ] Each file path includes the station and the load time
- [ ] Pipeline exported to `pipelines/`

**Record:** files and readings landed, run time.

## 2. Clean

- [ ] `clean.py` passes its tests
- [ ] Notebook writes `readings` and `readings_rejected`
- [ ] Rows read = rows kept + rows rejected + duplicates removed
- [ ] Notebook exported to `notebooks/`

**Record:** the four counts above.

## 3. Incremental

- [ ] `watermark.py` passes its tests
- [ ] Loads use a Delta MERGE
- [ ] Running twice in a row adds no duplicate readings
- [ ] Pipeline runs on a schedule, with a retry on the API call

**Record:** rows requested in a full load and in an incremental load.

## 4. Model

- [ ] Tables created in the Warehouse with T-SQL
- [ ] Stored procedure loads new readings and is safe to run again
- [ ] Row count matches the Lakehouse table
- [ ] Every fact row joins to both dimensions

**Record:** row counts on both sides.

## 5. Report

- [ ] Power BI report shows level against normal for each station
- [ ] Report shows the age of the latest reading
- [ ] Pipeline broken on purpose, with a screenshot of the failure and of the recovery
- [ ] README updated with measured results and limits
