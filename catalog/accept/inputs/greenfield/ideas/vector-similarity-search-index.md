# vector-similarity-search-index — Vector similarity search index

## Persona

Search engineer who has each change tried on generated vector sets with known nearest neighbours and reports the recall, timing and memory figures the commands printed.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder holds a CMake project that builds one executable, annidx, with a CTest smoke test. The smoke check runs an exact search over a built-in set of 8 two-dimensional points and prints the 3 nearest ids to the origin with their distances, in order. Use only the C++ standard library, with no outside code and no network access. Generated vector files, index files and reports go in scratch/, which is not kept in the repository and is kept under 30 MB in total.

## Product thinking

I need an index that, given a query vector, finds the stored vectors nearest to it far faster than comparing against every one, and that tells me honestly how many of the true nearest it missed. The hard part is the trade between speed, memory and recall: each method has knobs that move all three, the structures must be built from data that is clustered and uneven, and the answers must stay right when entries are deleted or a query carries a filter that most entries fail. The finished product has exact search as the yardstick, a clustering index with inverted lists, a layered neighbour-graph index, product and scalar quantisation with re-ranking, filtered queries on attributes, inserts and deletes, index files on disk that open without loading everything, and recall, latency and memory reports across settings.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Vector files and exact search** (add) | I'm building a nearest-neighbour search index in C++ called annidx, which stores vectors and finds the closest ones to a query, with an exact search to judge the faster methods against. Begin with the groundwork: a compact binary file for vectors with a header giving count, dimension and element type, a generator that makes clustered data from a seed, and an exact top-k search under squared Euclidean distance, inner product and cosine similarity. Print the ids and distances for a query and the time per query. | On the 20-point set the top 5 for three queries match the hand-worked ids and distances under all three measures; on the large set the results equal those of a separate plain double-loop test routine for 200 queries, and the header read back gives 100,000 and 16. | A generated set of 100,000 vectors of 16 dimensions in 64 unequal clusters (about 6.4 MB), 1,000 query vectors drawn near the clusters, and a tiny set of 20 three-dimensional points whose neighbours are worked out by hand. | See S1 | None new |
| 2 | **Clustering index with inverted lists** (add) | Now the first fast method. Split the vectors into groups by k-means, store for each group the list of vectors assigned to it, and answer a query by looking only inside the few groups whose centres are nearest. I need to choose the number of groups and the number probed per query, save the index to a file and open it again, and see how many distance computations a query cost. | On the 3-blob set k-means with 3 groups puts every point with its own blob; on the large set, probing 8 of 256 groups returns at least 90 percent of the true top 10 averaged over the 1,000 queries while computing under 6 percent of the distances, and probing all 256 equals exact search. | The 100,000 vector set, an index built with 256 groups, and a small set of 600 points in 3 well-separated blobs where the right grouping is obvious. | See S2 | None new |
| 3 | **Ground truth and recall reports** (add) | I can't judge any of this without a proper measuring bench. Build one: compute and save the true neighbours for a query set once, then for any index and setting report recall at k, queries per second, the median and 99th percentile query time, distance computations and index size. Sweep a setting over a range and print the trade-off table, and save it as a delimited file. | The exact method scores recall 1.000 against the ground truth; the sweep over 1, 2, 4, 8, 16 and 32 probes prints six rows in which recall never falls as probes rise; a rerun with the same seed gives identical recall and computation counts. | The 100,000 vector set with its 1,000 queries and a saved ground-truth file of the true top 100 for each (under 1 MB), plus a second set of 50,000 vectors of 32 dimensions with heavy-tailed lengths for inner-product tests. | See S3 | None new |
| 4 | **Layered neighbour-graph index** (add) | The method I expect to win at high recall is a graph: every vector is linked to a handful of near neighbours, with sparser layers on top for long jumps, and a query walks greedily down the layers and then widens its search at the bottom. Build it by inserting vectors one at a time, with the link count and the build and search widths as settings, and save and reopen it. | With 16 links per vector and a search width of 64 the graph reaches recall at 10 of at least 0.97 on the 1,000 queries while computing fewer distances than the clustering index needs for the same recall; the saved index reopens and gives identical answers. | The 100,000 vector set, the 50,000 vector inner-product set, and a 2,000 vector set small enough that the graph's links can be checked against exact neighbours. | See S4 | None new |
| 5 | **Distance kernels and memory layout** (optimise) | Everything spends its time in the distance routine and in chasing memory. Measure the exact search, the clustering index and the graph on 400,000 vectors of 64 dimensions generated in memory and thrown away afterwards, and tell me where the time goes for each. Then speed them up with results unchanged, and give me before and after queries per second and memory. | The results file gives queries per second before and after for all three methods; recall and distance-computation counts on the 100,000 set are identical to the saved report; exact search results are bit-identical where the summation order is kept and within 1e-5 relative where it is not, with that stated. | An in-memory generated set of 400,000 vectors of 64 dimensions with 2,000 queries, never written to disk, and the saved report from the bench for the 100,000 vector set to confirm recall is unchanged. | See S5 | None new |
| 6 | **Quantised vectors and re-ranking** (add) | Full vectors take too much memory. Add compression: split each vector into sub-vectors and replace each with the number of its nearest entry in a small trained codebook, so a 64-dimension vector becomes 8 or 16 bytes. Compare a query against the codes through per-query lookup tables, then re-rank the best candidates with the full vectors read from disk. I also want a simpler scalar method that squeezes each dimension to 8 bits. | With 8 sub-vectors of 256 entries each the codes take 8 bytes per vector; recall at 10 from codes alone is printed and rises to at least 0.95 after re-ranking the top 100 with full vectors; the measured compression error equals the sum of the per-sub-vector errors within rounding. | The 100,000 vector set and a 30,000 vector set of 64 dimensions (7.7 MB, generated, used and deleted within the run), each with ground truth for 500 queries. | See S6 | None new |
| 7 | **Earlier index files and text vectors** (support) | The index file layout has changed several times as methods were added, and I have files written by the earlier layouts that I must keep opening. Give the files a proper versioned container with sections and checksums, keep reading every earlier layout exactly as it was, and convert old to new on request. While you are in the readers, also accept vectors as plain text, one row of numbers per line, with or without a leading id, without disturbing the binary path. | All twelve old files open and answer 200 queries identically to their recorded results; each converts to the new container and the converted file gives the same answers; the text file loads to the same vectors as its binary twin, exact to the printed digits. | Twelve index files written by the layouts of the earlier sessions (clustering, graph, with and without codes; regenerated by a kept copy of the old writers inside the tests), and text vector files of 20,000 rows with spaces, commas or tabs between values. | See S7 | None new |
| 8 | **One interface behind every index** (refactor) | Exact search, the clustering index, the graph and the compressed variants were each written with their own build, search, save and report code, and the bench and command line are full of special cases for each. Put them behind one shared interface for build, add, search, save, open and describe, with storage of vectors and codes separated from the search structure, so that a new combination is a matter of configuration. Nothing that is printed or saved may change. | The full test suite passes; all 30 configurations reproduce their saved recall and distance-computation counts exactly; index files written after the work are byte-identical to those written before for the same seed; queries per second are within 5 percent. | The saved bench reports for 30 configurations on the 100,000 vector set, the 12 old and 12 converted index files, and the result files for 200 queries on each. | See S8 | None new |
| 9 | **Filters, deletes and updates** (add) | Real queries come with conditions: nearest vectors where a category equals something, a number lies in a range, or a tag is present. And entries get deleted and replaced. Add attributes stored beside each vector, a small filter expression, filtered search on every index kind that stays accurate when only one entry in a thousand passes, and deletes and updates that take effect at once and can be cleaned up later. | For each of the four selectivities every index returns only entries that pass the filter and reaches recall at 10 of at least 0.9 against filtered ground truth; after deleting 10,000 entries none of them appears in any of 1,000 query results. | The 100,000 vector set with three generated attributes per entry (a category of 20 values with skewed frequencies, an integer from 0 to 9,999, and a set of up to 4 tags from 50), and ground truth computed by exact filtered search for filters passing 50, 10, 1 and 0.1 percent of entries. | See S9 | None new |
| 10 | **Files that survive damage** (reliability) | Go through the on-disk side and the awkward inputs looking for faults, and fix what you find with a test for each. I want every way an index file can be cut short or altered to give a clear refusal, never a crash or silent wrong answers; a save interrupted at any point must leave the previous file usable; and extreme inputs must behave. Then tell me what you found and what each fix was. | All 4,000 damaged files are either refused with a message naming the section and the reason or, if the damage is in padding, answer identically to the original; no run ends by a signal; every fault found is listed with the test that now guards it. | Twenty index files of every kind, each damaged in 200 generated ways (truncation at random lengths, flipped bytes in each section, swapped sections, zeroed directory entries), and vector sets at the extremes: 1 vector, k larger than the count, dimension 1, dimension 2,048, all vectors identical. | See S10 | None new |

