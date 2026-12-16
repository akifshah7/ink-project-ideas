# incremental-materialised-view-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated definitions file with 4 tables (integer, decimal, text, date and boolean columns, some nullable) and 12 single-table views; a seeded change stream of 2,000 batches totalling 200,000 row changes, about 6 MB as text, with a mix of inserts, deletes and updates. |
| 2 | Generated orders (100,000 rows), customers (10,000), items (300,000 small rows) and products (5,000) tables with skewed keys, so that a few customers have thousands of orders; 15 join views of two to four tables; a stream of 1,000 batches totalling 100,000 changes across all four tables. |
| 3 | A seeded generator of 500 random schemas with 2 to 5 small tables and 3 to 8 filter and join views each, and for each a stream of 200 batches of 1 to 50 changes over small key ranges so that collisions, duplicates and re-inserts are frequent; all generated and checked in memory. |
| 4 | The orders, customers, items and products tables from the join session; 20 grouped views including revenue per customer per month over a three-table join, largest order per customer, and distinct products per region; a stream of 1,000 batches totalling 100,000 changes, a third of them deletes. |
| 5 | The join and grouping schema with its 35 views; a stream of 2,000 batches; and a kill harness that stops the process at 300 seeded points, including halfway through a record, between a record and its acknowledgement, and during a checkpoint. Store folders stay under 20 MB and are deleted between runs. |
| 6 | Generated upsert feeds for the four tables, 300,000 lines in files of at most 6 MB, with repeated keys, quoted fields containing separators and line breaks, and removals of keys that may not exist; the same history expressed in the original batch format for comparison; and 12 store folders saved by the previous session's build. |
| 7 | A generated parts table of 20,000 assemblies with 60,000 contains-links up to 12 levels deep; a generated links graph of 5,000 nodes and 20,000 edges with many cycles; recursive views for all sub-parts, reachability and shortest hop count; streams of 2,000 single-edge inserts and deletes for each. |
| 8 | Tables and change stream generated in memory from a seed for the measurement, with the durable store written to a scratch/ folder that stays under 25 MB through checkpointing and is deleted after the run; a dump checksum of every view taken at the end for comparison. |
| 9 | The full schema and a stream of 2,000 batches; eight scripted subscribers that each keep their own copy of one view by applying the delivered changes to a file under scratch/, some of which are stopped and restarted at seeded points, and one that deliberately reads slowly. |
| 10 | The whole test suite; 60 saved streams with the change lines every view emitted for every batch and the final dumps, recorded under scratch/ before the tidy-up, about 15 MB; 20 store folders from earlier builds; and the throughput measurement of the speed session. |
