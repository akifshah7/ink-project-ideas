# graph-database — Graph database

## Persona

Data analyst who tries each feature on generated networks of people, companies and payments and reports what the queries returned.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I am an analyst who explores connected records, people, companies, accounts and the links between them, and I need a local store built for following connections rather than joining tables. The hard parts are keeping millions of links on disk so that hopping from one record to its neighbours stays fast, answering 'how are these two connected' without wandering the whole graph, and keeping the data correct when changes are interrupted halfway. The product needs nodes and edges with properties, files that reopen safely, a pattern and path query language, indexes, totals and grouping, all-or-nothing changes, import and export, a query planner that explains itself, and proof that it holds up at a million edges.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Nodes, edges and properties** (add) | I want to create records (nodes) with a label such as Person or Company and named properties, and links (edges) between them with a type and their own properties, then look things up and walk from a node to its neighbours. Make a sample network of a few thousand nodes to try it on. | Looking up a node by id prints its label and properties, and its neighbour list equals the edges recorded for it in the generator's listing. | A generated network of 3,000 Person and Company nodes and 9,000 OWNS, PAID and WORKS_AT edges, each with two or three properties. | See S1 | None new |
| 2 | **Storage and reopen** (add) | Everything is lost when the program ends. Store the graph in files on disk so it reopens quickly, with neighbours reachable without loading the whole thing. | A new run reopens the folder, prints the same node and edge counts, and returns the same neighbours for 100 sampled nodes. | A generated graph of 20,000 nodes and 60,000 edges saved to a data folder. | See S2 | None new |
| 3 | **Pattern queries** (add) | Give me a query language where I describe a shape, such as a Person who OWNS a Company that PAID another Company, with conditions on properties, and get back every match. | The Person-OWNS-Company-PAID-Company query returns the same rows as a plain nested-loop script, and all 10 queries give their expected counts. | A generated graph of 500 people, 300 companies and 4,000 OWNS and PAID edges, plus 10 sample pattern queries with expected row counts. | See S3 | None new |
| 4 | **Path and shortest-path queries** (add) | The key question is 'how are these two connected?' Let me ask for links of variable length, such as OWNS between 1 and 5 hops, and for the shortest path between two nodes. | OWNS between 1 and 5 hops from a chosen company returns the set a plain depth-limited search gives, and the shortest path between two chosen nodes has the known length. | A generated ownership graph of 1,000 companies with chains up to 8 hops and 20 seeded circles. | See S4 | None new |
| 5 | **Indexes** (add) | Finding the starting node by scanning every record is too slow. Let me build indexes on properties so lookups by name or account number are immediate. | After building an index on account number, a lookup returns the right node and the printed number of records read is a handful rather than 100,000. | A generated graph of 100,000 Person nodes with a name and a unique account number. | See S5 | None new |
| 6 | **Aggregation** (add) | I need totals from query results: how many companies each person owns, total payments between each pair, the average, the largest, grouped however I choose. | Companies owned per person and total payments per pair match the totals from a plain script over the edge list. | A generated graph of 2,000 people, 1,000 companies, 5,000 OWNS edges and 50,000 PAID edges with amounts. | See S6 | None new |
| 7 | **Transactions** (add) | A batch of changes must be all or nothing. Give me begin, commit and roll back, with nothing half-done left behind if the program is killed in the middle. | A committed batch is fully there after reopen, and a rolled-back batch leaves node count, edge count and a content checksum unchanged. | A generated graph of 5,000 nodes plus a script of 50 batches of 20 changes each. | See S7 | None new |
| 8 | **Import and export** (add) | My data starts as tables. Load nodes and edges from comma-separated files in bulk, and export the graph or a query result back out. | After import the node and edge counts are 20,000 and 60,000, sampled records match their rows, and an exported query result has the expected row count. | Generated comma-separated files of 20,000 node rows and 60,000 edge rows. | See S8 | None new |
| 9 | **Query planner and explain** (add) | The same query can be run many ways. Choose a good way automatically, where to start and which direction to walk, and show me the plan with estimated and real row counts. | Each query prints a plan with estimated and real row counts per step and returns the same rows as a fixed plain plan. | A generated graph of 50,000 nodes with very uneven label sizes (49,000 Person, 1,000 Company) and 8 sample queries. | See S9 | None new |
| 10 | **Million-edge scale tests** (add) | Now prove it at size. Generate a realistic network with a million edges and uneven link counts, and report load time, file size and query times. | The run prints load time, file size and query times, and the stored edge count is exactly 1,000,000. | A generated network of 200,000 nodes and one million edges where a few nodes have thousands of links and most have under ten. | See S10 | None new |