## Session plans

### S1 — Vector files and exact search (add)

**Turn-1 intent:** I'm building a nearest-neighbour search index in C++ called annidx, which stores vectors and finds the closest ones to a query, with an exact search to judge the faster methods against. Begin with the groundwork: a compact binary file for vectors with a header giving count, dimension and element type, a generator that makes clustered data from a seed, and an exact top-k search under squared Euclidean distance, inner product and cosine similarity. Print the ids and distances for a query and the time per query.

**Fixtures:** A generated set of 100,000 vectors of 16 dimensions in 64 unequal clusters (about 6.4 MB), 1,000 query vectors drawn near the clusters, and a tiny set of 20 three-dimensional points whose neighbours are worked out by hand.

**Hidden checks:** On the 20-point set the top 5 for three queries match the hand-worked ids and distances under all three measures; on the large set the results equal those of a separate plain double-loop test routine for 200 queries, and the header read back gives 100,000 and 16.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Settle ties and odd values: equal distances must come back in id order every time, and vectors holding a not-a-number or infinite value must be refused when a file is written or read, with the row named. | A set with 10 duplicate vectors returns them in ascending id order on repeated runs, and a file with a not-a-number in row 417 is refused with that row number. |
| With ties settled | Keep the best k in a bounded heap, not by sorting everything, and add a batch mode that answers a file of queries and writes ids and distances to a results file. | For k of 1, 10 and 100 the heap results equal a full sort on 500 queries, and the results file for 1,000 queries has exactly 1,000 rows of k entries. |
| Next, for cosine similarity | Offer to normalise vectors to unit length when a file is built, record that in the header, and treat a zero-length vector as an error, since cosine has no meaning for it. | On a normalised file the cosine order equals the inner-product order and the Euclidean order for 200 queries, and a zero vector is refused with its row. |
| Should the file be larger than I want in memory | Read vectors through a window on the file in fixed blocks so an exact search needs memory for only one block and the heap, and print the peak memory used. | An exact search over the 100,000 vector file with a 1 MB block gives the same results as the in-memory search and prints a peak under 4 MB. |
| Once block reading works | Add 8-bit and 16-bit element types alongside 32-bit floats, with conversion between them and a stated rule for rounding and clipping. | Converting the float set to 8-bit and back changes each value by at most half a step, and the header and file size reflect the element type. |
| Given several element types | Add a describe command for a vector file: count, dimension, type, per-dimension minimum, maximum and mean, the mean vector length and the number of exact duplicates. | For the generated set the describe output shows 100,000 rows, the planted duplicate count of 25, and means within 0.01 of the figures the generator printed. |

