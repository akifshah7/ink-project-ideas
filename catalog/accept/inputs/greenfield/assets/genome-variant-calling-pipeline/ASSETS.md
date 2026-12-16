# genome-variant-calling-pipeline fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A read simulator, seeded, written as part of the project: a random reference of 3 sequences totalling 50,000 bases and 15,000 reads of 100 bases at about 30-fold depth with base errors drawn from the stated qualities, about 4 MB; the simulator also writes the true per-position letter counts it produced. |
| 2 | The simulator extended to plant 200 single-letter changes into a diploid sample, 120 on one copy and 80 on both, at a ratio of 2 transitions to 1 transversion, in the 50,000-base reference at 30-fold depth; it writes the truth table of what was planted. |
| 3 | A generator of 5,000 awkward reads: edit strings that start or end with an insertion, deletions next to clipped ends, reads touching the first and last base of a sequence, zero-length operations, skipped-region operations and reads of 1 base; plus 30 read files truncated at different byte offsets. |
| 4 | A simulated diploid sample with 400 planted single-letter changes in a 50,000-base reference at 30-fold depth, plus a second file at 8-fold depth; and three hand-worked sites (letter counts and qualities small enough to compute the likelihoods on paper) with their expected normalised likelihoods and qualities. |
| 5 | A simulated sample with 150 planted insertions and deletions of 1 to 30 bases in a 50,000-base reference that contains planted runs of one letter up to 15 long and two- to four-letter repeats; the simulated aligner places each gap at a random equivalent position and sometimes replaces a gap near a read end by mismatches. |
| 6 | The saved call tables, comparison reports and depth-thinning tables from the sessions so far, made with the likelihood caller, plus a list of every command line used in earlier tests. |
| 7 | A 2,000,000-base reference and 600,000 reads at 30-fold depth with 4,000 planted variants, produced by the seeded simulator straight into the pipeline's input interface in memory; and the 12 saved call tables from the smaller files for the unchanged-results check. |
| 8 | A simulated group of 12 individuals sharing a 20,000-base reference: 300 variant sites with population frequencies from 4 to 90 percent, genotypes drawn accordingly, depths of 6- to 30-fold; one family of mother, father and child inside the group; each read file about 0.3 to 1.5 MB and each intermediate file under 2 MB. |
| 9 | The 30 saved outputs so far: single-sample tables, intermediate files, joint tables, comparison reports and depth reports, recorded before the reorganisation, plus the large in-memory benchmark. |
| 10 | A run description for the 12-sample group split into 40 regions; a truth table for a 50,000-base two-copy sample with 400 single-letter changes and 150 insertions and deletions; and a call table in which 60 true variants are written differently from the truth (shifted in repeats, joined or split). |
