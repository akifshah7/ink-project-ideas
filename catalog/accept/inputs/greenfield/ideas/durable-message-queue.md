# durable-message-queue — Durable message queue

## Persona

Backend developer who tries each change on realistic batches of thousands of messages and reports exactly what the commands printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check. Use only the Go standard library.

## Product thinking

I am a backend developer and I need a dependable way to hand work from one local program to another without losing or repeating messages. The hard parts are keeping messages safe when a program dies halfway through a write, remembering exactly where each reader left off, and redelivering work that was taken but never finished without breaking the order people rely on. The product needs topics kept in append-only files, producers and consumers on the command line, consumer groups with saved positions, acknowledgements with redelivery and a dead-letter area, clean-up of old data, recovery after a crash, and reports that tell me how fast and how healthy the queue is.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Append-only topic log** (add) | I want a topic that is just a file on disk I can keep adding messages to, where every message gets a number and I can read any of them back by that number. Make a sample topic with a few thousand messages so we can see it work. | Reading messages 0, 2,499 and 4,999 by number prints bodies equal to the recomputed ones, and the topic's message count prints as 5,000. | A generated topic of 5,000 text messages of 20 to 400 bytes each, built from a fixed seed so every body can be recomputed from its number. | See S1 | None new |
| 2 | **Producers and consumers** (add) | Give me a produce command that sends messages from a file or from typed lines into a topic, and a consume command that reads them out in order from wherever I say. | After producing the file, consuming from number 0 prints all 3,000 lines in file order and consuming from 2,900 prints exactly the last 100. | A generated text file of 3,000 numbered lines to produce from, plus a second file of 50 lines to pipe in as typed input. | See S2 | None new |
| 3 | **Consumer groups and offsets** (add) | I want named consumer groups: each group remembers how far it has read in each topic, so I can stop a consumer and start it again later and it carries on from the right place. | Group "billing" reads 700 messages, stops, and on restart its first message is number 700, while group "audit" still starts at 0. | A generated topic of 2,000 numbered messages and two group names, "billing" and "audit", with nothing read yet. | See S3 | None new |
| 4 | **Acknowledgements and redelivery** (add) | A consumer should have to confirm each message when the work is done. Anything taken but not confirmed within a time limit should be given out again. | After the limit passes, a second read hands out exactly the 500 odd-numbered messages again and none of the confirmed even ones. | A generated topic of 1,000 job messages and a consumer script that confirms only the even-numbered ones, with a 2-second confirm limit. | See S4 | None new |
| 5 | **Retention and compaction** (add) | Topics will grow for ever unless something clears them out. Let me set a keep-for time and a size limit on a topic and have old files removed safely. | With keep-for set to three days and a 10 MB size limit, the clean-up deletes whole old files, the first number left is printed, and no remaining message is older than three days or beyond the size limit by more than one file. | A generated topic of 50,000 messages spread over 20 files, with stored times covering ten days and a total size of about 40 MB. | See S5 | None new |
| 6 | **Dead-letter handling** (add) | When a message has failed too many times I want it moved aside to a dead-letter topic rather than retried for ever, with the reason kept beside it. | After the run the dead-letter topic holds exactly those 12 messages, each with a stored reason, and the other 488 are confirmed. | A generated topic of 500 messages in which 12 marked ones always fail in the test consumer, with the retry limit set to 3. | See S6 | None new |
| 7 | **Crash recovery** (add) | I need to trust this after a power cut. Make a test that kills the queue at awkward moments and a start-up check that brings every topic back to a clean state. | After each kill the start-up check prints a clean state for every topic and every message that was answered as stored before the kill reads back correctly. | A generated data folder of 3 topics with 4,000 messages each and two groups, plus a script that kills the queue at 20 fixed points during writes. | See S7 | None new |
| 8 | **Ordering and partitioning** (add) | One file per topic limits speed. Let a topic be split into several partitions, with messages that share a key always landing in the same one so their order is kept. | Every key appears in exactly one partition, and within each partition every key's counters come out in rising order. | A generated set of 20,000 messages over 300 keys, each body holding its key and a per-key counter, sent to a topic with 4 partitions. | See S8 | None new |
| 9 | **Replay from a point in time** (add) | After a bad release I need to run a consumer again over everything that arrived since, say, 3 o'clock yesterday. Let me find and replay messages by time. | Replaying from 15:00 on the first day prints a first message whose time is the earliest one at or after that moment, and the count equals the number computed from the spacing. | A generated topic of 100,000 messages with stored times spread evenly over 48 hours, one every 1.728 seconds. | See S9 | None new |
| 10 | **Throughput tests and admin reports** (add) | I want hard numbers. Build a load test that runs producers and consumers together and reports messages per second, delays, and anything lost or repeated. | The report prints messages per second, send-to-delivery delays, and lost and repeated counts that are both zero when every counter is checked. | A generated load of 200,000 messages of 100 to 1,000 bytes, each carrying a producer id and counter, sent by 4 producers to 4 consumers. | See S10 | None new |

