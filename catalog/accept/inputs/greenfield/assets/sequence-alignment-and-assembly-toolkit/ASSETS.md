# sequence-alignment-and-assembly-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated random genome of 50,000 bases in 3 named sequences written in the plain format with 60-base lines, and a read file of 200 four-line records of 100 bases with random quality letters, both from seed 1. |
| 2 | Two generated sequences of 300 bases where the second is a copy of the first with 10 swaps, 3 inserted bases and 3 deleted bases at known places from a seed. |
| 3 | Twenty generated pairs of 200-base sequences, including one pair where the second lacks a single block of 12 bases and one where it lacks 12 scattered single bases. |
| 4 | A generated genome of 200,000 bases with one 500-base stretch copied to three places, and a list of 1,000 query words of 12 bases, 900 drawn from the genome and 100 random. |
| 5 | A generated genome of 500,000 bases and 20,000 simulated reads of 100 bases with a 1 percent error rate and a truth file of origins, all from a seed. |
| 6 | A generated genome of 20,000 bases without repeats and 2,000 simulated reads of 200 bases with a 0.5 percent error rate and recorded origins. |
| 7 | The overlap graph from a generated repeat-free genome of 20,000 bases covered 20-fold by 200-base reads with a 0.5 percent error rate, with the true genome kept for comparison. |
| 8 | A generated genome of 100,000 bases and 30,000 simulated reads of 100 bases at 30-fold coverage with a 1 percent swap error rate, plus the error-free version of each read from the truth file. |
| 9 | A first genome of 200,000 bases and a second made from it with 150 planted swaps, 25 insertions and 25 deletions of 1 to 5 bases listed in a truth file, with 60,000 reads of 100 bases simulated from the second. |
| 10 | A truth file from the read simulator for 10,000 reads on a 100,000-base genome and two mapping results for those reads, one made with good settings and one deliberately made with a weak setting. |
