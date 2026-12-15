# graph-database — Graph database

## Persona

Data analyst who wants each feature tried on generated networks of people, companies and payments and on real tables of airports and flight routes, and asks what the queries returned.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs that builds one command, linkdb; its smoke check makes two nodes and one edge in memory, walks from the first to its neighbour and prints that neighbour's label with "linkdb smoke ok". Use only the Rust standard library: no outside crates and no network. samples/openflights/ already holds two real tables, airports and the routes between them, staged before the first session. Generated networks, data folders and timing reports go under scratch/, which is not kept in the repository.

## Product thinking

I am an analyst who explores connected records, people, companies, accounts and the links between them, and I need a local store built for following connections rather than joining tables. The hard parts are keeping millions of links on disk so that hopping from one record to its neighbours stays fast, answering 'how are these two connected' without wandering the whole graph, and keeping the data correct when changes are interrupted halfway. The product needs nodes and edges with properties, files that reopen safely, a pattern and path query language, indexes, totals and grouping, all-or-nothing changes, import and export, a query planner that explains itself, and proof that it holds up at a million edges.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Nodes, edges and properties** (add) | I'm setting out to build a graph database in Rust called linkdb, a local store made for following connections between records such as people, companies and accounts. To start, I want to create records (nodes) with a label such as Person or Company and named properties, and links (edges) between them with a type and their own properties, then look things up and walk from a node to its neighbours. Make a sample network of a few thousand nodes to try it on. | Looking up a node by id prints its label and properties, and its neighbour list equals the edges recorded for it in the generator's listing. | A generated network of 3,000 Person and Company nodes and 9,000 OWNS, PAID and WORKS_AT edges, each with two or three properties. | See S1 | None new |
| 2 | **Storage and reopen** (add) | Everything is lost when the program ends. Store the graph in files on disk so it reopens quickly, with neighbours reachable without loading the whole thing. | A new run reopens the folder, prints the same node and edge counts, and returns the same neighbours for 100 sampled nodes. | A generated graph of 20,000 nodes and 60,000 edges saved to a data folder. | See S2 | None new |
| 3 | **Import and export** (add) | My data starts as tables. Load nodes and edges from comma-separated files in bulk, and export the graph or a query result back out. Besides generated files, load the real airports and routes tables waiting in samples/openflights/, with airports as nodes and routes as edges between them. | After import the node and edge counts are 20,000 and 60,000, sampled records match their rows, and an exported query result has the expected row count. For the real tables, the airport node count equals the row count a separate short script gives for the airports table, and the route edges loaded plus the route rows reported as having a missing end add up to that script's row count for the routes table. | Generated comma-separated files of 20,000 node rows and 60,000 edge rows. Plus samples/openflights/: the real published airports table and routes table, unchanged, with their missing-value markers, quoted names containing commas and routes that name airports the airports table does not have. | See S3 | None new |
| 4 | **Pattern and path queries** (add) | Give me a query language where I describe a shape, such as a Person who OWNS a Company that PAID another Company, with conditions on properties, and get back every match. The key question after that is 'how are these two connected?', so let me also ask for links of variable length, such as OWNS between 1 and 5 hops, and for the shortest path between two nodes. Try both on the real routes loaded from samples/openflights/. | The Person-OWNS-Company-PAID-Company query returns the same rows as a plain nested-loop script, and all 10 queries give their expected counts. OWNS between 1 and 5 hops from a chosen company returns the set a plain depth-limited search gives, and the shortest path between two chosen nodes has the known length. On the real routes, the airports reachable within two flights of a chosen airport equal the set a separate breadth-first script over the routes table gives, and the fewest-flights count for 50 sampled airport pairs equals that script's. | A generated graph of 500 people, 300 companies and 4,000 OWNS and PAID edges, plus 10 sample pattern queries with expected row counts. Plus a generated ownership graph of 1,000 companies with chains up to 8 hops and 20 seeded circles. Plus samples/openflights/: the airports and routes graph loaded in the last session. | See S4 | None new |
| 5 | **Fault hunt on storage, import and queries** (reliability) | Go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with the real tables in samples/openflights/, which are messy in ways generated data is not: missing-value markers, quoted names with commas, names in many alphabets, routes to airports that are not listed. Account for every single row as loaded or reported with a reason, then go through every way a table file can be malformed. Tell me what you found. | For both real tables the rows loaded plus the rows reported equal the row count from a separate script, and exporting the loaded graph, loading it into a new database and running compare prints "identical"; each of the 50 malformed files loads exactly its noted good rows and reports the rest with a reason and no crash; every fault found is listed with its new test. | samples/openflights/: the real airports and routes tables, unchanged. Plus a generated folder under scratch/ of 50 malformed table files, one fault each, with a note beside each of how many good rows it holds. | See S5 | None new |
| 6 | **Aggregation** (add) | I need totals from query results: how many companies each person owns, total payments between each pair, the average, the largest, grouped however I choose. Try it on the real routes too: routes out of each airport, and airports per country. | Companies owned per person and total payments per pair match the totals from a plain script over the edge list. On the real graph, the ten airports with the most routes out and the number of airports per country equal the figures a separate count script gives from the routes and airports tables. | A generated graph of 2,000 people, 1,000 companies, 5,000 OWNS edges and 50,000 PAID edges with amounts. Plus samples/openflights/: the airports and routes graph, for totals checked against a separate count over the two tables. | See S6 | None new |
| 7 | **Transactions** (add) | A batch of changes must be all or nothing. Give me begin, commit and roll back, with nothing half-done left behind if the program is killed in the middle. | A committed batch is fully there after reopen, and a rolled-back batch leaves node count, edge count and a content checksum unchanged. | A generated graph of 5,000 nodes plus a script of 50 batches of 20 changes each. | See S7 | None new |
| 8 | **Tidy-up: queries as a chain of steps** (refactor) | Pattern, path and totals queries are all run by one long routine that walks the pattern exactly as it was typed, with result shaping and totals woven through it. Before indexes and a planner, which have to choose where to start and reorder the work, turn a query into a list of small steps (find starting nodes, follow edges, filter, group, order) run by one loop. Nothing may behave differently: every test passes and saved queries give the same output before and after. Bring the notes on how the program is organised up to date. | The whole test suite passes, all 300 saved queries give byte-identical output before and after the tidy-up, and the notes list the kinds of step and say where a new one would be added. | A saved set of 300 queries of every kind so far, run over the generated graphs and over the airports and routes graph loaded from samples/openflights/, each with its output recorded before the tidy-up. | See S8 | None new |
| 9 | **Indexes and the query planner** (add) | Finding the starting node by scanning every record is too slow. Let me build indexes on properties so lookups by name or account number are immediate. With indexes in place the same query can be run many ways, so choose a good way automatically, where to start and which direction to walk, and show me the plan with estimated and real row counts. | After building an index on account number, a lookup returns the right node and the printed number of records read is a handful rather than 100,000. Each of the 8 sample queries prints a plan with estimated and real row counts per step and returns the same rows as a fixed plain plan. | A generated graph of 100,000 Person nodes with a name and a unique account number. Plus a generated graph of 50,000 nodes with very uneven label sizes (49,000 Person, 1,000 Company) and 8 sample queries. | See S9 | None new |
| 10 | **Million-edge scale and speed pass** (optimise) | Now prove it at size. Generate a realistic network with a million edges and uneven link counts, and measure load time, file size and a standard set of twelve queries: lookups, two-hop and three-hop patterns, shortest paths and totals. Tell me where the time goes, speed up the slowest query, and give me before and after numbers with the results unchanged. | The run prints load time, file size and a twelve-row timing table whose row counts match the reference file, the stored edge count is exactly 1,000,000, and the slowest query is named with where its time went and its before and after times, its result unchanged. | A generated network of 200,000 nodes and one million edges where a few nodes have thousands of links and most have under ten. Plus a reference file of expected row counts for the twelve standard queries, worked out by a plain script. | See S10 | None new |