## Session plans

### S1 — Append-only topic log (add)

**Turn-1 intent:** I want a topic that is just a file on disk I can keep adding messages to, where every message gets a number and I can read any of them back by that number. Make a sample topic with a few thousand messages so we can see it work.

**Fixtures:** A generated topic of 5,000 text messages of 20 to 400 bytes each, built from a fixed seed so every body can be recomputed from its number.

**Hidden checks:** Reading messages 0, 2,499 and 4,999 by number prints bodies equal to the recomputed ones, and the topic's message count prints as 5,000.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Split the topic into several files once one grows past a size I set, and keep reads by number working across the split. | With the size limit set to 64 KB the topic folder holds more than one file, and reading every number from 0 to 4,999 still returns the recomputed bodies. |
| If messages read back correctly across files | Add a check value to every stored message so a damaged one is reported with its number instead of being returned as if it were fine. | After flipping one byte inside message 1,234 on disk, reading it prints a damage error naming number 1,234 while messages 1,233 and 1,235 read back fine. |
| Once damaged messages are reported | Let a message carry a key and a few named headers as well as its body, including bodies with line breaks and non-text bytes. | A test stores 200 messages with a key, three headers and bodies holding line breaks and all 256 byte values, and reads each back byte-for-byte equal. |
| If keys and headers survive a round trip | Add a small lookup file per topic file so reading message 90,000 out of 100,000 does not scan from the start, and tell me the time before and after. | On a generated 100,000-message topic the printed time to read message 90,000 with the lookup file is at least ten times lower than the printed time without it. |
| If the lookup makes far reads fast | Rebuild the lookup file from the topic file when it is missing or does not match, and say that this happened. | After deleting one lookup file and cutting another short, the next read prints a "lookup rebuilt" line for each and returns the correct message. |
| Once the lookup rebuilds itself | Add a command that lists every topic with its message count, first and last number, file count and size on disk. | The list command prints one row per topic whose message count, first and last number, file count and bytes match values counted directly from the folder. |

### S2 — Producers and consumers (add)

**Turn-1 intent:** Give me a produce command that sends messages from a file or from typed lines into a topic, and a consume command that reads them out in order from wherever I say.

**Fixtures:** A generated text file of 3,000 numbered lines to produce from, plus a second file of 50 lines to pipe in as typed input.