### S2 — Clustering index with inverted lists (add)

**Turn-1 intent:** Now the first fast method. Split the vectors into groups by k-means, store for each group the list of vectors assigned to it, and answer a query by looking only inside the few groups whose centres are nearest. I need to choose the number of groups and the number probed per query, save the index to a file and open it again, and see how many distance computations a query cost.

**Fixtures:** The 100,000 vector set, an index built with 256 groups, and a small set of 600 points in 3 well-separated blobs where the right grouping is obvious.

**Hidden checks:** On the 3-blob set k-means with 3 groups puts every point with its own blob; on the large set, probing 8 of 256 groups returns at least 90 percent of the true top 10 averaged over the 1,000 queries while computing under 6 percent of the distances, and probing all 256 equals exact search.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After probing all groups equals exact search | Make the starting centres sound: seed them by picking each next centre with chance proportional to squared distance from those already chosen, and compare the final clustering error against uniform random starts over several seeds. | Over 10 seeds the mean clustering error with spread-out seeding is lower than with random starts, and both figures are printed. |
| Where a group ends up empty or huge | Repair empty groups during training by splitting the largest, and report the size spread of the lists, since a few giant lists ruin query time. | Training with 1,024 groups on the uneven data ends with no empty group, and the report prints the smallest, median and largest list sizes. |
| With balanced lists | Train on a sample when the set is large, then assign everything, and show how recall changes when training uses 5, 20 and 100 percent of the vectors. | The printed table shows recall at 8 probes within 2 points between the 20 percent and the full training runs, with training time for each. |
| Once the index file reopens | Lay the file out so each list is one contiguous run with a directory at the front, and answer a query by reading only the probed lists from disk. | A query probing 8 lists on a freshly opened file reads a printed byte count under 5 percent of the file, and its results equal the in-memory index. |
| Next, to cut the cost of finding near centres | With thousands of groups, comparing the query to every centre becomes the bottleneck. Add a second level: cluster the centres themselves and search that first. | With 4,096 groups the two-level centre search computes under a quarter of the centre distances and loses less than 1 point of recall at equal probes. |
| Should a query fall between groups | Store each vector's residual from its centre in the lists and let a vector near a boundary be assigned to its two nearest groups when I ask, reporting the growth in index size. | Double assignment for boundary vectors raises recall at 4 probes by a printed amount and the size growth printed is below 30 percent. |
| For adding to a trained index | Append new vectors to the lists of a saved index without retraining, and report when the lists have drifted enough that retraining is advised. | After appending 20,000 vectors from a shifted distribution the drift report fires, and queries still return the appended vectors where they are true neighbours. |

