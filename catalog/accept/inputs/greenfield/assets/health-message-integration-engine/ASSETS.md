# health-message-integration-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded generator that writes 20,000 messages of six kinds (admission, transfer, discharge, order, result, appointment) into files under 6 MB in total, with 5 percent using unusual delimiter sets, 10 percent containing escaped delimiters inside text, and a side file giving, for 2,000 of them, the expected value at five stated paths. |
| 2 | Definition files for six message kinds covering 25 segment types and 12 code tables; the 20,000 generated messages, and a second seeded set of 5,000 messages in which the generator plants one to three faults each from 15 fault kinds and writes the expected fault list per message. |
| 3 | A generated configuration with 5 sources, 8 destinations and 30 routing rules; 40,000 messages spread over the 5 inbound folders in files of 1 to 200 messages (about 12 MB, removed as they are consumed so scratch/ stays under 30 MB); and the generator's answer file listing, for every control id, the destinations it must reach. |
| 4 | A seeded mangler that takes 3,000 valid messages and produces 30,000 damaged variants in memory (cut short, bytes flipped, delimiters swapped, segments duplicated, fields 200,000 characters long, empty files, files with no header); a stop-point harness covering every journal step; and a slow reference router of about 100 lines written separately that works out expected destinations from first principles. |
| 5 | Twelve generated mapping files of 20 to 150 lines each, six translation tables of up to 5,000 rows, and 10,000 input messages with the expected output of every mapping worked out by the generator's own independent builder. |
| 6 | 6,000 generated messages in the older dialect with the generator's own equivalent in the current dialect; 40 batch files holding 15,000 messages with correct trailer counts and 10 more with wrong counts, a missing trailer or a batch cut short; and the saved outputs of every earlier sample run. |
| 7 | Scripted stand-in receivers that read a destination folder and reply according to a generated script (accept, error, reject, delay by N ticks, stay silent, reply twice, reply for an unknown id); 20,000 messages across 8 destinations; and the expected final state per message computed by the script generator. |
| 8 | Forty saved sample runs from earlier sessions (inputs, configuration, every output folder, acknowledgements and journal summaries), covering both dialects, batches, splits, retries and stops, with checksums of every output file taken before the tidy-up. |
| 9 | A seeded stream of 200,000 messages produced in chunks of 5,000 (each chunk under 2 MB and removed after use), with a running checksum over everything delivered per destination; the 40 saved sample runs for the unchanged-results proof. |
| 10 | The trail of a generated three-day run of 60,000 messages kept in rotated files of under 4 MB each (about 20 MB in all), with the generator's own record of every message's life; and a changed mapping for one destination with expected replay output for 2,000 messages. |