**Hidden checks:** After producing the file, consuming from number 0 prints all 3,000 lines in file order and consuming from 2,900 prints exactly the last 100.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let the producer send in batches and choose between writing each batch safely to disk before answering or answering sooner, and report the speed of both on 50,000 messages. | The run prints messages per second for safe and fast modes on 50,000 messages, and the topic holds exactly 50,000 messages after each run. |
| If both speeds are reported | Let a consumer wait at the end of a topic and pick up new messages as another program adds them, with a time limit after which it stops and says how many it got. | A consumer started at the end of the topic with a 3-second limit prints the 25 messages a second process adds and then a line saying it got 25 before stopping. |
| If the waiting consumer picks up new messages | Stop two producers running at the same moment from mixing their bytes; every message must come out whole and numbering must have no gaps. | After two producers each send 20,000 tagged messages at once, the topic holds 40,000 messages numbered 0 to 39,999 with no gaps and every body matches its tag pattern in full. |
| If two producers at once give a clean log | Refuse a message over a size limit set per topic, with a clear reason, without dropping the rest of the batch. | A batch of 10 messages with one over the topic's size limit stores the other 9 and prints a refusal naming the bad message's place in the batch and the limit. |
| Once oversized messages are refused cleanly | Let a producer attach its own id and sequence number so the same batch sent twice after a failure is stored only once. | Sending the same 500-message batch twice with the same producer id and sequence numbers leaves the topic count 500 higher, not 1,000. |
| If repeated batches are stored once | Add output formats for consume: body only, one record per line with number, key and time, and a count-only mode. | The body-only output has one body per message, the record output has number, key and time on every line, and count-only prints a single number equal to the topic's count. |

### S3 — Consumer groups and offsets (add)

**Turn-1 intent:** I want named consumer groups: each group remembers how far it has read in each topic, so I can stop a consumer and start it again later and it carries on from the right place.

**Fixtures:** A generated topic of 2,000 numbered messages and two group names, "billing" and "audit", with nothing read yet.

**Hidden checks:** Group "billing" reads 700 messages, stops, and on restart its first message is number 700, while group "audit" still starts at 0.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Save a group's position only when the consumer says so, and show what happens to the unsaved messages when the consumer is stopped and started again. | A consumer reads 300 messages, saves at 200 and is stopped; on restart the first message printed is number 200 and messages 200 to 299 appear a second time. |
| If unsaved messages come back after a restart | Let two consumers in the same group share one topic so each message goes to only one of them, and show the split on 10,000 messages. | Two consumers in one group drain a 10,000-message topic and the two printed number lists together hold each number 0 to 9,999 exactly once. |
| If the split has no repeats and no gaps | When one of the two consumers stops answering, hand its unfinished share to the other after a time limit. | When one consumer is frozen holding 50 unsaved messages, those 50 numbers appear in the other consumer's output only after the time limit has passed. |
| Once the share is handed over | Add a command that shows, per group and topic, the saved position, the newest message number and how far behind the group is. | The lag command prints, for each group and topic, a saved position, a newest number and a behind count equal to newest minus saved in a hand-set case. |
| If the lag report looks right | Let me move a group's position to the start, the end, or a given number, and refuse a number outside the topic with a clear message. | Moving a group to start, end and number 1,500 makes the next read begin at 0, at nothing and at 1,500, and asking for 9,999,999 prints a refusal naming the valid range. |
| Once positions can be moved | Keep the saved positions safe if the program is killed during a save; the file must hold either the old position or the new one, never a broken one. | A test kills the process at 200 random moments during position saves and every time the position file parses and holds either the old or the new number. |

### S4 — Acknowledgements and redelivery (add)

**Turn-1 intent:** A consumer should have to confirm each message when the work is done. Anything taken but not confirmed within a time limit should be given out again.

**Fixtures:** A generated topic of 1,000 job messages and a consumer script that confirms only the even-numbered ones, with a 2-second confirm limit.

**Hidden checks:** After the limit passes, a second read hands out exactly the 500 odd-numbered messages again and none of the confirmed even ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Count how many times each message has been delivered and show that count to the consumer along with the message. | A message taken three times without confirming is shown to the consumer with delivery counts 1, 2 and 3 in that order. |
| If delivery counts are shown | Let a consumer hand a message back on purpose with a delay, so it is retried later rather than straight away. | A message handed back with a 5-second delay is not returned by reads in the next 4 seconds and is returned by a read after 5 seconds, by the logged times. |
| If delayed retries arrive at the right time | Make each retry wait longer than the last, up to a ceiling I set, and print the planned retry times for one failing message. | For one always-failing message the printed retry times have gaps that grow each step and never exceed the ceiling of 60 seconds. |
| Once waits grow between retries | Let a consumer ask for more time on a slow job so it is not given to someone else while still being worked on. | A job that asks for 10 more seconds is not given to a second consumer after the normal 2-second limit, and is given out once the extended time ends. |
| If slow jobs can be extended | Handle confirmations that arrive out of order: the saved position should only move past a message when everything before it is confirmed too. | After confirming messages 5, 6 and 7 but not 4, the saved position prints 4, and it jumps to 8 once message 4 is confirmed. |
| If out-of-order confirmations are handled | Keep the taken-but-not-confirmed list on disk so a restart of the queue does not lose track of it, and show the list with a command. | After a restart with 37 messages taken and not confirmed, the show command lists those same 37 numbers with their delivery counts. |