## Session plans

### S1 — Nodes, edges and properties (add)

**Turn-1 intent:** I'm setting out to build a graph database in Rust called linkdb, a local store made for following connections between records such as people, companies and accounts. To start, I want to create records (nodes) with a label such as Person or Company and named properties, and links (edges) between them with a type and their own properties, then look things up and walk from a node to its neighbours. Make a sample network of a few thousand nodes to try it on.

**Fixtures:** A generated network of 3,000 Person and Company nodes and 9,000 OWNS, PAID and WORKS_AT edges, each with two or three properties.

**Hidden checks:** Looking up a node by id prints its label and properties, and its neighbour list equals the edges recorded for it in the generator's listing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After lookups and neighbour lists match the generator's listing | Support property values of text, whole numbers, decimals, true/false, dates, lists and missing, with clear rules for comparing different kinds. | A test stores each of the seven value kinds and reads it back equal, and a comparison table for mixed kinds prints the documented result for every pair. |
| With all seven kinds of value reading back equal | Allow several labels on a node, several edges of the same or different types between the same pair, and an edge from a node to itself. | A node with two labels, a pair joined by three edges and a node linked to itself all read back with the right counts, 2, 3 and 1. |
| Now that repeated edges and self-links are counted correctly | Deleting a node must either refuse while edges are attached or remove them too, at my choice, never leaving a dangling edge. | Deleting a linked node in refuse mode prints a refusal, in cascade mode removes it and its edges, and a full scan afterwards finds no edge with a missing end. |
| Given deletes that never leave a dangling edge | Walk neighbours by direction and edge type, and report the count of links per node for the whole sample with the top ten. | Walks by direction and edge type match the generator's listing on 100 nodes, and the top ten by link count match a plain count over the edge list. |
| Provided neighbour walks by direction and type are right | Let me declare rules, such as every Person must have a name and account numbers must be unique, and refuse changes that break them. | Adding a Person without a name and a second node with an existing account number are both refused with the rule named, and the graph is unchanged. |
| Once declared rules refuse changes that break them | Add commands that summarise the graph: counts per label and edge type, and which properties appear on each. | The summary prints counts per label and per edge type that sum to 3,000 and 9,000, with the property names seen on each. |

