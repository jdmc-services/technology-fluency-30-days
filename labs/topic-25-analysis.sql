-- SQLite practice on the synthetic rows only. Explain real duplicate resolution rules first.
CREATE TABLE raw_tickets (id TEXT, restore_minutes INTEGER);
INSERT INTO raw_tickets VALUES ('T01',20),('T02',100),('T02',100),('T03',NULL);
-- Exact duplicate elimination is justified only for the supplied fixture.
WITH cleaned AS (SELECT DISTINCT id, restore_minutes FROM raw_tickets)
SELECT COUNT(restore_minutes) AS valid_count,
       AVG(restore_minutes) AS mean_minutes,
       SUM(CASE WHEN restore_minutes IS NULL THEN 1 ELSE 0 END) AS missing_count
FROM cleaned;
