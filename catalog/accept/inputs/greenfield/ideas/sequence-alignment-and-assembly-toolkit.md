# sequence-alignment-and-assembly-toolkit — Sequence alignment and assembly toolkit

## Persona

Biology instructor who tries each tool on invented sequences with a known answer and reports what the output said.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I teach biology and need a command-line toolkit my students can use to align and assemble made-up DNA sequences and then see how good the result is. The difficulty is the same as with real data: reads contain errors, genomes contain repeats that tangle an assembly, either strand may be read, and a naive comparison of everything with everything is far too slow. The product needs readers and writers for sequence files, pairwise alignment with proper gap scoring, a search index, read mapping, an overlap graph, an assembler, error correction, variant calling, a generator of invented genomes and reads, and scoring against the known truth.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Sequence file formats** (add) | I need to read and write sequence files: the plain kind with a header line starting with '>' followed by sequence lines, and the four-line read kind that carries a quality letter for each base. Also make a generator that invents a random genome and writes it out, so we have data to work with. | Reading each file and writing it back gives byte-identical output, and the same seed produces the same genome file twice while a different seed does not. | A generated random genome of 50,000 bases in 3 named sequences written in the plain format with 60-base lines, and a read file of 200 four-line records of 100 bases with random quality letters, both from seed 1. | See S1 | None new |
| 2 | **Pairwise alignment** (add) | Line up two sequences for me. I want the best end-to-end alignment with a score, shown as two rows with a match line between them, for sequences of a few hundred bases. | The output prints a score and three rows (sequence, match line, sequence) of equal length; stripping gaps from the two rows gives back the inputs and the score equals the sum recomputed from the rows. | Two generated sequences of 300 bases where the second is a copy of the first with 10 swaps, 3 inserted bases and 3 deleted bases at known places from a seed. | See S2 | None new |
| 3 | **Scoring schemes and gaps** (add) | The scoring needs to be realistic. Let me set the match and mismatch scores and make opening a gap cost more than extending one, so one long gap beats many small ones. | With match +2, mismatch -3, gap open -5 and extend -1, the block-deletion pair aligns with exactly one 12-column gap and its score equals the hand sum; changing the settings on the command line changes the printed score. | Twenty generated pairs of 200-base sequences, including one pair where the second lacks a single block of 12 bases and one where it lacks 12 scattered single bases. | See S3 | None new |
| 4 | **Index for fast search** (add) | Comparing a read against a whole genome with full alignment is too slow. Build an index of the genome so I can find every exact place a short word occurs, in a fraction of a second. | Every query's list of positions equals the list from a plain left-to-right scan, the planted copies show at least three hits, and 1,000 lookups finish in well under a second with the time printed. | A generated genome of 200,000 bases with one 500-base stretch copied to three places, and a list of 1,000 query words of 12 bases, 900 drawn from the genome and 100 random. | See S4 | None new |
| 5 | **Read mapping** (add) | Now map reads to the genome: for each simulated read, find where it came from using the index for candidates and alignment to confirm, and write one result line per read. | The output has exactly 20,000 lines, one per read in input order, each with a position and strand or an unmapped mark, and at least 95 percent of positions are within 5 bases of the truth. | A generated genome of 500,000 bases and 20,000 simulated reads of 100 bases with a 1 percent error rate and a truth file of origins, all from a seed. | See S5 | None new |
| 6 | **Overlap graph** (add) | For assembly I have no reference. Find all pairs of reads where the end of one overlaps the start of another by at least a set length, allowing a few errors, and build a graph from them. | With a minimum overlap of 40 the output lists read pairs with overlap length and error count, and at least 95 percent of the true overlaps worked out from the recorded origins appear with no pair between reads that are far apart. | A generated genome of 20,000 bases without repeats and 2,000 simulated reads of 200 bases with a 0.5 percent error rate and recorded origins. | See S6 | None new |
| 7 | **Assembly into longer sequences** (add) | Turn the overlap graph into long sequences. Walk the unbranched paths, merge the reads along each path into one consensus sequence, and write the results as a sequence file. | A sequence file is written whose pieces each match a stretch of the true genome at 99.5 percent identity or better, and no base of any piece falls outside what the reads cover. | The overlap graph from a generated repeat-free genome of 20,000 bases covered 20-fold by 200-base reads with a 0.5 percent error rate, with the true genome kept for comparison. | See S7 | None new |
| 8 | **Error correction** (add) | Read errors hurt both mapping and assembly. Before assembly, fix errors in reads by counting short words across all reads: a word seen only once or twice is probably a mistake. | After correction the number of bases that differ from the error-free reads falls by at least 80 percent, and both counts are printed. | A generated genome of 100,000 bases and 30,000 simulated reads of 100 bases at 30-fold coverage with a 1 percent swap error rate, plus the error-free version of each read from the truth file. | See S8 | None new |
| 9 | **Variant calling** (add) | Make a second genome that differs from the first by planted changes: single-base swaps, small insertions and deletions. Simulate reads from it, map them to the first genome, and list where the two differ. | The printed list of differences contains at least 90 percent of the 200 planted changes at the right position and with the right bases, with fewer than 10 entries that were not planted. | A first genome of 200,000 bases and a second made from it with 150 planted swaps, 25 insertions and 25 deletions of 1 to 5 bases listed in a truth file, with 60,000 reads of 100 bases simulated from the second. | See S9 | None new |
| 10 | **Evaluation against known truth** (add) | Give me a single scoring command: compare any result with the truth from the generator and print how good it was, so students can try settings and see the effect. | The scoring command prints a correct share for each result file, the good one scores higher, and scoring the truth against itself prints 100 percent. | A truth file from the read simulator for 10,000 reads on a 100,000-base genome and two mapping results for those reads, one made with good settings and one deliberately made with a weak setting. | See S10 | None new |

