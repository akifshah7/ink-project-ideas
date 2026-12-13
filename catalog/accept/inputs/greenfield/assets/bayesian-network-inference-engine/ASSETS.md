# bayesian-network-inference-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Six hand-written networks of 3 to 8 variables with answers worked out on paper, including a classic two-cause alarm network and a small pump-and-valve system, and a generator that writes random networks of up to 18 variables from a seed. |
| 2 | The six paper networks, 500 generated networks of 10 to 18 variables for comparison against brute force with random evidence, and generated chains, trees and grids of 60 to 200 variables that brute force cannot touch. |
| 3 | The 500 comparison networks, a generated plant-monitoring network of 120 variables with 30 fault causes, 50 intermediate conditions and 40 sensors, and a sequence of 25 findings entered one at a time. |
| 4 | Generated layered networks of 500, 1,000 and 2,000 variables with 2 to 12 states each and largest clusters of about 15 variables, and stored marginals under 20 evidence sets for the 500-variable case taken before any change; timings come from an optimised build. |
| 5 | The 500 comparison networks with exact answers, the plant network with evidence sets whose probability ranges from 0.3 down to 1e-9, and a generated 25 by 25 grid network beyond the reach of the exact methods. |
| 6 | Saved outputs of 3,000 queries across all methods on the paper networks, the 500 comparison networks, the plant network and the 500-variable network, including seeded sampling runs, with the stored trees and cost predictions, all taken before the reshaping. |
| 7 | Record sets drawn by the sampler from known networks: 100,000 complete cases from the plant network, the same with 30 per cent of values removed at random, and a set where three intermediate variables are never observed at all; with the true tables kept for scoring. |
| 8 | Five fault trees with top-event probabilities worked out by hand, including a two-out-of-three voting system and a bridge layout with a shared component, a generated tree of 300 basic failures, and a diagnosis network where an effect has 25 possible causes. |
| 9 | A seeded generator of 5,000 small networks of every shape with up to 16 variables, a third of them with deterministic tables, each with brute-force answers for ten random queries; 80 hand-written awkward networks and evidence sets with the expected outcome of each; and 60 damaged network, record and saved-tree files. |
| 10 | Record sets of 2,000, 20,000 and 200,000 cases drawn from 20 known generated networks of 10 to 30 variables, with the true graphs kept; and the plant network with five queries of interest for the sensitivity work. |