### S2 — Storage and reopen (add)

**Turn-1 intent:** Everything is lost when the program ends. Store the graph in files on disk so it reopens quickly, with neighbours reachable without loading the whole thing.

**Fixtures:** A generated graph of 20,000 nodes and 60,000 edges saved to a data folder.

**Hidden checks:** A new run reopens the folder, prints the same node and edge counts, and returns the same neighbours for 100 sampled nodes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the reopened folder giving the same counts and neighbours | Lay out the files so a node's edges can be reached directly from the node, and report disk reads for a neighbour walk on a cold reopen. | After a cold reopen a neighbour walk for one node prints a disk-read count of a few records, not one that grows with graph size. |
| When a cold neighbour walk needs only a few disk reads | Keep a memory budget: hold only recently used pieces in memory and show a 500,000-edge graph working within a small budget. | A 500,000-edge graph answers 1,000 random neighbour walks correctly with printed peak memory under the set budget. |
| After the 500,000-edge graph stays inside its memory budget | Reuse the space of deleted nodes and edges, and show the file does not grow under repeated add-and-delete. | After 100,000 rounds of adding and deleting an edge the data file size is within a few percent of its starting size. |
| Assuming freed space is reused and the file stops growing | Store long text and long lists outside the fixed-size records without slowing down ordinary lookups. | Nodes with 100,000-character text and 5,000-item lists read back equal, and the printed time for ordinary lookups is unchanged. |
| Now that long text and long lists are stored to one side | Put a version mark and check values in the files, and refuse a damaged or unknown-version file with a clear message. | A file with one flipped byte and one with a future version mark are each refused with a message naming the problem. |
| Should a damaged or unknown-version file be refused with a clear message | Add a check command that walks every record and reports broken links, orphaned values and count mismatches. | On a copy with a seeded broken link, an orphaned value and a wrong count, the check command reports all three and reports none on the good copy. |

### S3 — Import and export (add)

**Turn-1 intent:** My data starts as tables. Load nodes and edges from comma-separated files in bulk, and export the graph or a query result back out. Besides generated files, load the real airports and routes tables waiting in samples/openflights/, with airports as nodes and routes as edges between them.

**Fixtures:** Generated comma-separated files of 20,000 node rows and 60,000 edge rows. Plus samples/openflights/: the real published airports table and routes table, unchanged, with their missing-value markers, quoted names containing commas and routes that name airports the airports table does not have.