### S3 — Ground truth and recall reports (add)

**Turn-1 intent:** I can't judge any of this without a proper measuring bench. Build one: compute and save the true neighbours for a query set once, then for any index and setting report recall at k, queries per second, the median and 99th percentile query time, distance computations and index size. Sweep a setting over a range and print the trade-off table, and save it as a delimited file.

**Fixtures:** The 100,000 vector set with its 1,000 queries and a saved ground-truth file of the true top 100 for each (under 1 MB), plus a second set of 50,000 vectors of 32 dimensions with heavy-tailed lengths for inner-product tests.

**Hidden checks:** The exact method scores recall 1.000 against the ground truth; the sweep over 1, 2, 4, 8, 16 and 32 probes prints six rows in which recall never falls as probes rise; a rerun with the same seed gives identical recall and computation counts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the sweep table prints | Count recall properly when distances tie at the k-th place: an answer at the same distance as the true k-th neighbour is correct even if its id differs. | On a set with many duplicated vectors the tie-aware recall of exact search is 1.000 while the id-only figure printed beside it is lower. |
| With ties counted fairly | Add further quality figures: recall at 1, 10 and 100, the ratio of returned distance to true distance, and the share of queries with perfect answers. | For exact search every ratio is 1.000 and the perfect share is 100 percent; for 2 probes the ratio is above 1 and printed to three places. |
| Next, for steady timings | Make timing trustworthy: warm up, repeat, discard outliers by a stated rule, time single queries and batches separately, and print the spread between repeats. | Five repeats of one configuration print a spread under 10 percent of the median, and the report says how many warm-up queries were discarded. |
| Should two settings give the same recall | Mark the settings that are not beaten on both recall and speed by any other, so I can see the useful frontier at a glance in the table. | In a sweep of 24 configurations the marked rows form a set where recall strictly rises as speed falls, verified by a test on the saved table. |
| Once reports are saved | Compare two saved reports and flag any configuration whose recall dropped by more than a tolerance or whose computation count rose, for use after any later change. | Comparing a report with a copy in which one recall was lowered by 0.03 flags exactly that row and exits with a non-zero code. |

### S4 — Layered neighbour-graph index (add)

