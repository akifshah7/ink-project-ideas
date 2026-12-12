# sequence-alignment-and-assembly-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | samples/genomes/: three real genomes in the plain format, one file each: phiX174 (NC_001422, about 5,400 bases), lambda phage (NC_001416, about 48,500 bases) and E. coli K-12 MG1655 (U00096, about 4.6 million bases). Plus a generated random genome of 50,000 bases in 3 named sequences written in the plain format with 60-base lines, and a read file of 200 four-line records of 100 bases with random quality letters, both from seed 1. |
| 2 | Two generated sequences of 300 bases where the second is a copy of the first with 10 swaps, 3 inserted bases and 3 deleted bases at known places from a seed. |
| 3 | scratch/before/: 40 saved alignment outputs (10 generated pairs times the end-to-end, local, mixed and low-memory runs) and the statistics output for each file in samples/genomes/ (the three real genomes: phiX174, lambda phage, E. coli K-12), all captured before the tidy-up starts. |
| 4 | samples/genomes/: the real lambda phage genome (about 48,500 bases) with 1,000 query words of 12 bases drawn from it, and the real E. coli K-12 genome (about 4.6 million bases) for the later size runs. Plus a generated genome of 200,000 bases with one 500-base stretch copied to three places, and a list of 1,000 query words of 12 bases, 900 drawn from the genome and 100 random. |
| 5 | samples/genomes/: the real E. coli K-12 genome (about 4.6 million bases), with 50,000 reads of 100 bases simulated from it at a 1 percent error rate and a truth file of origins. Plus a generated genome of 500,000 bases and 20,000 simulated reads of 100 bases with a 1 percent error rate and a truth file of origins, all from a seed. |
| 6 | samples/genomes/: the real E. coli K-12 genome (about 4.6 million bases), with 500,000 reads of 100 bases simulated from it at a 1 percent error rate from a fixed seed, and the mapping output saved in scratch/speed/ before the pass. |
| 7 | samples/genomes/: the real lambda phage genome (about 48,500 bases), with 200-base reads simulated from it at 20-fold coverage and a 0.5 percent error rate for the assembly follow-ups. Plus a generated genome of 20,000 bases without repeats and 2,000 simulated reads of 200 bases with a 0.5 percent error rate and recorded origins. |
| 8 | A generated folder scratch/broken/ of at least 50 malformed or odd inputs spread over the five file kinds, each with a one-line note of the expected outcome (a correct result, or a message naming the fault and its line). |
| 9 | A generated genome of 100,000 bases and 30,000 simulated reads of 100 bases at 30-fold coverage with a 1 percent swap error rate, plus the error-free version of each read from the truth file. |
| 10 | A first genome of 200,000 bases and a second made from it with 150 planted swaps, 25 insertions and 25 deletions of 1 to 5 bases listed in a truth file, with 60,000 reads of 100 bases simulated from the second. |