## Session plans

### S1 — Nodes, edges and properties (add)

**Turn-1 intent:** I want to create records (nodes) with a label such as Person or Company and named properties, and links (edges) between them with a type and their own properties, then look things up and walk from a node to its neighbours. Make a sample network of a few thousand nodes to try it on.

**Fixtures:** A generated network of 3,000 Person and Company nodes and 9,000 OWNS, PAID and WORKS_AT edges, each with two or three properties.

**Hidden checks:** Looking up a node by id prints its label and properties, and its neighbour list equals the edges recorded for it in the generator's listing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support property values of text, whole numbers, decimals, true/false, dates, lists and missing, with clear rules for comparing different kinds. | A test stores each of the seven value kinds and reads it back equal, and a comparison table for mixed kinds prints the documented result for every pair. |
| If value kinds behave | Allow several labels on a node, several edges of the same or different types between the same pair, and an edge from a node to itself. | A node with two labels, a pair joined by three edges and a node linked to itself all read back with the right counts, 2, 3 and 1. |
| If repeated edges and self-links work | Deleting a node must either refuse while edges are attached or remove them too, at my choice, never leaving a dangling edge. | Deleting a linked node in refuse mode prints a refusal, in cascade mode removes it and its edges, and a full scan afterwards finds no edge with a missing end. |
| Once deletes are clean | Walk neighbours by direction and edge type, and report the count of links per node for the whole sample with the top ten. | Walks by direction and edge type match the generator's listing on 100 nodes, and the top ten by link count match a plain count over the edge list. |
| If neighbour walks are right | Let me declare rules, such as every Person must have a name and account numbers must be unique, and refuse changes that break them. | Adding a Person without a name and a second node with an existing account number are both refused with the rule named, and the graph is unchanged. |
| Once the rules are enforced | Add commands that summarise the graph: counts per label and edge type, and which properties appear on each. | The summary prints counts per label and per edge type that sum to 3,000 and 9,000, with the property names seen on each. |

### S2 — Storage and reopen (add)

**Turn-1 intent:** Everything is lost when the program ends. Store the graph in files on disk so it reopens quickly, with neighbours reachable without loading the whole thing.

**Fixtures:** A generated graph of 20,000 nodes and 60,000 edges saved to a data folder.

**Hidden checks:** A new run reopens the folder, prints the same node and edge counts, and returns the same neighbours for 100 sampled nodes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Lay out the files so a node's edges can be reached directly from the node, and report disk reads for a neighbour walk on a cold reopen. | After a cold reopen a neighbour walk for one node prints a disk-read count of a few records, not one that grows with graph size. |
| If neighbour walks need few reads | Keep a memory budget: hold only recently used pieces in memory and show a 500,000-edge graph working within a small budget. | A 500,000-edge graph answers 1,000 random neighbour walks correctly with printed peak memory under the set budget. |
| If the budget holds | Reuse the space of deleted nodes and edges, and show the file does not grow under repeated add-and-delete. | After 100,000 rounds of adding and deleting an edge the data file size is within a few percent of its starting size. |
| Once space is reused | Store long text and long lists outside the fixed-size records without slowing down ordinary lookups. | Nodes with 100,000-character text and 5,000-item lists read back equal, and the printed time for ordinary lookups is unchanged. |
| If long values work | Put a version mark and check values in the files, and refuse a damaged or unknown-version file with a clear message. | A file with one flipped byte and one with a future version mark are each refused with a message naming the problem. |
| Once damaged files are refused | Add a check command that walks every record and reports broken links, orphaned values and count mismatches. | On a copy with a seeded broken link, an orphaned value and a wrong count, the check command reports all three and reports none on the good copy. |

### S3 — Pattern queries (add)

**Turn-1 intent:** Give me a query language where I describe a shape, such as a Person who OWNS a Company that PAID another Company, with conditions on properties, and get back every match.