**Hidden checks:** After import the node and edge counts are 20,000 and 60,000, sampled records match their rows, and an exported query result has the expected row count. For the real tables, the airport node count equals the row count a separate short script gives for the airports table, and the route edges loaded plus the route rows reported as having a missing end add up to that script's row count for the routes table.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the generated files and the real tables both load with the right counts | Map columns to labels, properties and kinds through a small mapping file, and report bad rows with line numbers without stopping the load. | With a mapping file the columns arrive as the right labels, properties and kinds, and 25 seeded bad rows are listed with line numbers while the rest load. |
| With columns mapped and bad rows listed by line number | Handle quoted fields with commas and line breaks, different separators, and a header row with kinds in it. | Files with quoted commas, line breaks inside fields, semicolon separators and kinds in the header load with correct values on sampled rows. |
| Where quoted commas, line breaks and other separators load correctly | Report edges whose end nodes do not exist, with a choice to skip them or create stub nodes. | The 40 seeded edges with missing ends are reported, skip mode leaves the node count unchanged and stub mode adds one node per missing end. |
| Now that edges with missing ends are reported and handled as chosen | Add a fast bulk-load path for an empty database and report rows per second on a million edges. | The bulk path loads a million edges into an empty database, prints rows per second, and the result has the same counts as the normal path. |
| Given a bulk path that reaches the same counts as the normal one | Add update-or-insert loading by a key property so a file can be loaded again without doubling anything. | Loading the same file twice by key leaves the counts unchanged, and a changed row updates its node. |
| Assuming a second load by key doubles nothing | Export the whole graph to a text form that loads back into an identical graph, and prove it with a compare command. | Exporting, loading into a new database and running compare prints "identical", and prints a difference after one value is altered. |

### S4 — Pattern and path queries (add)

**Turn-1 intent:** Give me a query language where I describe a shape, such as a Person who OWNS a Company that PAID another Company, with conditions on properties, and get back every match. The key question after that is 'how are these two connected?', so let me also ask for links of variable length, such as OWNS between 1 and 5 hops, and for the shortest path between two nodes. Try both on the real routes loaded from samples/openflights/.

**Fixtures:** A generated graph of 500 people, 300 companies and 4,000 OWNS and PAID edges, plus 10 sample pattern queries with expected row counts. Plus a generated ownership graph of 1,000 companies with chains up to 8 hops and 20 seeded circles. Plus samples/openflights/: the airports and routes graph loaded in the last session.

**Hidden checks:** The Person-OWNS-Company-PAID-Company query returns the same rows as a plain nested-loop script, and all 10 queries give their expected counts. OWNS between 1 and 5 hops from a chosen company returns the set a plain depth-limited search gives, and the shortest path between two chosen nodes has the known length. On the real routes, the airports reachable within two flights of a chosen airport equal the set a separate breadth-first script over the routes table gives, and the fewest-flights count for 50 sampled airport pairs equals that script's.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the pattern, variable-length and shortest-path checks all matching | Support conditions with and, or, not, comparisons, text starts-with and contains, in-a-list and is-missing. | Twenty queries using and, or, not, comparisons, starts-with, contains, in-a-list and is-missing return the counts a plain filter script gives. |
| Once conditions return the counts a plain filter gives | Allow optional parts of a pattern that return blanks when absent, and a 'no such link exists' condition. | An optional part returns blanks for the 40 seeded people who own nothing, and the "no such link" condition returns exactly those 40. |
| After optional parts and 'no such link' behave | Add ordering, skip, limit and remove-duplicates on results, and returning computed values with names. | Ordered output is sorted on the chosen value, skip 10 limit 5 returns rows 11 to 15 of it, and remove-duplicates gives the distinct count. |
| Now that results can be ordered, skipped, limited and de-duplicated | Stop variable-length walks from looping for ever on circles, and say which rule is used for revisiting nodes and edges. | A variable-length query over the seeded circles ends, prints the revisit rule in its help text, and returns the count that rule implies. |
| Given walks that end on circles under a stated rule | Find the shortest path by hop count searching from both ends at once, and report nodes visited against the one-ended search. | The two-ended search returns paths of the same length as the one-ended search on 100 pairs and prints a lower visited-node count. |
| Should the two-ended search visit fewer nodes for the same path lengths | Find the cheapest path using a number on each edge as cost, and refuse negative costs with an explanation. | Cheapest paths on 100 pairs match a plain reference search in total cost, and a graph with a negative cost is refused with an explanation. |

### S5 — Fault hunt on storage, import and queries (reliability)

**Turn-1 intent:** Go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with the real tables in samples/openflights/, which are messy in ways generated data is not: missing-value markers, quoted names with commas, names in many alphabets, routes to airports that are not listed. Account for every single row as loaded or reported with a reason, then go through every way a table file can be malformed. Tell me what you found.