**Turn-1 intent:** The method I expect to win at high recall is a graph: every vector is linked to a handful of near neighbours, with sparser layers on top for long jumps, and a query walks greedily down the layers and then widens its search at the bottom. Build it by inserting vectors one at a time, with the link count and the build and search widths as settings, and save and reopen it.

**Fixtures:** The 100,000 vector set, the 50,000 vector inner-product set, and a 2,000 vector set small enough that the graph's links can be checked against exact neighbours.

**Hidden checks:** With 16 links per vector and a search width of 64 the graph reaches recall at 10 of at least 0.97 on the 1,000 queries while computing fewer distances than the clustering index needs for the same recall; the saved index reopens and gives identical answers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After recall passes 0.97 | Choose neighbours with care: when a vector has more candidates than slots, prefer ones that are not closer to an already chosen neighbour than to the vector itself, so links spread in different directions and clusters stay connected. | On the unevenly clustered set the spread-out rule gives higher recall at equal width than simply keeping the closest, and the count of vectors unreachable from the entry point is 0. |
| With neighbour choice improved | Check the graph's health: every node reachable from the entry point at the bottom layer, link counts within the limit, links pointing both ways where the method requires, and layer sizes falling off at the expected rate. | The check command passes on a fresh index and names the node and layer when a test corrupts one link in a copy. |
| Next, to build faster | Insert with several threads, locking only the nodes being relinked, and show that recall matches the single-thread build within noise. | A 4-thread build finishes in under 40 percent of the single-thread time and recall at width 64 differs by less than 0.005, with both printed. |
| Should inner product be the measure | Graph search assumes a proper distance, and inner product is not one. Handle it by adding one extra dimension so the problem becomes a Euclidean one, and prove the order of results is unchanged. | On the heavy-tailed set the transformed graph reaches recall at 10 above 0.95 against inner-product ground truth, where the untransformed attempt scores lower in the same table. |
| Once both measures work | Let the search stop early when the candidate list has not improved for a set number of steps, and report the saving against the fixed-width search. | At equal recall within 0.005 the early-stop search computes at least 15 percent fewer distances, shown in the sweep table. |
| Given a saved graph on disk | Order the nodes in the file so that neighbours tend to sit near each other, and measure how many distinct 4 KB blocks a query touches before and after. | The mean blocks touched per query drops by a printed factor of at least 1.5 and answers are unchanged after ids are mapped back. |

### S5 — Distance kernels and memory layout (optimise)

**Turn-1 intent:** Everything spends its time in the distance routine and in chasing memory. Measure the exact search, the clustering index and the graph on 400,000 vectors of 64 dimensions generated in memory and thrown away afterwards, and tell me where the time goes for each. Then speed them up with results unchanged, and give me before and after queries per second and memory.

**Fixtures:** An in-memory generated set of 400,000 vectors of 64 dimensions with 2,000 queries, never written to disk, and the saved report from the bench for the 100,000 vector set to confirm recall is unchanged.

**Hidden checks:** The results file gives queries per second before and after for all three methods; recall and distance-computation counts on the 100,000 set are identical to the saved report; exact search results are bit-identical where the summation order is kept and within 1e-5 relative where it is not, with that stated.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first profile | Write the distance loops so the compiler can turn them into wide instructions: several independent accumulators, no hidden aliasing, aligned storage; show the gain per dimension count. | The table for 16, 64 and 256 dimensions shows at least a twofold gain at 64 and above, and results stay within the stated tolerance of the plain loop. |
| With the kernel faster | For squared Euclidean distance against many stored vectors, keep each vector's squared length ready and use the dot-product form, with a guard for the loss of accuracy when two vectors are nearly equal. | The dot-product form matches the direct form on 1 million random pairs within 1e-4 relative, and nearly equal pairs never come out negative. |
| Next, in the graph search | Replace the general-purpose visited set with a per-thread array of visit stamps, keep each node's links and vector in one block, and ask for the next node's memory ahead of use. | Graph queries per second rise by at least 30 percent at width 64 with the visited list of every query identical to before on a 200-query trace. |
| Should exact search still scan too much | Give up on a candidate part-way through its dimensions once its partial distance already exceeds the worst kept result, checking every 16 dimensions. | On 64-dimension data the mean dimensions examined per candidate falls below 40 and the top-k results are identical. |
| Once single queries are quick | Answer a batch of queries across threads with no shared mutable state, and show throughput for 1, 2, 4 and 8 threads. | Throughput at 4 threads is at least 3 times the single-thread figure and the results file is byte-identical for every thread count. |

