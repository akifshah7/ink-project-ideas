# big-number-arithmetic-library fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated file of 5,000 expressions from seed 1 over operands of 1 to 2,000 digits, with expected answers worked out by a separate digit-by-digit decimal routine kept only in the tests, plus the factorials of 100 and 1,000 with their known digit counts and digit sums. |
| 2 | A generated set of 20,000 dividend and divisor pairs with lengths from 1 to 4,000 digits including the awkward cases where the first quotient guess is too large, 5,000 pairs for common divisors with a known planted common factor, and 2,000 fraction expressions with answers from the test-only reference. |
| 3 | Seeded random operand pairs at fifteen sizes from 100 to 5,000,000 decimal digits, with stored check values of the products up to 200,000 digits computed by long multiplication before any change; timings come from an optimised build. |
| 4 | A generated set of 5,000 base, exponent and modulus triples of 256 to 4,096 bits with answers from a slow square-and-reduce routine in the tests, 2,000 inverse cases of which a quarter have none, and 500 systems of 2 to 20 remainder conditions built from a known hidden number. |
| 5 | The primes below 1,000,000 from the program's own sieve, of which there are 78,498; a list of 200 known composites that fool weak tests, built by multiplying primes of the shapes that produce them; the exponents 521, 607, 1279, 2203 and 4253 for which 2 to that power minus 1 is prime; and 5,000 perfect squares and cubes with neighbours either side. |
| 6 | A seeded stress generator producing operands of special shapes (all-ones words, a lone top bit, long zero runs, values one either side of every method crossover, equal operands, zero, one and minus one) for every operation, at 200,000 cases per operation; and a file of 300 awkward calculator inputs with the expected result or message for each. |
| 7 | Random numbers of 10,000 to 10,000,000 decimal digits with stored check values of their decimal text from the slow converter up to 200,000 digits; and for each constant, two different series whose results must agree with each other. |
| 8 | The saved expression files, stress seeds and constant computations from earlier sessions, with stored outputs for 20,000 expressions, the check values of the products and conversions, and the million digits of pi, all taken before the reshaping. |
| 9 | A generated set of 2,000 composites built from known primes: 1,000 random numbers up to 40 digits, 500 products of two primes of 10 to 20 digits each, 300 with a planted factor of the smooth kind, and 200 of 50 to 60 digits that are products of two similar primes. |
| 10 | Eight exercise scripts shipped with the program, seeded so their keys are reproducible, and a generated set of 500 messages as numbers; plus three deliberately weak key sets for the attack exercises: a tiny private exponent, two public keys sharing a prime, and one message sent under three keys with exponent 3. |