## Session plans

### S1 — Sequence file formats (add)

**Turn-1 intent:** I need to read and write sequence files: the plain kind with a header line starting with '>' followed by sequence lines, and the four-line read kind that carries a quality letter for each base. Also make a generator that invents a random genome and writes it out, so we have data to work with.

**Fixtures:** A generated random genome of 50,000 bases in 3 named sequences written in the plain format with 60-base lines, and a read file of 200 four-line records of 100 bases with random quality letters, both from seed 1.

**Hidden checks:** Reading each file and writing it back gives byte-identical output, and the same seed produces the same genome file twice while a different seed does not.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print statistics for a file: number of sequences, total length, shortest, longest, the length that half the bases sit above, and the share of G and C. | The statistics for the sample print 3 sequences and a total of 50,000, and shortest, longest, half-length and G+C share match values counted by a short independent script. |
| If the statistics are right on the sample | Report broken files clearly: a sequence with no header, letters that are not bases, quality lines of the wrong length, a file cut off mid-record, each with the line number. | Four broken files (no header, a letter Z, a short quality line, a record cut off mid-way) each give a message naming the fault and its line number, with a failure exit code. |
| Once bad input is explained | Handle ambiguous base letters and mixed upper and lower case, with a choice to keep, mask or reject them. | A generated file with 20 ambiguous letters and lower-case stretches gives three outcomes: kept unchanged, 20 bases masked as N, or rejected with the first offending line number. |
| If odd letters are handled | Add tools to take the reverse complement, cut out a region by name and position, and translate to protein in all six reading frames. | Reverse complement applied twice returns the original, a cut of chr2 positions 101 to 200 gives 100 bases matching the source, and translating a planted 30-base gene shows the expected 10-letter protein in exactly one of six frames. |
| Once those tools work | Add a read simulator: from a genome, make reads of a chosen length and coverage with a seeded error rate for swaps, insertions and deletions, and record where each read truly came from. | Simulating 100-base reads at 20-fold coverage from the 50,000-base genome gives 10,000 reads, the truth file has one line per read, and with error rate 0 every read equals the genome at its recorded place and strand. |
| If a large file is slow | Read a genome of 5 million bases and 500,000 reads without holding everything in memory at once, and report the time. | A generated 5-million-base genome with 500,000 reads is processed with printed time and peak memory well below the file size, and the statistics match a count made by a line-by-line script. |

### S2 — Pairwise alignment (add)

**Turn-1 intent:** Line up two sequences for me. I want the best end-to-end alignment with a score, shown as two rows with a match line between them, for sequences of a few hundred bases.

**Fixtures:** Two generated sequences of 300 bases where the second is a copy of the first with 10 swaps, 3 inserted bases and 3 deleted bases at known places from a seed.

