# exchange-order-matching-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A hand-written flow of 30 commands with the expected trades worked out by hand in the tests, and a generated flow of 200,000 commands (about 6 MB: 70 percent new limit orders around a wandering mid price, 30 percent cancels of live orders) from a seed, together with a summary the generator prints of orders sent and cancelled. |
| 2 | A generated flow of 200,000 commands mixing all order types and amendments in stated proportions, and 40 small hand-worked scenarios in the tests, several per order type, each with expected events. |
| 3 | The 200,000-command mixed flow fed in halves and in 20 random pieces with a stop between pieces, snapshots taken every 50,000 commands (each under 3 MB), and journals of about 7 MB that are removed after each test. |
| 4 | 60 hand-worked auction books in the tests with their expected uncrossing price and volume, including ties; a generated full-day flow of 200,000 commands with a schedule file (pre-open, open, continuous, two halts, close) and bands of 5 percent static and 2 percent dynamic. |
| 5 | 120 saved flows, the 100 hand-worked scenarios so far plus 20 generated flows of 50,000 commands covering every order type and phase, with their event files and final digests saved before the work begins, each under 2 MB. |
| 6 | A generated participants file of 200 firms with 1,500 trader ids, rights, limits and self-trade settings; a generated flow of 200,000 commands in which 3 percent of orders would self-trade and 2 percent break some limit; 30 hand-worked scenarios. |
| 7 | 20 saved text journals from earlier flows (each under 7 MB) with their final digests; the 120 saved flows; a generated flow of 200,000 commands for size and timing comparison. |
| 8 | 2,000 generated random flows of 5,000 commands each with all order types, phases, limits and self-trade settings, biased toward crowded price levels and rapid amendments, run in memory; 20 flows of 200,000 commands; 300 malformed command, participant and schedule files. |
| 9 | The full-day 200,000-command flow over 50 instruments; the binary feed files it produces (each under 8 MB, split by channel); a version of the feed with 1 percent of messages dropped and 0.5 percent duplicated or reordered at generated positions. |
| 10 | A generated flow of 2,000,000 commands over 50 instruments held in memory, with journal and feed written to in-memory sinks or to files deleted straight after each run; a burst profile with 50,000 commands arriving at once; the 120 saved flows as the reference. |
