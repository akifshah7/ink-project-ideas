# network-protocol-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated stream of 10,000 numbered messages of 100 bytes each, sent over a pretend link set to 50 ms delay, 5 percent loss and 1 megabit per second. |
| 2 | A generated 1 MB file of seeded random bytes and a link set to 10 percent loss, 20 ms delay and 1,000-byte packets. |
| 3 | Logs of 24 seeded runs saved before the tidy-up: stop-and-wait and both window variants, each at four loss rates and two seeds, with a checksum of every log. |
| 4 | A generated 2 MB transfer over a link whose delay varies at random between 40 and 60 ms with 2 percent loss, with every round-trip measurement logged. |
| 5 | A generated 5 MB transfer over a link of 2 megabits per second with 25 ms delay and a queue of 30 packets, with no random loss. |
| 6 | A generated exchange of 200 kB in each direction between two endpoints over a clean 20 ms link, each side picking its starting sequence number from a seed. |
| 7 | A generated fault script of six lines (drop the next 5 packets at 2.0 s, link down from 3 s to 4 s, corrupt packet 120, and three more) run against a 1 MB transfer. |
| 8 | 5,000 generated seeded scenarios mixing all fault kinds over transfers of 10 kB to 2 MB, plus the hand-written scenario scripts from the fault-script work. |
| 9 | Four generated flows of 2 MB each started together through one shared 2 megabit link with a 40-packet queue, each with its own pair of endpoints. |
| 10 | A generated 200-flow scenario of 120 s of virtual time, a generated single-flow transfer of 1,000,000 packets, and trace checksums for both saved before the speed work. |