**Hidden checks:** The output prints a score and three rows (sequence, match line, sequence) of equal length; stripping gaps from the two rows gives back the inputs and the score equals the sum recomputed from the rows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add the local kind that finds the best matching stretch inside two longer sequences, and report its start and end in both. | A 60-base stretch planted in two otherwise random 1,000-base sequences is reported with start and end positions in both that match where it was planted. |
| If local alignment finds a planted match | Add the mixed kind where a short sequence must align fully but may sit anywhere inside a long one. | A 50-base sequence planted at position 400 of a 2,000-base one aligns over its full length with the reported long-sequence start at 400 and no cost for the unaligned ends. |
| Once all three kinds work | Report the alignment in a compact edit string (runs of match, mismatch, insert, delete) and the percent identity, and rebuild the two rows from that string to prove it is right. | The edit string's run lengths add up to the two sequence lengths, percent identity equals matches over columns, and the rows rebuilt from the string equal the rows printed by the aligner. |
| If the edit string round-trips | Align two sequences of 20,000 bases each without the memory growing with the product of their lengths, and show the score equals the simple method on smaller cases. | Two generated 20,000-base sequences align with printed peak memory far below the 400-million-cell table, and on 200 random pairs up to 500 bases the score equals the simple method every time. |
| Once the low-memory method works | Add a banded mode that only looks near the diagonal, and say clearly when the band was too narrow to be sure of the best answer. | With a band of 50 the similar pair gives the full-table score, and with a band of 2 on a pair needing a 20-base gap the output carries a warning that the band may be too narrow. |
| If equal-score alignments come out differently between runs | Fix the tie-breaking so the same input always gives the same alignment, and state the rule. | Aligning a pair with many equal-score answers (such as AAAA against AA) 20 times gives identical rows each time, and the stated tie rule is printed and matches the placement of the gap. |

### S3 — Scoring schemes and gaps (add)

**Turn-1 intent:** The scoring needs to be realistic. Let me set the match and mismatch scores and make opening a gap cost more than extending one, so one long gap beats many small ones.

**Fixtures:** Twenty generated pairs of 200-base sequences, including one pair where the second lacks a single block of 12 bases and one where it lacks 12 scattered single bases.

**Hidden checks:** With match +2, mismatch -3, gap open -5 and extend -1, the block-deletion pair aligns with exactly one 12-column gap and its score equals the hand sum; changing the settings on the command line changes the printed score.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show a pair of sequences where the simple gap cost and the open-plus-extend cost give visibly different alignments, and explain the difference in the output. | For one chosen pair the output shows both alignments, the gap counts differ (several short gaps against one long), and a printed line states the two gap totals and scores. |
| If that example behaves as expected | Read a full scoring table from a file so swaps between similar bases cost less than others, and reject a table that is not symmetric or has missing entries. | A generated 4 by 4 table file where A-G and C-T swaps cost less loads and changes the score of a test pair as expected, while a non-symmetric table and one with a missing entry are each refused with the cell named. |
| Once score tables load | Add protein alignment with a built-in amino acid scoring table that you derive from invented example alignments, and document how it was made. | The built-in 20 by 20 table is symmetric, the document lists the invented example alignments and counting rule, and re-running the derivation tool reproduces the table exactly. |
| If protein alignment works | Let gaps at the ends be free or charged as a choice, and show the effect on a short sequence against a long one. | A 40-base sequence against a 400-base one gives a higher score with free end gaps than with charged ones, and the difference equals the cost of the end gap columns. |
| Once end-gap choices work | Use the quality letters of reads so a mismatch at a doubtful base costs less than one at a confident base. | The same read with one mismatch scores higher when that base has a low quality letter than when it has a high one, and both scores are printed. |
| If the scored alignments are right | Estimate how surprising a score is by aligning 1,000 shuffled copies with a seed and reporting where the real score falls among them. | The shuffle test with a seed prints the real score, the rank among 1,000 shuffles and the share that scored as high; a planted related pair ranks first and a random pair ranks near the middle, with identical output on a repeat. |

### S4 — Index for fast search (add)

**Turn-1 intent:** Comparing a read against a whole genome with full alignment is too slow. Build an index of the genome so I can find every exact place a short word occurs, in a fraction of a second.

**Fixtures:** A generated genome of 200,000 bases with one 500-base stretch copied to three places, and a list of 1,000 query words of 12 bases, 900 drawn from the genome and 100 random.