### S5 — Retention and compaction (add)

**Turn-1 intent:** Topics will grow for ever unless something clears them out. Let me set a keep-for time and a size limit on a topic and have old files removed safely.

**Fixtures:** A generated topic of 50,000 messages spread over 20 files, with stored times covering ten days and a total size of about 40 MB.

**Hidden checks:** With keep-for set to three days and a 10 MB size limit, the clean-up deletes whole old files, the first number left is printed, and no remaining message is older than three days or beyond the size limit by more than one file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Never remove messages a consumer group has not read yet unless I say that is allowed, and report which group is holding the data back. | With one group still at number 1,000, the clean-up removes nothing past that point and prints the group's name as holding data back, and with the override flag it removes it. |
| If unread data is protected | Add a keep-latest mode for topics with keys: only the newest message per key is kept, with the surviving messages keeping their original numbers. | After keep-latest on 20,000 messages over 500 keys, the topic holds exactly 500 messages, one per key, each with the number it had before. |
| If keep-latest leaves one message per key | Let an empty body with a key mean the key is deleted, and drop it for good after a waiting period. | A key given an empty body no longer appears in reads after the waiting period, while within the waiting period the empty marker is still stored. |
| Once deletions work | Make the clean-up safe to interrupt: kill it halfway on a 200,000-message topic and show the topic still reads correctly afterwards. | A clean-up on a 200,000-message topic is killed halfway and a full read afterwards returns every expected message with correct check values and no repeats. |
| If an interrupted clean-up leaves a good topic | Let reads and writes continue while a clean-up runs, and show that a consumer in the middle of the topic sees no gaps or repeats. | A consumer reading the middle of the topic during a clean-up prints numbers that rise one by one with no gap or repeat, while a producer's 5,000 new messages are all stored. |
| Once clean-up runs alongside traffic | Add a dry-run that says how many messages and bytes each rule would remove without touching anything. | The dry-run prints message and byte counts per rule, the folder's file list and sizes are unchanged afterwards, and a real run removes the same counts. |

### S6 — Dead-letter handling (add)

**Turn-1 intent:** When a message has failed too many times I want it moved aside to a dead-letter topic rather than retried for ever, with the reason kept beside it.

**Fixtures:** A generated topic of 500 messages in which 12 marked ones always fail in the test consumer, with the retry limit set to 3.

**Hidden checks:** After the run the dead-letter topic holds exactly those 12 messages, each with a stored reason, and the other 488 are confirmed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Record with each dead letter the original topic, number, group, delivery count, last error text and the time of each attempt. | Each dead-letter record prints the original topic, number, group, delivery count of 3, last error text and three attempt times in rising order. |
| If the failure history is kept | Add a command to list dead letters filtered by topic, group, error text or time range, with counts per error. | Filtering by error text "timeout" lists only the 5 seeded timeout failures, and the per-error counts add up to 12. |
| If the filters work | Let me send chosen dead letters back to their original topic for another go, without them being counted as already failed. | Sending 4 chosen dead letters back puts 4 new messages on the original topic with delivery count starting again at 1, and the dead-letter list drops to 8. |
| Once dead letters can be sent back | Stop one bad message from holding up everything behind it: keep delivering later messages while it waits for retry, unless the topic is marked as strict order. | With message 100 waiting for retry, the consumer log shows messages 101 to 150 delivered before 100 is retried, and with strict order set none of them are. |
| If later messages keep flowing | For strict-order topics, hold back only messages with the same key as the failing one and let other keys through. | On a strict-order topic where a key "A" message is failing, later key "A" messages are held back while key "B" and "C" messages are delivered, by the consumer log. |
| Once per-key holding works | Give the dead-letter topic its own keep-for time and a way to throw away selected entries, with a record of who threw away what. | Dead letters older than the set keep-for time are gone after clean-up, and throwing away 3 chosen entries adds 3 lines to a record file naming the user and the entries. |