**Fixtures:** A generated graph of 500 people, 300 companies and 4,000 OWNS and PAID edges, plus 10 sample pattern queries with expected row counts.

**Hidden checks:** The Person-OWNS-Company-PAID-Company query returns the same rows as a plain nested-loop script, and all 10 queries give their expected counts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report mistakes in a query with position and what was expected, for a dozen typical slips. | Twelve broken queries each print an error with a position and the expected item, matching a stored table. |
| If mistakes are pinpointed | Support conditions with and, or, not, comparisons, text starts-with and contains, in-a-list and is-missing. | Twenty queries using and, or, not, comparisons, starts-with, contains, in-a-list and is-missing return the counts a plain filter script gives. |
| If conditions work | Allow optional parts of a pattern that return blanks when absent, and a 'no such link exists' condition. | An optional part returns blanks for the 40 seeded people who own nothing, and the "no such link" condition returns exactly those 40. |
| Once optional and absence work | Add ordering, skip, limit and remove-duplicates on results, and returning computed values with names. | Ordered output is sorted on the chosen value, skip 10 limit 5 returns rows 11 to 15 of it, and remove-duplicates gives the distinct count. |
| If result shaping works | Let the same node appear twice in a pattern to find triangles and loops, with a rule on whether an edge may be used twice. | The triangle query finds the seeded 25 triangles, with the row count following the stated rule on reusing an edge. |
| Once loops can be matched | Add create, update and delete through the query language, including 'create this only if it is not already there'. | After create, update and delete queries the counts change by the expected amounts, and running "create only if absent" twice adds one node. |

### S4 — Path and shortest-path queries (add)

**Turn-1 intent:** The key question is 'how are these two connected?' Let me ask for links of variable length, such as OWNS between 1 and 5 hops, and for the shortest path between two nodes.

**Fixtures:** A generated ownership graph of 1,000 companies with chains up to 8 hops and 20 seeded circles.

**Hidden checks:** OWNS between 1 and 5 hops from a chosen company returns the set a plain depth-limited search gives, and the shortest path between two chosen nodes has the known length.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Stop variable-length walks from looping for ever on circles, and say which rule is used for revisiting nodes and edges. | A variable-length query over the seeded circles ends, prints the revisit rule in its help text, and returns the count that rule implies. |
| If circles are handled | Find the shortest path by hop count searching from both ends at once, and report nodes visited against the one-ended search. | The two-ended search returns paths of the same length as the one-ended search on 100 pairs and prints a lower visited-node count. |
| If the two-ended search visits fewer | Find the cheapest path using a number on each edge as cost, and refuse negative costs with an explanation. | Cheapest paths on 100 pairs match a plain reference search in total cost, and a graph with a negative cost is refused with an explanation. |
| Once weighted paths work | Return all shortest paths, or the k best, not just one. | All-shortest returns every path of the lowest length for a pair seeded with 4 of them, and k-best returns k paths in rising cost order. |
| If several paths are returned | Put conditions on a path: only certain edge types, every node passing a test, or avoiding a named set of nodes. | Paths returned under each condition use only the allowed edge types, pass the node test at every step and contain no avoided node. |
| Once path conditions work | Add reach queries: everything within n hops, and the connected group a node belongs to, with sizes. | Everything within 3 hops matches a plain breadth-first count, and the connected-group size matches a plain union count for 50 nodes. |

### S5 — Indexes (add)

**Turn-1 intent:** Finding the starting node by scanning every record is too slow. Let me build indexes on properties so lookups by name or account number are immediate.

**Fixtures:** A generated graph of 100,000 Person nodes with a name and a unique account number.

**Hidden checks:** After building an index on account number, a lookup returns the right node and the printed number of records read is a handful rather than 100,000.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep the index on disk as a sorted tree that supports exact match and ranges, and show lookup times with and without on 500,000 nodes. | On 500,000 nodes the printed exact-match and range lookup times are far lower with the on-disk tree, and the returned sets are the same as a scan. |
| If lookups are faster | Keep indexes correct through adds, updates and deletes, with a check command that compares index against data. | After 50,000 random adds, updates and deletes the check command reports the index and data agree, and it reports a difference on a copy with one seeded bad entry. |
| If the index stays correct | Add indexes over two properties together, and unique indexes that enforce no duplicates. | A two-property index answers a combined lookup with few reads, and adding a duplicate under a unique index is refused. |
| Once combined and unique indexes work | Add a text index so I can find nodes whose name starts with or contains a word. | Starts-with and contains searches on names return the same node sets as a plain scan. |
| If text search works | Index edge properties as well, such as payments above an amount or in a date range. | Queries for payments above an amount and inside a date range return the same edges as a scan, with fewer records read. |
| Once edge indexes work | Build an index on an existing large graph while reads continue, and report build time. | During an index build on a large graph, 1,000 reads all return correct results, and the build time is printed. |