**Hidden checks:** Every query's list of positions equals the list from a plain left-to-right scan, the planted copies show at least three hits, and 1,000 lookups finish in well under a second with the time printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Build a sorted index of all positions in the genome so I can look up a pattern of any length, and report the count and positions. | Patterns of length 5, 30 and 200 each return a count and sorted positions equal to a plain scan, and a pattern not in the genome returns a count of 0. |
| If lookups are correct against a simple scan | Save the index to a file and reopen it without rebuilding, and refuse an index that does not belong to the given genome. | The saved index reopens and answers the 1,000 queries identically without a build step in the log, and opening it with a different genome file is refused with a mismatch message. |
| Once the saved file reopens | Add a compact index of sampled short words that uses much less memory, and report its size beside the full index. | The compact index answers the same queries with the same positions, and a printed size table shows it is several times smaller than the full index. |
| If both indexes agree | Search both strands at once and report the strand of each hit. | A query that is the reverse complement of a genome stretch is found with a minus strand mark, and a query present on both strands lists hits for both. |
| Once strand search works | Find the longest exact matches between a read and the genome above a minimum length, for use as anchors later. | A 150-base read with two swaps planted at bases 50 and 100 reports three exact matches of about 49 bases each at consistent genome offsets, and nothing shorter than the minimum length. |
| If index building is slow | Build the index for a 5-million-base genome in reasonable time and report the build time, memory and lookups per second. | The 5-million-base build prints build time, peak memory and lookups per second, and a sample of 1,000 lookups still matches the plain scan. |

### S5 — Read mapping (add)

**Turn-1 intent:** Now map reads to the genome: for each simulated read, find where it came from using the index for candidates and alignment to confirm, and write one result line per read.

**Fixtures:** A generated genome of 500,000 bases and 20,000 simulated reads of 100 bases with a 1 percent error rate and a truth file of origins, all from a seed.

**Hidden checks:** The output has exactly 20,000 lines, one per read in input order, each with a position and strand or an unmapped mark, and at least 95 percent of positions are within 5 bases of the truth.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Because the simulator recorded the truth, report how many reads mapped to the right place, the wrong place, or not at all. | A summary prints right, wrong and unmapped counts that add up to 20,000 and match a recount made by joining the output with the truth file. |
| If most reads map correctly | Give each mapping a confidence figure that is low when a read fits two places almost equally well, and show reads from a repeated region getting low confidence. | On a genome with a 2,000-base exact repeat, reads lying wholly inside the repeat get a confidence near zero while reads elsewhere get high values, shown as two averages. |
| Once confidence is reported | Map paired reads that come from the two ends of one fragment, using the expected distance between them to settle doubtful cases. | With 10,000 pairs from 400-base fragments the output marks proper pairs, and the correct share among reads inside the repeat is higher than in single-read mode. |
| If pairs improve the correct share | Handle reads that hang off the end of the genome or that contain a long insertion, by trimming or splitting the alignment and saying so in the output. | Reads generated to overhang the genome end and reads carrying a planted 30-base insertion are mapped with a trim or split flag in their lines and positions matching the truth. |
| Once the hard reads are handled | Write the mappings in a tab-separated text format with name, position, strand, edit string and confidence, sorted by position, and read it back. | The tab-separated file has five named columns, its positions are in non-decreasing order, and reading it back and writing it again gives an identical file. |
| If mapping 500,000 reads is slow | Use several processor cores, keep the output order the same, and report reads per second. | Mapping 500,000 reads with 1 and with 4 workers gives byte-identical output files, and reads per second is printed for both with the 4-worker figure higher. |

### S6 — Overlap graph (add)

**Turn-1 intent:** For assembly I have no reference. Find all pairs of reads where the end of one overlaps the start of another by at least a set length, allowing a few errors, and build a graph from them.

**Fixtures:** A generated genome of 20,000 bases without repeats and 2,000 simulated reads of 200 bases with a 0.5 percent error rate and recorded origins.

**Hidden checks:** With a minimum overlap of 40 the output lists read pairs with overlap length and error count, and at least 95 percent of the true overlaps worked out from the recorded origins appear with no pair between reads that are far apart.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Avoid comparing every read against every other: use shared short words to pick candidate pairs and report how many pairs were tested against the total possible. | The filter prints pairs tested against the total possible (about 2 million), the tested share is under 10 percent, and the found overlaps are unchanged from the all-pairs run. |
| If the candidate filter keeps the true overlaps | Handle both strands, so a read can overlap the reverse complement of another, and keep the graph consistent. | With half the reads reverse-complemented the found share stays above 95 percent, and every link A-to-B has its mirror link between the reverse complements present in the graph. |
| Once strands are handled | Remove reads wholly contained inside other reads, and remove overlap links that are implied by two shorter ones, and report the graph size before and after. | The before and after sizes are printed, 50 planted reads cut from inside other reads are all removed, and no remaining link is implied by two other links when rechecked. |
| If the graph shrinks sensibly | Write the graph to a text file with one line per read and one per link, and reopen it. | The text file has one line per remaining read and one per link, counts match the printed sizes, and reopening and saving again gives an identical file. |
| Once the saved file reopens | Print graph statistics: number of separate pieces, dead ends, branch points, and the list of reads at branch points. | On a graph built from two separate genomes with one planted repeat, the statistics print 2 pieces and a nonzero branch-point count, and the listed branch reads overlap the repeat by their true positions. |
| If overlap finding on 50,000 reads is slow | Speed it up and report the time and the share of true overlaps found, using the simulator's truth. | The 50,000-read run prints time before and after and the share of true overlaps found, which stays within 1 percent of the slow version. |

