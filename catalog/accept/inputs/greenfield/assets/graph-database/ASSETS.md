# graph-database fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated network of 3,000 Person and Company nodes and 9,000 OWNS, PAID and WORKS_AT edges, each with two or three properties. |
| 2 | A generated graph of 20,000 nodes and 60,000 edges saved to a data folder. |
| 3 | Generated comma-separated files of 20,000 node rows and 60,000 edge rows. Plus samples/openflights/: the real published airports table and routes table, unchanged, with their missing-value markers, quoted names containing commas and routes that name airports the airports table does not have. |
| 4 | A generated graph of 500 people, 300 companies and 4,000 OWNS and PAID edges, plus 10 sample pattern queries with expected row counts. Plus a generated ownership graph of 1,000 companies with chains up to 8 hops and 20 seeded circles. Plus samples/openflights/: the airports and routes graph loaded in the last session. |
| 5 | samples/openflights/: the real airports and routes tables, unchanged. Plus a generated folder under scratch/ of 50 malformed table files, one fault each, with a note beside each of how many good rows it holds. |
| 6 | A generated graph of 2,000 people, 1,000 companies, 5,000 OWNS edges and 50,000 PAID edges with amounts. Plus samples/openflights/: the airports and routes graph, for totals checked against a separate count over the two tables. |
| 7 | A generated graph of 5,000 nodes plus a script of 50 batches of 20 changes each. |
| 8 | A saved set of 300 queries of every kind so far, run over the generated graphs and over the airports and routes graph loaded from samples/openflights/, each with its output recorded before the tidy-up. |
| 9 | A generated graph of 100,000 Person nodes with a name and a unique account number. Plus a generated graph of 50,000 nodes with very uneven label sizes (49,000 Person, 1,000 Company) and 8 sample queries. |
| 10 | A generated network of 200,000 nodes and one million edges where a few nodes have thousands of links and most have under ten. Plus a reference file of expected row counts for the twelve standard queries, worked out by a plain script. |