**Fixtures:** samples/openflights/: the real airports and routes tables, unchanged. Plus a generated folder under scratch/ of 50 malformed table files, one fault each, with a note beside each of how many good rows it holds.

**Hidden checks:** For both real tables the rows loaded plus the rows reported equal the row count from a separate script, and exporting the loaded graph, loading it into a new database and running compare prints "identical"; each of the 50 malformed files loads exactly its noted good rows and reports the rest with a reason and no crash; every fault found is listed with its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every real row is accounted for | Write a second, very plain version of the graph that keeps nodes and edges in simple lists and answers queries with nested loops, then run a few hundred random mixes of creates, updates, deletes, pattern queries and path queries against both and fix every difference. | 500 seeded random runs give the same result rows from the database and the plain version, and each difference found on the way is listed with its seed and the test added for it. |
| With the database agreeing with the plain version | Go through every way the data folder can be damaged: each kind of file cut short, emptied, missing or with one byte flipped. Opening must refuse with a message naming the file, never crash and never serve wrong data. | For each kind of file and each of the four kinds of damage, opening prints a refusal naming the file or the check command reports the fault, and no query returns a row that differs from the undamaged copy. |
| Should any damaged folder have opened without complaint | Kill the program at every write step: saving a node, deleting one with its edges, reusing freed space, storing a long value, in the middle of an import. Reopen after each. | After a kill at each named step the folder reopens and the check command reports no broken links, orphaned values or count mismatches. |
| Now that interrupted writes leave a sound folder | Push the sizes: a node with 200,000 links, a text property of 50 MB, five million nodes with no edges, a pattern 30 steps long, a walk of up to 1,000 hops along one long chain. Each must work or be refused with the limit named. | Each case prints a correct count or a refusal naming the limit, peak memory stays inside the set budget, and each has a named test. |
| Given sensible behaviour at those sizes | Throw broken queries at the reader: 10,000 valid queries each damaged in one random place, plus plain junk. Every one must give an error with a position and change nothing. | All 10,000 damaged queries and 1,000 junk lines end with an error carrying a position or with a correct result, none crashes, and the graph's content checksum is unchanged afterwards. |
| Before moving on, provided the query reader held up | Check values at the edges: text in several alphabets, empty text against missing, very large numbers, decimals that are not numbers, dates far out of range, and mixed kinds in conditions and ordering, across store, reopen, export and import. | A table of at least 60 edge values shows each one equal after store and reopen and after export and import, and every mixed-kind comparison gives the documented result in conditions and in ordering. |

### S6 — Aggregation (add)

**Turn-1 intent:** I need totals from query results: how many companies each person owns, total payments between each pair, the average, the largest, grouped however I choose. Try it on the real routes too: routes out of each airport, and airports per country.

**Fixtures:** A generated graph of 2,000 people, 1,000 companies, 5,000 OWNS edges and 50,000 PAID edges with amounts. Plus samples/openflights/: the airports and routes graph, for totals checked against a separate count over the two tables.

**Hidden checks:** Companies owned per person and total payments per pair match the totals from a plain script over the edge list. On the real graph, the ten airports with the most routes out and the number of airports per country equal the figures a separate count script gives from the routes and airports tables.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With totals on the generated graph and on the real routes matching a plain script | Support count, count-of-different, sum, average, lowest, highest and collect-into-a-list, grouped by any returned values. | All seven totals grouped three different ways match plain-script results, and the collected lists hold the right members. |
| Once all seven totals agree when grouped three ways | Filter on totals, such as people owning more than three companies, and order by them. | "Owning more than three companies" returns exactly the people a plain count gives, ordered by that count. |
| After filtering and ordering on totals work | Feed the result of one query step into the next, for example top ten payers and then who owns them. | The chained query for the top ten payers and their owners matches doing the two steps by hand. |
| Assuming one query step can feed the next | Define how missing values behave in each total and in grouping, and test it. | A test table for missing values gives the documented result for each total and for grouping, such as average ignoring missing ones. |
| Now that missing values behave as documented in every total | Add graph measures as ready-made functions: links in and out per node, a simple importance score spread through links, and triangle counts. | Links in and out per node and triangle counts match plain counts, and the importance scores sum to 1 and match a reference loop to 6 digits. |
| Following graph measures that match plain counts | Group 2 million payment edges by payer and month without running out of memory, and report the time. | Grouping 2 million PAID edges by payer and month finishes with peak memory under the stated limit, prints the time, and its group sums add up to the grand total. |