### S6 — Aggregation (add)

**Turn-1 intent:** I need totals from query results: how many companies each person owns, total payments between each pair, the average, the largest, grouped however I choose.

**Fixtures:** A generated graph of 2,000 people, 1,000 companies, 5,000 OWNS edges and 50,000 PAID edges with amounts.

**Hidden checks:** Companies owned per person and total payments per pair match the totals from a plain script over the edge list.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support count, count-of-different, sum, average, lowest, highest and collect-into-a-list, grouped by any returned values. | All seven totals grouped three different ways match plain-script results, and the collected lists hold the right members. |
| If all totals work | Filter on totals, such as people owning more than three companies, and order by them. | "Owning more than three companies" returns exactly the people a plain count gives, ordered by that count. |
| If filtering on totals works | Feed the result of one query step into the next, for example top ten payers and then who owns them. | The chained query for the top ten payers and their owners matches doing the two steps by hand. |
| Once steps can be chained | Define how missing values behave in each total and in grouping, and test it. | A test table for missing values gives the documented result for each total and for grouping, such as average ignoring missing ones. |
| If missing values behave | Add graph measures as ready-made functions: links in and out per node, a simple importance score spread through links, and triangle counts. | Links in and out per node and triangle counts match plain counts, and the importance scores sum to 1 and match a reference loop to 6 digits. |
| Once measures work | Group 2 million payment edges by payer and month without running out of memory, and report the time. | Grouping 2 million PAID edges by payer and month finishes with peak memory under the stated limit, prints the time, and its group sums add up to the grand total. |

### S7 — Transactions (add)

**Turn-1 intent:** A batch of changes must be all or nothing. Give me begin, commit and roll back, with nothing half-done left behind if the program is killed in the middle.

**Fixtures:** A generated graph of 5,000 nodes plus a script of 50 batches of 20 changes each.

**Hidden checks:** A committed batch is fully there after reopen, and a rolled-back batch leaves node count, edge count and a content checksum unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write changes to a log first so a kill at any moment leaves either the whole batch or none of it after reopen. | Killing the program just before and just after the commit record is written leaves none or all of the batch after reopen. |
| If kills leave whole batches only | Run a test that kills the program at 200 random points during a run of batches and checks the graph each time. | The kill test prints 200 kill points and zero cases where the graph checksum is anything but a before-batch or after-batch value. |
| If the kill test is clean | Let a reader see a steady picture of the graph while a writer is in the middle of a batch. | A reader started before a writer's batch prints the same counts and values throughout, and sees the new ones only in a read begun after commit. |
| Once readers see a steady picture | Detect two writers changing the same node or edge and make one of them fail cleanly with a message to retry. | Two writers changing the same node end with one committed and one failed with a "retry" message, and the node holds the winner's value. |
| If write clashes are caught | Fold the log back into the main files from time to time so it does not grow for ever, safely if interrupted. | After folding, the log file shrinks to near zero and the graph checksum is unchanged, including when the fold is killed halfway. |
| Once the log is folded in | Add save-points inside a batch that I can roll back to without abandoning the whole batch. | Rolling back to a save-point undoes only the changes after it, and the commit keeps the earlier ones. |

### S8 — Import and export (add)

**Turn-1 intent:** My data starts as tables. Load nodes and edges from comma-separated files in bulk, and export the graph or a query result back out.

**Fixtures:** Generated comma-separated files of 20,000 node rows and 60,000 edge rows.