### S7 — Crash recovery (add)

**Turn-1 intent:** I need to trust this after a power cut. Make a test that kills the queue at awkward moments and a start-up check that brings every topic back to a clean state.

**Fixtures:** A generated data folder of 3 topics with 4,000 messages each and two groups, plus a script that kills the queue at 20 fixed points during writes.

**Hidden checks:** After each kill the start-up check prints a clean state for every topic and every message that was answered as stored before the kill reads back correctly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle a half-written last message: cut the file back to the last whole message and report how many bytes were dropped. | After appending 57 bytes of a partial message to the last file, start-up prints that 57 bytes were dropped and the message count is unchanged. |
| If the torn tail is trimmed | Handle damage in the middle of a file: fence off the bad stretch, keep everything readable around it, and list the lost message numbers. | After overwriting 2,000 bytes in the middle of a file, start-up lists the exact lost message numbers and all other numbers read back with good check values. |
| If middle damage is fenced off | Check on start-up that group positions and the unconfirmed list do not point past the end of a trimmed topic, and repair them. | With a group position and three unconfirmed entries set beyond the trimmed end, start-up prints each repair and the stored values afterwards are within the topic's range. |
| Once positions are repaired | Write a test driver that runs produce, consume and confirm for a few thousand messages, kills the process at a hundred random points, and proves no confirmed message is lost and none is skipped. | The driver prints 100 kill points, zero confirmed messages lost and zero skipped, and exits with success. |
| If the kill test finds no loss | Add a lock so two copies of the queue cannot open the same data folder, and clear a stale lock left by a dead process. | A second queue started on the same folder exits with a "folder in use" message, and a lock file naming a dead process id is cleared with a printed note on the next start. |
| Once the lock works | Add a check command that inspects a data folder without changing it and prints a health report per topic with a pass or fail line. | The check command prints one pass or fail line per topic, fails the topic with seeded damage, and leaves every file's size and change time untouched. |

### S8 — Ordering and partitioning (add)

**Turn-1 intent:** One file per topic limits speed. Let a topic be split into several partitions, with messages that share a key always landing in the same one so their order is kept.

**Fixtures:** A generated set of 20,000 messages over 300 keys, each body holding its key and a per-key counter, sent to a topic with 4 partitions.

**Hidden checks:** Every key appears in exactly one partition, and within each partition every key's counters come out in rising order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show on 100,000 keyed messages how evenly the keys spread over 8 partitions and prove every key's messages come out in the order they went in. | For 100,000 keyed messages over 8 partitions the printed share per partition stays within a few percent of one eighth and a per-key order test reports zero breaks. |
| If per-key order holds | Share partitions out among the consumers in a group, and share them out again when a consumer joins or leaves. | With three consumers the 8 partitions are split 3, 3 and 2, and the printed owner table changes to cover all 8 again after one consumer leaves and after one joins. |
| If partitions are re-shared on join and leave | Make sure a message is never handled by two consumers during a re-share; the old owner must stop before the new one starts. | The handling log from a run with five re-shares shows no message number handled by two consumers and each old owner's stop line placed before the new owner's start line. |
| Once hand-over is clean | Let me add partitions to a live topic, and explain plainly what happens to key order for old and new messages. | After growing a live topic from 4 to 6 partitions the old messages are still in their old partitions, and the command prints a plain note that a key's new messages may land in a different partition than its old ones. |
| If adding partitions is explained | Give a consumer a merged read across all partitions ordered by message time, for jobs that want one stream. | The merged read over all partitions prints messages with stored times that never go down, and its count equals the sum of the partition counts. |
| Once the merged read works | Show lag, size and newest message per partition, and flag a partition that takes far more traffic than the rest. | The per-partition report prints lag, bytes and newest number for each, and flags the one partition that the generated data loads with 70% of the traffic. |