### S6 — Quantised vectors and re-ranking (add)

**Turn-1 intent:** Full vectors take too much memory. Add compression: split each vector into sub-vectors and replace each with the number of its nearest entry in a small trained codebook, so a 64-dimension vector becomes 8 or 16 bytes. Compare a query against the codes through per-query lookup tables, then re-rank the best candidates with the full vectors read from disk. I also want a simpler scalar method that squeezes each dimension to 8 bits.

**Fixtures:** The 100,000 vector set and a 30,000 vector set of 64 dimensions (7.7 MB, generated, used and deleted within the run), each with ground truth for 500 queries.

**Hidden checks:** With 8 sub-vectors of 256 entries each the codes take 8 bytes per vector; recall at 10 from codes alone is printed and rises to at least 0.95 after re-ranking the top 100 with full vectors; the measured compression error equals the sum of the per-sub-vector errors within rounding.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After re-ranking lifts recall | Use the compressed codes inside the clustering index, coding each vector's residual from its group centre, which is smaller and codes better than the vector itself. | At equal code size the residual-coded index gives a lower printed compression error and higher recall before re-ranking than coding raw vectors. |
| With residual codes working | Before coding, rotate the space so the variance is spread evenly over the sub-vectors, learning the rotation by alternating between fitting codebooks and solving for the best rotation. | On data with a few dominant dimensions the learned rotation lowers compression error by a printed amount of at least 15 percent, and the rotation matrix times its transpose is the identity within 1e-5. |
| Next, for the scalar method | Pick each dimension's range from trimmed percentiles, not the extremes, and compute distances directly on the 8-bit codes with integer arithmetic. | With trimmed ranges recall at 10 on scalar codes is above 0.93 on data with planted outliers, where min-max ranges score lower in the same table. |
| Should 4-bit codebooks be enough | Add 16-entry codebooks, with lookup tables small enough to sit in processor registers, scanning codes in blocks, and compare speed and recall against the 256-entry form at equal bytes. | The table shows the 4-bit form scanning at least 3 times as many codes per second, with recall after re-ranking within 0.02 of the 8-bit form. |
| Once codes plug into both indexes | Let the graph index walk on compressed vectors held in memory and fetch full vectors from disk only for the final re-rank, and report resident memory. | Resident memory for the 64-dimension set drops to under a third of the full-vector graph, with recall at 10 above 0.95 after re-ranking 50 candidates. |
| Given every method in the bench | Print one table: bytes per vector, build time, recall at 10 and queries per second for exact, clustering, graph, and each with product and scalar codes. | The table has a row per combination, exact search shows recall 1.000, and every compressed row shows fewer bytes per vector than its uncompressed partner. |
| In case the codebooks were trained on other data | Detect a mismatch between codebooks and the vectors being coded by tracking mean compression error, and refuse or warn past a threshold. | Coding the 32-dimension heavy-tailed set with codebooks trained on shifted data triggers the warning, with both error figures printed. |

### S7 — Earlier index files and text vectors (support)

**Turn-1 intent:** The index file layout has changed several times as methods were added, and I have files written by the earlier layouts that I must keep opening. Give the files a proper versioned container with sections and checksums, keep reading every earlier layout exactly as it was, and convert old to new on request. While you are in the readers, also accept vectors as plain text, one row of numbers per line, with or without a leading id, without disturbing the binary path.

**Fixtures:** Twelve index files written by the layouts of the earlier sessions (clustering, graph, with and without codes; regenerated by a kept copy of the old writers inside the tests), and text vector files of 20,000 rows with spaces, commas or tabs between values.