### S7 — Assembly into longer sequences (add)

**Turn-1 intent:** Turn the overlap graph into long sequences. Walk the unbranched paths, merge the reads along each path into one consensus sequence, and write the results as a sequence file.

**Fixtures:** The overlap graph from a generated repeat-free genome of 20,000 bases covered 20-fold by 200-base reads with a 0.5 percent error rate, with the true genome kept for comparison.

**Hidden checks:** A sequence file is written whose pieces each match a stretch of the true genome at 99.5 percent identity or better, and no base of any piece falls outside what the reads cover.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report the assembly statistics: number of pieces, total length, longest piece, and the length that half the assembly sits above. | The statistics line gives piece count, total length, longest piece and half-length, and they equal the same figures computed by the session 1 statistics tool on the output file. |
| If a small genome without repeats comes back in one piece | Clean the graph first: clip short dead-end branches caused by read errors and pop small bubbles where two paths rejoin, and report what was removed. | The cleaning report lists how many dead-end branches and bubbles were removed, and the error-free 20,000-base data set now comes back as exactly one piece of 20,000 bases give or take a read length. |
| Once cleaning helps | Add a second assembler that works from short fixed-length words and their overlaps instead of whole reads, and compare both on the same data. | A side-by-side table shows pieces, total length and half-length for both assemblers on the same reads, and both outputs align to the true genome at 99 percent identity or better. |
| If both assemblers run | Make a genome with a repeat longer than the reads and show how the assembly breaks at it, naming the pieces on each side. | On a generated genome with a 600-base repeat present twice and 200-base reads, the assembly has at least 3 pieces and the output names which pieces end at each side of the repeat, matching the true positions. |
| Once the repeat break is shown | Use paired reads to order and orient the pieces across such gaps, joining them with a run of N of the estimated length. | With pairs from 1,000-base fragments the pieces are joined in the true order and direction, and each join holds a run of N whose length is within 100 of the true gap. |
| If assembling a 1-million-base genome at 30-fold coverage is slow | Speed it up and report time and peak memory. | The 1-million-base, 30-fold run prints time and peak memory before and after, and the half-length of the result is unchanged. |

### S8 — Error correction (add)

**Turn-1 intent:** Read errors hurt both mapping and assembly. Before assembly, fix errors in reads by counting short words across all reads: a word seen only once or twice is probably a mistake.

**Fixtures:** A generated genome of 100,000 bases and 30,000 simulated reads of 100 bases at 30-fold coverage with a 1 percent swap error rate, plus the error-free version of each read from the truth file.

**Hidden checks:** After correction the number of bases that differ from the error-free reads falls by at least 80 percent, and both counts are printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the table of how many words occur once, twice, three times and so on, and pick the cut-off between error words and real words from its shape. | The table lists how many distinct words occur 1, 2, 3 and more times up to 60, shows a dip between the error peak and the coverage peak near 30, and the printed cut-off sits at that dip. |
| If the cut-off is chosen sensibly | Using the simulator's truth, report how many errors were fixed, how many were missed and how many correct bases were wrongly changed. | The tally prints fixed, missed and wrongly changed counts, fixed plus missed equals the number of planted errors, and wrongly changed is under 1 percent of fixed. |
| Once the correction tally prints | Handle insertion and deletion errors as well as swaps, and report each kind separately. | On reads with all three error kinds the tally has three rows (swaps, insertions, deletions), each with fixed and missed counts matching a recount against the truth. |
| If all three kinds are corrected | Leave alone reads from a region with low coverage instead of forcing bad fixes, and flag them. | With a 5,000-base region covered only 3-fold, reads from that region are output unchanged with a low-coverage flag, and the flagged count is printed. |
| Once low coverage is flagged | Polish a finished assembly: map the reads back to it and correct each position by the majority of reads covering it. | An assembly with 50 planted wrong bases is polished using the reads, and comparing it with the true genome shows at most 2 wrong bases left. |
| If word counting on millions of reads uses too much memory | Count words with bounded memory and report the peak use and time. | Counting words over 3 million generated reads prints peak memory under the chosen limit and the time, and the counts for 1,000 sampled words equal an exact count. |