### S7 — Transactions (add)

**Turn-1 intent:** A batch of changes must be all or nothing. Give me begin, commit and roll back, with nothing half-done left behind if the program is killed in the middle.

**Fixtures:** A generated graph of 5,000 nodes plus a script of 50 batches of 20 changes each.

**Hidden checks:** A committed batch is fully there after reopen, and a rolled-back batch leaves node count, edge count and a content checksum unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a committed batch that survives reopen and a rolled-back one that leaves no trace | Write changes to a log first so a kill at any moment leaves either the whole batch or none of it after reopen. | Killing the program just before and just after the commit record is written leaves none or all of the batch after reopen. |
| When a kill either side of the commit record leaves all or none of the batch | Run a test that kills the program at 200 random points during a run of batches and checks the graph each time. | The kill test prints 200 kill points and zero cases where the graph checksum is anything but a before-batch or after-batch value. |
| After 200 random kills with only before-batch or after-batch checksums | Let a reader see a steady picture of the graph while a writer is in the middle of a batch. | A reader started before a writer's batch prints the same counts and values throughout, and sees the new ones only in a read begun after commit. |
| With readers seeing a steady picture during a writer's batch | Detect two writers changing the same node or edge and make one of them fail cleanly with a message to retry. | Two writers changing the same node end with one committed and one failed with a "retry" message, and the node holds the winner's value. |
| Now that clashing writers end with one clean failure | Fold the log back into the main files from time to time so it does not grow for ever, safely if interrupted. | After folding, the log file shrinks to near zero and the graph checksum is unchanged, including when the fold is killed halfway. |
| Provided the log folds back safely even when interrupted | Add save-points inside a batch that I can roll back to without abandoning the whole batch. | Rolling back to a save-point undoes only the changes after it, and the commit keeps the earlier ones. |

### S8 — Tidy-up: queries as a chain of steps (refactor)

**Turn-1 intent:** Pattern, path and totals queries are all run by one long routine that walks the pattern exactly as it was typed, with result shaping and totals woven through it. Before indexes and a planner, which have to choose where to start and reorder the work, turn a query into a list of small steps (find starting nodes, follow edges, filter, group, order) run by one loop. Nothing may behave differently: every test passes and saved queries give the same output before and after. Bring the notes on how the program is organised up to date.

**Fixtures:** A saved set of 300 queries of every kind so far, run over the generated graphs and over the airports and routes graph loaded from samples/openflights/, each with its output recorded before the tidy-up.