**Hidden checks:** All twelve old files open and answer 200 queries identically to their recorded results; each converts to the new container and the converted file gives the same answers; the text file loads to the same vectors as its binary twin, exact to the printed digits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the twelve old files open | Make the container describe itself: a list command prints each section with its kind, offset, length and checksum, and the settings the index was built with. | Listing a graph-with-codes file shows header, vectors, links, codebooks and codes sections whose lengths sum to the file size. |
| With sections listed | Record byte order and element sizes in the header and read a file written with the opposite byte order correctly, or refuse it clearly. | A file rewritten by a test with swapped byte order either opens with identical query results or is refused with a message naming byte order, as documented. |
| Where a text file has faults | Handle the real mess in text input: rows of the wrong length, blank lines, a header line, exponents, stray carriage returns; report the line and carry on or stop as I choose. | A 20,000-row file with 6 planted faults reports each with its line number, loads 19,994 rows in lenient mode and stops at the first in strict mode. |
| Next, to carry ids through | Let entries carry my own 64-bit ids instead of row numbers, kept in the index and returned by queries, with duplicates refused. | An index built from a text file with ids in the first column returns those ids, and a duplicated id is refused with both line numbers. |
| Should a newer file meet an older program | Decide the rule for unknown versions and unknown optional sections: skip what is marked optional, refuse what is not, and say which. | A file with an added optional section still opens, and one with an unknown required section is refused with the section kind printed. |

### S8 — One interface behind every index (refactor)

**Turn-1 intent:** Exact search, the clustering index, the graph and the compressed variants were each written with their own build, search, save and report code, and the bench and command line are full of special cases for each. Put them behind one shared interface for build, add, search, save, open and describe, with storage of vectors and codes separated from the search structure, so that a new combination is a matter of configuration. Nothing that is printed or saved may change.

**Fixtures:** The saved bench reports for 30 configurations on the 100,000 vector set, the 12 old and 12 converted index files, and the result files for 200 queries on each.

**Hidden checks:** The full test suite passes; all 30 configurations reproduce their saved recall and distance-computation counts exactly; index files written after the work are byte-identical to those written before for the same seed; queries per second are within 5 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the saved reports reproduce | Describe an index by a short text recipe, such as groups 256, codes 8 by 8, re-rank 100, parsed in one place and stored in the file, and build any index from its recipe. | Each of the 30 configurations is rebuilt from the recipe printed by describe and yields a byte-identical file. |
| With recipes in place | Show the shape pays off by composing something that did not exist: a clustering index whose centres are searched by a small graph, with no new search code. | The composed index builds from a recipe alone, reaches the recall of the two-level centre search within 0.01, and adds under 100 lines. |
| Where the bench had special cases | Have the bench discover each index's tunable settings and their ranges from the interface, so sweeps need no per-method code. | The sweep command run on each index kind lists its settings without a kind-specific branch, and the old sweep tables are reproduced exactly. |
| Once the code is in its new places | Update the notes on how the program is organised: the layers from file container to storage to search structure, what a new method must implement, and the rules for thread safety. | The notes list every interface function, and a test confirms each index kind implements all of them. |

### S9 — Filters, deletes and updates (add)

**Turn-1 intent:** Real queries come with conditions: nearest vectors where a category equals something, a number lies in a range, or a tag is present. And entries get deleted and replaced. Add attributes stored beside each vector, a small filter expression, filtered search on every index kind that stays accurate when only one entry in a thousand passes, and deletes and updates that take effect at once and can be cleaned up later.

**Fixtures:** The 100,000 vector set with three generated attributes per entry (a category of 20 values with skewed frequencies, an integer from 0 to 9,999, and a set of up to 4 tags from 50), and ground truth computed by exact filtered search for filters passing 50, 10, 1 and 0.1 percent of entries.