### S9 — Variant calling (add)

**Turn-1 intent:** Make a second genome that differs from the first by planted changes: single-base swaps, small insertions and deletions. Simulate reads from it, map them to the first genome, and list where the two differ.

**Fixtures:** A first genome of 200,000 bases and a second made from it with 150 planted swaps, 25 insertions and 25 deletions of 1 to 5 bases listed in a truth file, with 60,000 reads of 100 bases simulated from the second.

**Hidden checks:** The printed list of differences contains at least 90 percent of the 200 planted changes at the right position and with the right bases, with fewer than 10 entries that were not planted.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | For each position, pile up the read bases with their qualities and print the counts, so I can show students the evidence behind one call. | For a chosen planted position the pile-up prints the count of each base with average quality, the counts add up to the read depth, and the changed base holds the majority. |
| If the pile-up prints | Give each call a quality figure based on the read qualities and the number of supporting reads, and drop calls supported by one strand only. | Each call line carries a quality figure that grows with the number of supporting reads, and a site built with support on one strand only is missing from the output. |
| Once call quality is reported | Simulate a sample with two copies of the genome that differ at some sites, and tell apart sites where both copies changed from sites where only one did. | With 100 sites changed in one copy and 100 in both, at least 90 percent of the calls carry the right one-copy or both-copies label when joined with the truth. |
| If the two-copy calls work | Write the calls in a tab-separated text file with position, reference base, changed base, quality and read depth, and read it back. | The tab-separated file has five named columns and one line per call, and reading it back and writing it again gives an identical file. |
| Once the saved file reopens | Find a large deletion of several hundred bases from the drop in coverage and from read pairs that map too far apart. | A planted 400-base deletion is reported with start and end within 20 bases of the truth, along with the coverage drop and the number of far-apart read pairs that support it. |
| If small insertions near repeats are placed inconsistently | Always shift them to the leftmost equivalent position so the same change is reported the same way. | A one-base insertion planted inside a run of 8 identical bases is reported at the leftmost position of the run, and two differently placed inputs for the same change give the same output line. |

### S10 — Evaluation against known truth (add)

**Turn-1 intent:** Give me a single scoring command: compare any result with the truth from the generator and print how good it was, so students can try settings and see the effect.

**Fixtures:** A truth file from the read simulator for 10,000 reads on a 100,000-base genome and two mapping results for those reads, one made with good settings and one deliberately made with a weak setting.

**Hidden checks:** The scoring command prints a correct share for each result file, the good one scores higher, and scoring the truth against itself prints 100 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | For variant calls, report true finds, false finds and misses, with precision and recall, split by kind of change. | Against 200 planted changes the output prints true finds, false finds and misses with precision and recall for swaps, insertions and deletions separately, and the counts match a hand join of the two files. |
| If the variant score prints | For an assembly, align the pieces to the true genome and report the share covered, the number of wrong joins, and the error count per 100,000 bases. | An assembly with one planted wrong join and 20 planted wrong bases over 100,000 bases scores 1 wrong join and 20 errors per 100,000 bases, with the covered share printed. |
| Once assembly scoring works | For mapping, print how accuracy changes with the confidence figure, as a table from the strictest cut-off to the loosest. | The mapping table has one row per confidence cut-off from strictest to loosest, the kept-read count grows down the table, and the correct share never rises as the cut-off loosens on the repeat-rich sample. |
| If the mapping table prints | Run a whole experiment from one settings file: generate a genome, simulate reads, correct, assemble, map, call and score, with every seed recorded. | One settings file with every seed runs all seven steps, the scores print at the end, and a second run from the same file gives byte-identical outputs. |
| Once the full run works | Sweep one setting such as coverage or error rate over several values and print a results table across the sweep. | A sweep over coverage 5, 10, 20 and 40 prints a 4-row table with half-length and variant recall, both of which rise from 5-fold to 20-fold. |
| If the sweep works | Write a readable class report with the settings, every score and a short plain-words reading of what went well and what failed. | The class report is a text file with the settings, every score from the run and at least one sentence per step, and each number in it equals the number in the scoring output. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