### S9 — Replay from a point in time (add)

**Turn-1 intent:** After a bad release I need to run a consumer again over everything that arrived since, say, 3 o'clock yesterday. Let me find and replay messages by time.

**Fixtures:** A generated topic of 100,000 messages with stored times spread evenly over 48 hours, one every 1.728 seconds.

**Hidden checks:** Replaying from 15:00 on the first day prints a first message whose time is the earliest one at or after that moment, and the count equals the number computed from the spacing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a time lookup per file so finding the first message after a given moment in a million-message topic is quick, and report the timing. | On a generated one-million-message topic the printed time to find the first message after a given moment is in the low milliseconds and far below the printed full-scan time, with the same number found. |
| If the time lookup is quick | Cope with clocks that jumped backwards: say which rule is used when stored times are not in order and prove no message in the range is missed. | On a topic with 200 seeded backward time jumps the tool prints the rule it uses, and the replayed set equals the set found by a plain scan of all stored times in the range. |
| If backwards clocks are handled | Let a replay run under a separate temporary group so it does not disturb the real group's position. | After a replay under a temporary group the real group's saved position is unchanged and the temporary group is no longer listed. |
| Once replay is separate from live reading | Add a from-time and to-time range with filters on key and header values, and a count-only preview. | A range with a key filter and a header filter returns the same messages as a plain filter script over a full dump, and the count-only preview prints that same count. |
| If ranges and filters work | Let me copy a time range of one topic into a new topic, keeping keys, headers and original times. | The copied topic holds the same number of messages as the source range, and a field-by-field compare of keys, headers and original times shows no difference. |
| Once a range can be copied | Say clearly when the asked-for time is older than what retention kept, naming the earliest time still available. | Asking for a time before the oldest kept message prints a warning naming the earliest time still held, equal to the first message's stored time. |

### S10 — Throughput tests and admin reports (add)

**Turn-1 intent:** I want hard numbers. Build a load test that runs producers and consumers together and reports messages per second, delays, and anything lost or repeated.

**Fixtures:** A generated load of 200,000 messages of 100 to 1,000 bytes, each carrying a producer id and counter, sent by 4 producers to 4 consumers.

**Hidden checks:** The report prints messages per second, send-to-delivery delays, and lost and repeated counts that are both zero when every counter is checked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report the middle, slow-tail and worst-case delay from send to delivery, for small and large messages and for safe and fast write modes. | The delay table has rows for small and large messages in safe and fast modes, each with middle, 99th percentile and worst values in rising order. |
| If the delay figures are reported | Find the slowest step in the one-million-message run and speed it up, showing the before and after numbers. | The before and after numbers for the one-million-message run are printed with the slow step named, and the after rate is higher. |
| If the run got faster | Add a long-run mode that mixes in consumer failures, retries, clean-up and re-shares, and checks at the end that every message was handled exactly as the rules say. | The long-run mode ends with a checked summary where every message is confirmed once or sits in the dead-letter topic, with zero rule breaks counted. |
| Once the mixed run checks out | Write one admin report to a text file: topics, partitions, groups, lag, dead letters, disk use and anything unhealthy at the top. | The saved text report starts with the unhealthy items, including a seeded lagging group, and its topic, partition and dead-letter counts match the list commands. |
| If the admin report reads well | Add a machine-readable version of the report and a compare command that shows what changed between two saved reports. | The machine-readable report parses as JSON, and comparing two saved reports prints only the lag and message-count fields that were changed between them. |
| Once reports can be compared | Add limits I can set (lag, dead-letter count, disk use) that make the report command exit with a failure and name the limit that was broken. | With a lag limit set below the current lag the report command exits with a non-zero code and prints the lag limit's name, and exits zero when the limit is raised. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