**Hidden checks:** For each of the four selectivities every index returns only entries that pass the filter and reaches recall at 10 of at least 0.9 against filtered ground truth; after deleting 10,000 entries none of them appears in any of 1,000 query results.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the four selectivities pass | Choose the plan by selectivity: when few entries pass, collect them from an attribute index and compare them directly; when many pass, search the index and skip failures. Estimate selectivity from stored counts and print the plan chosen. | The 0.1 percent filter is answered by direct comparison of about 100 entries with recall 1.000, the 50 percent filter by index search, and the output names the plan for each. |
| With plans chosen by selectivity | In the graph, filtered search breaks when passing nodes are cut off from each other. Keep walking through failing nodes for connectivity while only collecting passing ones, and widen the search as selectivity drops. | At 1 percent selectivity the graph reaches recall at 10 above 0.9, where the naive skip-failing-nodes walk scores lower in the same printed table. |
| Next, for the filter language | Support and, or, not, ranges, set membership and tag containment with brackets, and report a malformed filter with the position of the mistake. | Forty filter expressions evaluate to the same entry sets as a brute-force evaluator, and five malformed ones each report a column. |
| Should deleted entries pile up | Deletes are marks at first. Add a clean-up that rebuilds lists and repairs graph links around removed nodes so recall does not decay, and report recall before and after. | After deleting 30 percent of entries, recall on the remainder is printed before and after clean-up, and afterwards it is within 0.01 of a fresh build on the same remainder. |
| Once clean-up restores recall | Make an update of a vector under an existing id appear as one change: a query never sees both the old and new vector or neither, even while other threads search. | A test with 4 searching threads and 1 updating thread over 50,000 updates finds no result set containing an id twice or a stale vector after its update returned. |
| Given attributes on disk | Store attributes in their own section with per-list and per-block summaries, the minimum and maximum of numbers and a small bit signature of tags, so whole lists can be skipped by a filter. | A narrow range filter on data sorted by that number skips a printed share above 90 percent of lists, with results unchanged. |

### S10 — Files that survive damage (reliability)

**Turn-1 intent:** Go through the on-disk side and the awkward inputs looking for faults, and fix what you find with a test for each. I want every way an index file can be cut short or altered to give a clear refusal, never a crash or silent wrong answers; a save interrupted at any point must leave the previous file usable; and extreme inputs must behave. Then tell me what you found and what each fix was.

**Fixtures:** Twenty index files of every kind, each damaged in 200 generated ways (truncation at random lengths, flipped bytes in each section, swapped sections, zeroed directory entries), and vector sets at the extremes: 1 vector, k larger than the count, dimension 1, dimension 2,048, all vectors identical.

**Hidden checks:** All 4,000 damaged files are either refused with a message naming the section and the reason or, if the damage is in padding, answer identically to the original; no run ends by a signal; every fault found is listed with the test that now guards it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the damaged files are all refused cleanly | Interrupt saving at every write call in turn using a test file layer that fails on demand, and check that reopening always gives either the complete old index or the complete new one. | For a save of about 300 write calls, all 300 interruption points reopen to an index whose checksum equals the old or the new, and leftover temporary files are removed on open. |
| With interrupted saves safe | Check the degenerate data cases through every index kind: all-identical vectors, fewer vectors than groups, fewer than the link count, and k above the number of entries passing a filter. | Each case builds, returns as many results as exist with no repeats, and a k of 50 on 7 passing entries returns exactly 7. |
| Where numbers could go wrong quietly | Look for accuracy traps: very large vector lengths where squared distance overflows single precision, tiny differences lost by the dot-product form, and integer overflow in 8-bit code distances. | Vectors scaled by 1e18 give finite, correctly ordered distances or a clear refusal, and code distances at the maximum possible value match a 64-bit reference. |
| Next, against an independent answer | Build random small indexes of every kind with settings turned up to the point where they must be exact, and compare thousands of queries against brute force, with and without filters and deletes. | Across 500 random indexes and 20 queries each, every result set equals brute force under the tie rule, and any mismatch would print the seed that reproduces it. |
| Should several programs share one file | Decide what happens when two processes open the same index and one of them saves: readers must keep a consistent view, and a second writer must be refused. | A test with a reader holding the file open across a save by another process sees unchanged answers until it reopens, and a second writer exits with a clear message. |
| Finally for resource limits | Make running out of disk space or memory during a build end with a message and no half-written index left under the final name. | A build run against the failing file layer set to refuse writes after 2 MB exits with a disk-full message and the final file name does not exist. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/new-220/catalog/MORE_50.md)
