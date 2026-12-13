# binary-delta-and-patch-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generator that writes a seeded old file and derives a new one by a recorded list of edits (inserts, deletions, overwrites and moved blocks): 30 pairs from 64 kilobytes to 50 megabytes with 5 to 500 edits each, the generator knowing how many new bytes it introduced; and a hand-worked 40-byte pair with its expected steps written in a test. |
| 2 | Twenty generated pairs that imitate rebuilt programs: tables of 4-byte addresses that all shift by a constant after an insertion, scattered one-byte changes every 50 to 500 bytes, and reordered sections, from 1 to 20 megabytes; and a hand-checked index of a 12-byte text in a test. |
| 3 | Ten generated pairs with patches; for each, three wrong bases (one byte changed, truncated by a kilobyte, a different version); and published-style test vectors for the hash worked out by hand for the empty input and two short inputs. |
| 4 | A mutation tool producing 50,000 damaged variants of 20 valid patches from seeds (flipped bits, cut tails, swapped steps, lengths set to enormous values, repeated sections); a harness that kills the apply at 200 seeded points; pairs at the extremes (one-byte files, a 3-gigabyte sparse pair, a patch of a million tiny steps); and a second applier of under 200 lines written without sharing code. |
| 5 | The 50 patches from the first two sessions; ten pairs with highly compressible new data (text, zero-filled tables) and five with already random new data; and hand-worked small examples for the coder with their expected bit patterns. |
| 6 | Seeded generated pairs of 2 gigabytes and 200 megabytes with about 2 percent changed content in 5,000 edits, and a rebuilt-program style pair of 500 megabytes; the patch sizes and new-file check values recorded before any change; timings from an optimised build with the disk cache state noted. |
| 7 | A generated history of 12 versions of a 30-megabyte file with 1 to 3 percent change between neighbours, the 11 neighbour patches, 6 direct skip patches between chosen versions, and a hand-worked three-version example of 60 bytes with its expected combined steps. |
| 8 | A generated tree of 8,000 files in 600 folders totalling 1.5 gigabytes and a new version with 400 files changed, 150 added, 120 removed, 200 renamed or moved (60 of them also edited), 10 folders removed and 15 permission changes, all recorded by the generator. |
| 9 | A stored set of 150 patches and bundles covering every format feature and every earlier format version, with their check values, list outputs and rebuilt-file check values; the 80 lying and damaged patches kept from the hardening session with their expected messages; and the timing table from the speed session. |
| 10 | Twenty generated pairs of 10 to 200 megabytes including ones with blocks moved forwards and backwards and swapped; a harness that kills the in-place apply at 300 seeded points per pair on five of them; and a hand-worked case of two swapped 4-byte blocks with its expected step order. |