**Hidden checks:** After import the node and edge counts are 20,000 and 60,000, sampled records match their rows, and an exported query result has the expected row count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Map columns to labels, properties and kinds through a small mapping file, and report bad rows with line numbers without stopping the load. | With a mapping file the columns arrive as the right labels, properties and kinds, and 25 seeded bad rows are listed with line numbers while the rest load. |
| If bad rows are reported | Handle quoted fields with commas and line breaks, different separators, and a header row with kinds in it. | Files with quoted commas, line breaks inside fields, semicolon separators and kinds in the header load with correct values on sampled rows. |
| If awkward files load | Report edges whose end nodes do not exist, with a choice to skip them or create stub nodes. | The 40 seeded edges with missing ends are reported, skip mode leaves the node count unchanged and stub mode adds one node per missing end. |
| Once missing ends are handled | Add a fast bulk-load path for an empty database and report rows per second on a million edges. | The bulk path loads a million edges into an empty database, prints rows per second, and the result has the same counts as the normal path. |
| If bulk load is fast | Add update-or-insert loading by a key property so a file can be loaded again without doubling anything. | Loading the same file twice by key leaves the counts unchanged, and a changed row updates its node. |
| Once reloads do not double | Export the whole graph to a text form that loads back into an identical graph, and prove it with a compare command. | Exporting, loading into a new database and running compare prints "identical", and prints a difference after one value is altered. |

### S9 — Query planner and explain (add)

**Turn-1 intent:** The same query can be run many ways. Choose a good way automatically, where to start and which direction to walk, and show me the plan with estimated and real row counts.

**Fixtures:** A generated graph of 50,000 nodes with very uneven label sizes (49,000 Person, 1,000 Company) and 8 sample queries.

**Hidden checks:** Each query prints a plan with estimated and real row counts per step and returns the same rows as a fixed plain plan.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep counts (nodes per label, edges per type, different values per indexed property) and use them to estimate rows at each step. | The kept counts match counts taken directly from the data, and estimated rows are within a factor of 3 of real rows on the 8 queries. |
| If estimates are shown | Start from the most selective end of a pattern and use an index when one fits, showing the plan change when I add an index. | The plan starts at the rarer end of the pattern, and switches to an index lookup after an index is added. |
| If the start point is chosen well | Apply conditions as early as possible and stop early when a limit is reached. | With conditions applied early the real rows in later steps drop, and a limit of 10 query reads far fewer records than the same query without the limit. |
| Once early filtering works | For patterns that meet in the middle, choose between walking outward and joining two halves, and show a query where each wins. | Two seeded queries print different chosen strategies, walking outward for one and joining halves for the other, each faster than the alternative when forced. |
| If both strategies are used | Add a profile mode with real rows, record reads and time per step, flagging steps where the estimate was far off. | Profile mode prints real rows, record reads and time per step, and flags the step with a seeded bad estimate. |
| Once profile mode works | Remember plans for repeated queries with different values, and show the time saved on 10,000 repeats. | Ten thousand repeats with different values print a lower total time with remembered plans and the same results. |

### S10 — Million-edge scale tests (add)

**Turn-1 intent:** Now prove it at size. Generate a realistic network with a million edges and uneven link counts, and report load time, file size and query times.

**Fixtures:** A generated network of 200,000 nodes and one million edges where a few nodes have thousands of links and most have under ten.

**Hidden checks:** The run prints load time, file size and query times, and the stored edge count is exactly 1,000,000.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run a standard set of twelve queries, lookups, two-hop and three-hop patterns, shortest paths and totals, and print a timing table. | The timing table has twelve rows with a time and row count each, and the row counts match a reference file. |
| If the timing table is printed | Find the slowest of the twelve and speed it up, showing before and after. | The slowest of the twelve is named with before and after times, and its result is unchanged. |
| If that query is faster | Handle very busy nodes with 100,000 links without stalling queries that only want one edge type. | A one-edge-type query on a node with 100,000 links prints a records-read figure close to the number of matching edges, not 100,000. |
| Once busy nodes are handled | Run a mixed load of readers and a writer for a few minutes and report queries per second and the slowest response. | The mixed load report prints queries per second and slowest response, with zero wrong results against a checker. |
| If the mixed load holds | Grow to ten million edges and report how load time, file size and the twelve queries scale. | The ten-million-edge run prints load time, file size and the twelve query times next to the one-million figures with the ratio for each. |
| Once the larger run is reported | Write a results report to a text file and add a compare command that flags queries that got slower between two saved runs. | The text report holds the tables above, and the compare command flags the one query seeded to be slower in a second saved run. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
