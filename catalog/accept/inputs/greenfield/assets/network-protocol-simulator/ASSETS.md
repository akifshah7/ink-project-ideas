# network-protocol-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated stream of 10,000 numbered messages of 100 bytes each, sent over a pretend link set to 50 ms delay, 5 percent loss and 1 megabit per second. |
| 2 | A generated set of 5,000 packets with payloads of 0 to 1,400 random bytes and all valid flag combinations, sent over a link that flips one to three bits in 2 percent of packets. |
| 3 | A generated 1 MB file of seeded random bytes and a link set to 10 percent loss, 20 ms delay and 1,000-byte packets. |
| 4 | The same generated 1 MB file sent over a link with 5 percent loss and 30 ms delay, with a window of 16 packets, once for each of the two resend variants. |
| 5 | A generated 2 MB transfer over a link whose delay varies at random between 40 and 60 ms with 2 percent loss, with every round-trip measurement logged. |
| 6 | A generated 5 MB transfer over a link of 2 megabits per second with 25 ms delay and a queue of 30 packets, with no random loss. |
| 7 | A generated exchange of 200 kB in each direction between two endpoints over a clean 20 ms link, each side picking its starting sequence number from a seed. |
| 8 | A generated fault script of six lines (drop the next 5 packets at 2.0 s, link down from 3 s to 4 s, corrupt packet 120, and three more) run against a 1 MB transfer. |
| 9 | Four generated flows of 2 MB each started together through one shared 2 megabit link with a 40-packet queue, each with its own pair of endpoints. |
| 10 | A generated run of five flows for 60 s of virtual time producing about 200,000 packet events, recorded to one trace file. |