**Hidden checks:** The whole test suite passes, all 300 saved queries give byte-identical output before and after the tidy-up, and the notes list the kinds of step and say where a new one would be added.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the saved queries give identical output as chains of steps | Query code reads the record files directly in several places. Put one small reading interface in between (a node by id, a node's edges by direction and type, all nodes of a label) and make every step use it. | All 300 saved queries are byte-identical, the disk-read counts printed for a cold neighbour walk are unchanged, and a search finds record files opened only behind the interface. |
| With one reading interface | Values of different kinds are compared by separate code in conditions, ordering, grouping and declared rules. Make one comparison that all four use. | The mixed-kind comparison table, the ordered outputs and the grouped totals are identical to the recorded ones. |
| Should changes still be written in more than one way | Commands, queries that change data, import and the batch log each write records their own way. Route them all through one change path. | The kill test still prints 200 kill points with only before-batch or after-batch checksums, and an export after the recorded change script is byte-identical to the recorded export. |
| Now that all changes take one path | The query reader checks names and builds its tree in one pass. Separate reading from checking, keeping every message as it is. | A recorded set of 200 damaged queries prints the same errors at the same positions as before, and every saved query still parses to the same steps. |
| Given a reader and a checker that are separate | Result tables, summaries and reports are laid out by several near-copies of the same printing code. Make one table writer. | Every command's recorded output, including the graph summary and exported query results, is byte-identical. |
| Before indexes are started, provided all recorded output still matches | Tidy the tests: one seeded graph builder and one set of plain reference helpers in place of the copies. | The same test names pass before and after, the count is not lower, and a given seed builds the identical graph from every test. |

### S9 — Indexes and the query planner (add)

**Turn-1 intent:** Finding the starting node by scanning every record is too slow. Let me build indexes on properties so lookups by name or account number are immediate. With indexes in place the same query can be run many ways, so choose a good way automatically, where to start and which direction to walk, and show me the plan with estimated and real row counts.

**Fixtures:** A generated graph of 100,000 Person nodes with a name and a unique account number. Plus a generated graph of 50,000 nodes with very uneven label sizes (49,000 Person, 1,000 Company) and 8 sample queries.

**Hidden checks:** After building an index on account number, a lookup returns the right node and the printed number of records read is a handful rather than 100,000. Each of the 8 sample queries prints a plan with estimated and real row counts per step and returns the same rows as a fixed plain plan.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With indexed lookups reading a handful of records and plans printed for all 8 queries | Keep the index on disk as a sorted tree that supports exact match and ranges, and show lookup times with and without on 500,000 nodes. | On 500,000 nodes the printed exact-match and range lookup times are far lower with the on-disk tree, and the returned sets are the same as a scan. |
| Once the on-disk tree beats a scan for exact and range lookups | Keep indexes correct through adds, updates and deletes, with a check command that compares index against data. | After 50,000 random adds, updates and deletes the check command reports the index and data agree, and it reports a difference on a copy with one seeded bad entry. |
| After the index stays correct through 50,000 random changes | Keep counts (nodes per label, edges per type, different values per indexed property) and use them to estimate rows at each step. | The kept counts match counts taken directly from the data, and estimated rows are within a factor of 3 of real rows on the 8 queries. |
| Now that kept counts give estimates close to the real rows | Start from the most selective end of a pattern and use an index when one fits, showing the plan change when I add an index. | The plan starts at the rarer end of the pattern, and switches to an index lookup after an index is added. |
| Given plans that start at the rarer end and pick up a new index | Apply conditions as early as possible and stop early when a limit is reached. | With conditions applied early the real rows in later steps drop, and a limit of 10 query reads far fewer records than the same query without the limit. |
| Assuming conditions are applied early and limits stop the work | Add a profile mode with real rows, record reads and time per step, flagging steps where the estimate was far off. | Profile mode prints real rows, record reads and time per step, and flags the step with a seeded bad estimate. |

### S10 — Million-edge scale and speed pass (optimise)

**Turn-1 intent:** Now prove it at size. Generate a realistic network with a million edges and uneven link counts, and measure load time, file size and a standard set of twelve queries: lookups, two-hop and three-hop patterns, shortest paths and totals. Tell me where the time goes, speed up the slowest query, and give me before and after numbers with the results unchanged.

**Fixtures:** A generated network of 200,000 nodes and one million edges where a few nodes have thousands of links and most have under ten. Plus a reference file of expected row counts for the twelve standard queries, worked out by a plain script.

**Hidden checks:** The run prints load time, file size and a twelve-row timing table whose row counts match the reference file, the stored edge count is exactly 1,000,000, and the slowest query is named with where its time went and its before and after times, its result unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the slowest of the twelve is faster | Handle very busy nodes with 100,000 links without stalling queries that only want one edge type. | A one-edge-type query on a node with 100,000 links prints a records-read figure close to the number of matching edges, not 100,000. |
| With busy nodes no longer stalling one-type queries | Measure where the million-edge load spends its time and its memory, and speed up the worst part. | Load time and peak memory for the million edges are printed before and after with time lower, and the node count, edge count and content checksum are identical. |
| Should the same queries be repeated many times with different values | Remember plans for repeated queries with different values, and show the time saved on 10,000 repeats. | Ten thousand repeats with different values print a lower total time with remembered plans and the same results. |
| Now that repeated queries reuse their plans | Run a mixed load of readers and one writer for a few minutes, measure queries per second and the slowest response, find what causes the slowest responses and reduce it. | Queries per second and the slowest response are printed before and after with the slowest response lower, and a checker finds zero wrong results in both runs. |
| Given a steadier mixed load | Grow to ten million edges and report how load time, file size and the twelve queries scale. | The ten-million-edge run prints load time, file size and the twelve query times next to the one-million figures with the ratio for each. |
| Before closing this round, provided the ten-million figures are in | Name whichever figure grew worst from one million to ten million edges, fix its cause, and save all the tables to a text report with a compare that flags queries that got slower between two saved runs. | The worst-scaling figure is named with its ratio before and after the fix, lower after, and the compare command flags the one query seeded to be slower in a second saved run. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
