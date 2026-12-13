# population-genetics-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Scenario files written by a generate command for populations of 50, 500 and 5,000 diploid individuals with starting frequencies 0.1, 0.5 and 0.9, each with 10,000 seeded replicates. |
| 2 | Scenario files for a new favoured variant starting as a single copy with selection strengths 0.01, 0.02 and 0.05 in a population of 5,000, at 100,000 replicates each; for a harmful variant held in by mutation, both partly dominant and fully recessive; and for two-way mutation with no selection. |
| 3 | A scenario with 1,000 individuals and a genome of 100,000 sites run for 10,000 generations with no selection, at mutation and crossover rates giving an expected diversity of 0.004 per site; and a two-site scenario started with a known association between the sites at crossover rates 0.001, 0.01 and 0.1. |
| 4 | Sample files from 500 replicates of the neutral 1,000-individual scenario with 50 individuals sampled each, a hand-written sample of 6 genome copies over 10 sites with every statistic worked out on paper, and samples from the sweep scenario. |
| 5 | Exact transition probabilities for populations of 2 to 10 individuals worked out by a separate matrix calculation in the tests, covering drift, mutation, selection and two-site recombination; a set of 60 awkward scenario files (zero rates, rates of one, a population of one, a genome of one site, a sample larger than the population) with the expected outcome of each; and seeded long runs for cross-checks. |
| 6 | Scenarios with 10 populations of 200 individuals exchanging migrants equally at rates giving 0.25, 1 and 4 migrants per generation; a line of 20 populations where only neighbours exchange migrants; and two populations with one-way migration. |
| 7 | A scenario of 100,000 individuals with a 10,000,000-site genome, mixed neutral and harmful mutations and five populations, measured over 200 generations after a short warm-up; and stored sample files and statistics from a 5,000-individual version run for 2,000 generations before any change. Timings come from an optimised build. |
| 8 | Scenario timelines for a crash from 10,000 to 100 individuals for 50 generations and back, tenfold growth over 500 generations, a split 2,000 generations ago with no later contact, and a pulse in which one population receives 20 per cent of its genomes from another 100 generations ago. |
| 9 | The neutral 1,000-individual scenario with 20 sampled genome copies, 500 replicates; a two-copy sample for exact comparison; and the split and crash timelines. |
| 10 | Eighty saved seeded runs covering every feature and template scenario at reduced size, with stored sample files, statistics tables, tree files and state files taken before the reshaping. |
