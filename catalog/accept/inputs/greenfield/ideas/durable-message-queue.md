# durable-message-queue — Durable message queue

## Persona

Backend developer who wants each change proven on realistic batches of thousands of messages and asks to be told exactly what the commands printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: The starting folder is a Go module with a main package that builds one command, mq; its smoke check creates a throwaway topic, appends one message, reads it back by number 0 and prints the body with "mq smoke ok". Use only the Go standard library, with no network access and no outside packages. Data folders, generated message files and load-test output go under scratch/, which is not kept in the repository; tests sit beside the code they cover.

## Product thinking

I am a backend developer and I need a dependable way to hand work from one local program to another without losing or repeating messages. The hard parts are keeping messages safe when a program dies halfway through a write, remembering exactly where each reader left off, and redelivering work that was taken but never finished without breaking the order people rely on. The product needs topics kept in append-only files, producers and consumers on the command line, consumer groups with saved positions, acknowledgements with redelivery and a dead-letter area, clean-up of old data, recovery after a crash, and reports that tell me how fast and how healthy the queue is.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Append-only topic log** (add) | The plan is a durable message queue in Go called mq, which hands work from one local program to another without losing or repeating messages. First, I want a topic that is just a file on disk I can keep adding messages to, where every message gets a number and I can read any of them back by that number. Make a sample topic with a few thousand messages so we can see it work. | Reading messages 0, 2,499 and 4,999 by number prints bodies equal to the recomputed ones, and the topic's message count prints as 5,000. | A generated topic of 5,000 text messages of 20 to 400 bytes each, built from a fixed seed so every body can be recomputed from its number. | See S1 | None new |
| 2 | **Producers and consumers** (add) | Give me a produce command that sends messages from a file or from typed lines into a topic, and a consume command that reads them out in order from wherever I say. | After producing the file, consuming from number 0 prints all 3,000 lines in file order and consuming from 2,900 prints exactly the last 100. | A generated text file of 3,000 numbered lines to produce from, plus a second file of 50 lines to pipe in as typed input. | See S2 | None new |
| 3 | **Consumer groups and offsets** (add) | I want named consumer groups: each group remembers how far it has read in each topic, so I can stop a consumer and start it again later and it carries on from the right place. | Group "billing" reads 700 messages, stops, and on restart its first message is number 700, while group "audit" still starts at 0. | A generated topic of 2,000 numbered messages and two group names, "billing" and "audit", with nothing read yet. | See S3 | None new |
| 4 | **Acknowledgements, redelivery and dead letters** (add) | A consumer should have to confirm each message when the work is done. Anything taken but not confirmed within a time limit should be given out again, and a message that has failed too many times should be moved aside to a dead-letter topic with the reason kept beside it, not retried for ever. | After the limit passes, a second read hands out exactly the 500 odd-numbered messages again and none of the confirmed even ones. On the second topic the dead-letter topic ends up holding exactly the 12 marked messages, each with a stored reason, and the other 488 are confirmed. | A generated topic of 1,000 job messages and a consumer script that confirms only the even-numbered ones, with a 2-second confirm limit. Plus a generated topic of 500 messages in which 12 marked ones always fail in the test consumer, with the retry limit set to 3. | See S4 | None new |
| 5 | **Tidy-up of the file-writing code** (refactor) | By now topics, lookup files, group positions, the unconfirmed list and the dead-letter area each write their files in their own way, each with its own copy of the check-value and write-then-rename code. Before we add clean-up and crash recovery, pull all of that into one shared layer for reading and writing records safely, so that a new kind of file takes a few lines and a fix to safe writing is made in one place. Nothing may behave differently: every test still passes and saved sample folders give the same output before and after. Bring the notes on how the program is organised up to date. | The whole test suite passes, the fixed command list run on the 30 saved folders gives byte-identical output before and after the tidy-up, the data files it writes are byte-for-byte the same, and the notes name the new shared layer and every file kind that goes through it. | A generated set of 30 saved data folders under scratch/ that between them use every command so far (split topics, keys and headers, two groups, unconfirmed lists, dead letters), each with the recorded output of one fixed list of commands taken before the tidy-up. | See S5 | None new |
| 6 | **Retention and compaction** (add) | Topics will grow for ever unless something clears them out. Let me set a keep-for time and a size limit on a topic and have old files removed safely. | With keep-for set to three days and a 10 MB size limit, the clean-up deletes whole old files, the first number left is printed, and no remaining message is older than three days or beyond the size limit by more than one file. | A generated topic of 50,000 messages spread over 20 files, with stored times covering ten days and a total size of about 40 MB. | See S6 | None new |
| 7 | **Crash recovery** (add) | I need to trust this after a power cut. Make a test that kills the queue at awkward moments and a start-up check that brings every topic back to a clean state. | After each kill the start-up check prints a clean state for every topic and every message that was answered as stored before the kill reads back correctly. | A generated data folder of 3 topics with 4,000 messages each and two groups, plus a script that kills the queue at 20 fixed points during writes. | See S7 | None new |
| 8 | **Fault hunt across the whole queue** (reliability) | Go looking for faults yourself across everything built so far and fix what you find, each with a test that would have caught it. Start with every way a data folder can be malformed: missing files, empty files, wrong check values, a lookup longer than its topic, a format number from the future, junk file names. Each one must give a clear message naming the file and the fault, never a crash. Tell me what you found. | Every one of the 60 broken folders gives a message naming the file and the fault with a non-zero exit code and no crash trace, the healthy folder passes, and each fault found on the way is listed with the name of the new test that catches it. | A generated set of 60 deliberately broken data folders under scratch/, one fault each (an empty topic file, a lookup longer than its topic, a zero-byte position file, an unconfirmed list naming a message that does not exist, an unknown format number and so on), plus one healthy folder. | See S8 | None new |
| 9 | **Partitions, ordering and the admin report** (add) | One file per topic limits speed. Let a topic be split into several partitions, with messages that share a key always landing in the same one so their order is kept. Once that is in, I also want one report that tells me how healthy the whole queue is. | Every key appears in exactly one partition, and within each partition every key's counters come out in rising order. | A generated set of 20,000 messages over 300 keys, each body holding its key and a per-key counter, sent to a topic with 4 partitions. | See S9 | None new |
| 10 | **Throughput measurements and speed pass** (optimise) | I want hard numbers. Build a load run with 4 producers and 4 consumers working at once on one million messages, measure messages per second and the delay from send to delivery, and tell me where the time goes. Then make the slowest part faster and give me the before and after numbers, with nothing lost and nothing repeated in either run. | The reply names the step where most of the time went, prints messages per second and the middle, 99th-percentile and worst delay before and after, the after rate is higher, and the lost and repeated counts are zero in both runs when every counter is checked. | A generated load under scratch/ of 1,000,000 messages of 100 to 1,000 bytes, each carrying a producer id and counter, sent by 4 producers to 4 consumers over a topic with 4 partitions. | See S10 | None new |

## Session plans

### S1 — Append-only topic log (add)

**Turn-1 intent:** The plan is a durable message queue in Go called mq, which hands work from one local program to another without losing or repeating messages. First, I want a topic that is just a file on disk I can keep adding messages to, where every message gets a number and I can read any of them back by that number. Make a sample topic with a few thousand messages so we can see it work.

**Fixtures:** A generated topic of 5,000 text messages of 20 to 400 bytes each, built from a fixed seed so every body can be recomputed from its number.

**Hidden checks:** Reading messages 0, 2,499 and 4,999 by number prints bodies equal to the recomputed ones, and the topic's message count prints as 5,000.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Split the topic into several files once one grows past a size I set, and keep reads by number working across the split. | With the size limit set to 64 KB the topic folder holds more than one file, and reading every number from 0 to 4,999 still returns the recomputed bodies. |
| With reads by number correct across several files | Add a check value to every stored message so a damaged one is reported with its number instead of being returned as if it were fine. | After flipping one byte inside message 1,234 on disk, reading it prints a damage error naming number 1,234 while messages 1,233 and 1,235 read back fine. |
| Now that a damaged message is reported by its number | Let a message carry a key and a few named headers as well as its body, including bodies with line breaks and non-text bytes. | A test stores 200 messages with a key, three headers and bodies holding line breaks and all 256 byte values, and reads each back byte-for-byte equal. |
| Provided keys and headers survive a round trip | Add a small lookup file per topic file so reading message 90,000 out of 100,000 does not scan from the start, and tell me the time before and after. | On a generated 100,000-message topic the printed time to read message 90,000 with the lookup file is at least ten times lower than the printed time without it. |
| Should the lookup file make far reads at least ten times quicker | Rebuild the lookup file from the topic file when it is missing or does not match, and say that this happened. | After deleting one lookup file and cutting another short, the next read prints a "lookup rebuilt" line for each and returns the correct message. |
| As soon as a missing or short lookup file rebuilds itself | Add a command that lists every topic with its message count, first and last number, file count and size on disk. | The list command prints one row per topic whose message count, first and last number, file count and bytes match values counted directly from the folder. |

### S2 — Producers and consumers (add)

**Turn-1 intent:** Give me a produce command that sends messages from a file or from typed lines into a topic, and a consume command that reads them out in order from wherever I say.

**Fixtures:** A generated text file of 3,000 numbered lines to produce from, plus a second file of 50 lines to pipe in as typed input.

**Hidden checks:** After producing the file, consuming from number 0 prints all 3,000 lines in file order and consuming from 2,900 prints exactly the last 100.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run of produce and consume | Let the producer send in batches and choose between writing each batch safely to disk before answering or answering sooner, and report the speed of both on 50,000 messages. | The run prints messages per second for safe and fast modes on 50,000 messages, and the topic holds exactly 50,000 messages after each run. |
| When both the safe and the fast speed have been reported | Let a consumer wait at the end of a topic and pick up new messages as another program adds them, with a time limit after which it stops and says how many it got. | A consumer started at the end of the topic with a 3-second limit prints the 25 messages a second process adds and then a line saying it got 25 before stopping. |
| Next, with the waiting consumer picking up new messages | Stop two producers running at the same moment from mixing their bytes; every message must come out whole and numbering must have no gaps. | After two producers each send 20,000 tagged messages at once, the topic holds 40,000 messages numbered 0 to 39,999 with no gaps and every body matches its tag pattern in full. |
| Assuming two producers at once leave a clean log with no gaps | Let a producer attach its own id and sequence number so the same batch sent twice after a failure is stored only once. | Sending the same 500-message batch twice with the same producer id and sequence numbers leaves the topic count 500 higher, not 1,000. |
| Following proof that a repeated batch is stored only once | Let me start a consume from a moment in time, say 3 o'clock yesterday, so I can run a consumer again over everything that arrived since a bad release. | On a generated topic of 100,000 messages with stored times one every 1.728 seconds over 48 hours, consuming from 15:00 on the first day prints a first message whose time is the earliest one at or after that moment, and the count equals the number computed from the spacing. |
| Before moving on, provided consuming from a moment in time counts right | Add output formats for consume: body only, one record per line with number, key and time, and a count-only mode. | The body-only output has one body per message, the record output has number, key and time on every line, and count-only prints a single number equal to the topic's count. |

### S3 — Consumer groups and offsets (add)

**Turn-1 intent:** I want named consumer groups: each group remembers how far it has read in each topic, so I can stop a consumer and start it again later and it carries on from the right place.

**Fixtures:** A generated topic of 2,000 numbered messages and two group names, "billing" and "audit", with nothing read yet.

**Hidden checks:** Group "billing" reads 700 messages, stops, and on restart its first message is number 700, while group "audit" still starts at 0.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Save a group's position only when the consumer says so, and show what happens to the unsaved messages when the consumer is stopped and started again. | A consumer reads 300 messages, saves at 200 and is stopped; on restart the first message printed is number 200 and messages 200 to 299 appear a second time. |
| Where unsaved messages come back after a restart as expected | Let two consumers in the same group share one topic so each message goes to only one of them, and show the split on 10,000 messages. | Two consumers in one group drain a 10,000-message topic and the two printed number lists together hold each number 0 to 9,999 exactly once. |
| Having seen the split across two consumers with no repeats and no gaps | When one of the two consumers stops answering, hand its unfinished share to the other after a time limit. | When one consumer is frozen holding 50 unsaved messages, those 50 numbers appear in the other consumer's output only after the time limit has passed. |
| After a frozen consumer's share is handed over | Add a command that shows, per group and topic, the saved position, the newest message number and how far behind the group is. | The lag command prints, for each group and topic, a saved position, a newest number and a behind count equal to newest minus saved in a hand-set case. |
| Assuming the lag report matches the hand-set case | Let me move a group's position to the start, the end, or a given number, and refuse a number outside the topic with a clear message. | Moving a group to start, end and number 1,500 makes the next read begin at 0, at nothing and at 1,500, and asking for 9,999,999 prints a refusal naming the valid range. |
| Now that a group's position can be moved | Let a replay run under a separate temporary group so it does not disturb the real group's position. | After a replay under a temporary group the real group's saved position is unchanged and the temporary group is no longer listed. |

### S4 — Acknowledgements, redelivery and dead letters (add)

**Turn-1 intent:** A consumer should have to confirm each message when the work is done. Anything taken but not confirmed within a time limit should be given out again, and a message that has failed too many times should be moved aside to a dead-letter topic with the reason kept beside it, not retried for ever.

**Fixtures:** A generated topic of 1,000 job messages and a consumer script that confirms only the even-numbered ones, with a 2-second confirm limit. Plus a generated topic of 500 messages in which 12 marked ones always fail in the test consumer, with the retry limit set to 3.

**Hidden checks:** After the limit passes, a second read hands out exactly the 500 odd-numbered messages again and none of the confirmed even ones. On the second topic the dead-letter topic ends up holding exactly the 12 marked messages, each with a stored reason, and the other 488 are confirmed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given that the opening check passes | Let a consumer hand a message back on purpose with a delay, so it is retried later rather than straight away. | A message handed back with a 5-second delay is not returned by reads in the next 4 seconds and is returned by a read after 5 seconds, by the logged times. |
| When delayed retries arrive at the right time | Handle confirmations that arrive out of order: the saved position should only move past a message when everything before it is confirmed too. | After confirming messages 5, 6 and 7 but not 4, the saved position prints 4, and it jumps to 8 once message 4 is confirmed. |
| With out-of-order confirmations handled | Keep the taken-but-not-confirmed list on disk so a restart of the queue does not lose track of it, and show the list with a command. | After a restart with 37 messages taken and not confirmed, the show command lists those same 37 numbers with their delivery counts. |
| After the unconfirmed list survives a restart | Record with each dead letter the original topic, number, group, delivery count, last error text and the time of each attempt. | Each dead-letter record prints the original topic, number, group, delivery count of 3, last error text and three attempt times in rising order. |
| Now that each dead letter carries its failure history | Let me send chosen dead letters back to their original topic for another go, without them being counted as already failed. | Sending 4 chosen dead letters back puts 4 new messages on the original topic with delivery count starting again at 1, and the dead-letter list drops to 8. |
| Should sending dead letters back work as described | Stop one bad message from holding up everything behind it: keep delivering later messages while it waits for retry, unless the topic is marked as strict order. | With message 100 waiting for retry, the consumer log shows messages 101 to 150 delivered before 100 is retried, and with strict order set none of them are. |

### S5 — Tidy-up of the file-writing code (refactor)

**Turn-1 intent:** By now topics, lookup files, group positions, the unconfirmed list and the dead-letter area each write their files in their own way, each with its own copy of the check-value and write-then-rename code. Before we add clean-up and crash recovery, pull all of that into one shared layer for reading and writing records safely, so that a new kind of file takes a few lines and a fix to safe writing is made in one place. Nothing may behave differently: every test still passes and saved sample folders give the same output before and after. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated set of 30 saved data folders under scratch/ that between them use every command so far (split topics, keys and headers, two groups, unconfirmed lists, dead letters), each with the recorded output of one fixed list of commands taken before the tidy-up.

**Hidden checks:** The whole test suite passes, the fixed command list run on the 30 saved folders gives byte-identical output before and after the tidy-up, the data files it writes are byte-for-byte the same, and the notes name the new shared layer and every file kind that goes through it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the saved folders give identical output on the shared layer | Every command reads its own options and prints its own usage text in its own style. Move them onto one table of commands and options so adding a command means adding one entry, with nothing the user sees changing. | The usage text and the error text for a wrong option are byte-identical to the recorded ones for every command, and the list of commands is printed from the one table. |
| With the commands on one table | The time limits read the machine's clock directly in a dozen places, which makes the redelivery and retry tests sleep. Pass one clock through instead so tests can move time by hand, without changing any result. | The redelivery, delayed-retry and hand-over tests pass using a hand-moved clock, the printed test-suite time before and after shows it dropped, and the 30 saved folders still give identical output. |
| Now that tests can move time by hand | The consumer code has grown into one very long file. Split group positions, sharing between consumers, the unconfirmed list and dead letters into separate parts with small, named ways in. | The reply lists each part with one line on what it owns, the build has no circular imports, all tests pass and the saved folders give identical output. |
| Should failures still be reported in several different styles inside the code | Give the code one set of named failure kinds, each tied to the exit code and wording it already has today, so callers stop comparing message text. | A recorded table of 25 failing commands shows the same message and exit code for each before and after, and no code path compares message text any more. |
| Given the failure kinds are in one place | The tests build their sample topics in many copied ways. Make one shared helper for generated topics and groups and move every test onto it, without losing a test. | The same test names pass before and after, the test count is not lower, and the printed number of set-up lines in the tests has gone down. |
| Before moving on, provided every test still passes | Write down the on-disk layout of each file kind in the notes, and add a test that keeps that description honest against the code. | The notes describe every file kind field by field, and a test that reads the field sizes from the notes fails when one size constant in the code is changed and passes when it is put back. |

### S6 — Retention and compaction (add)

**Turn-1 intent:** Topics will grow for ever unless something clears them out. Let me set a keep-for time and a size limit on a topic and have old files removed safely.

**Fixtures:** A generated topic of 50,000 messages spread over 20 files, with stored times covering ten days and a total size of about 40 MB.

**Hidden checks:** With keep-for set to three days and a 10 MB size limit, the clean-up deletes whole old files, the first number left is printed, and no remaining message is older than three days or beyond the size limit by more than one file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Never remove messages a consumer group has not read yet unless I say that is allowed, and report which group is holding the data back. | With one group still at number 1,000, the clean-up removes nothing past that point and prints the group's name as holding data back, and with the override flag it removes it. |
| When unread data is protected and the holding group is named | Add a keep-latest mode for topics with keys: only the newest message per key is kept, with the surviving messages keeping their original numbers. | After keep-latest on 20,000 messages over 500 keys, the topic holds exactly 500 messages, one per key, each with the number it had before. |
| With keep-latest leaving one message per key | Say clearly when the asked-for time is older than what retention kept, naming the earliest time still available. | Asking for a time before the oldest kept message prints a warning naming the earliest time still held, equal to the first message's stored time. |
| Assuming a too-old start time is answered with a clear warning | Make the clean-up safe to interrupt: kill it halfway on a 200,000-message topic and show the topic still reads correctly afterwards. | A clean-up on a 200,000-message topic is killed halfway and a full read afterwards returns every expected message with correct check values and no repeats. |
| Following a killed clean-up that leaves a good topic | Let reads and writes continue while a clean-up runs, and show that a consumer in the middle of the topic sees no gaps or repeats. | A consumer reading the middle of the topic during a clean-up prints numbers that rise one by one with no gap or repeat, while a producer's 5,000 new messages are all stored. |
| Once clean-up runs alongside reads and writes | Add a dry-run that says how many messages and bytes each rule would remove without touching anything. | The dry-run prints message and byte counts per rule, the folder's file list and sizes are unchanged afterwards, and a real run removes the same counts. |

### S7 — Crash recovery (add)

**Turn-1 intent:** I need to trust this after a power cut. Make a test that kills the queue at awkward moments and a start-up check that brings every topic back to a clean state.

**Fixtures:** A generated data folder of 3 topics with 4,000 messages each and two groups, plus a script that kills the queue at 20 fixed points during writes.

**Hidden checks:** After each kill the start-up check prints a clean state for every topic and every message that was answered as stored before the kill reads back correctly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean state after every one of the 20 kills | Handle a half-written last message: cut the file back to the last whole message and report how many bytes were dropped. | After appending 57 bytes of a partial message to the last file, start-up prints that 57 bytes were dropped and the message count is unchanged. |
| As soon as a torn tail is trimmed and the dropped bytes reported | Handle damage in the middle of a file: fence off the bad stretch, keep everything readable around it, and list the lost message numbers. | After overwriting 2,000 bytes in the middle of a file, start-up lists the exact lost message numbers and all other numbers read back with good check values. |
| Where damage in the middle of a file is fenced off | Check on start-up that group positions and the unconfirmed list do not point past the end of a trimmed topic, and repair them. | With a group position and three unconfirmed entries set beyond the trimmed end, start-up prints each repair and the stored values afterwards are within the topic's range. |
| Now that positions past a trimmed end are repaired | Write a test driver that runs produce, consume and confirm for a few thousand messages, kills the process at a hundred random points, and proves no confirmed message is lost and none is skipped. | The driver prints 100 kill points, zero confirmed messages lost and zero skipped, and exits with success. |
| Should the hundred-kill run find nothing lost and nothing skipped | Add a lock so two copies of the queue cannot open the same data folder, and clear a stale lock left by a dead process. | A second queue started on the same folder exits with a "folder in use" message, and a lock file naming a dead process id is cleared with a printed note on the next start. |
| With the folder lock in place | Add a check command that inspects a data folder without changing it and prints a health report per topic with a pass or fail line. | The check command prints one pass or fail line per topic, fails the topic with seeded damage, and leaves every file's size and change time untouched. |

### S8 — Fault hunt across the whole queue (reliability)

**Turn-1 intent:** Go looking for faults yourself across everything built so far and fix what you find, each with a test that would have caught it. Start with every way a data folder can be malformed: missing files, empty files, wrong check values, a lookup longer than its topic, a format number from the future, junk file names. Each one must give a clear message naming the file and the fault, never a crash. Tell me what you found.

**Fixtures:** A generated set of 60 deliberately broken data folders under scratch/, one fault each (an empty topic file, a lookup longer than its topic, a zero-byte position file, an unconfirmed list naming a message that does not exist, an unknown format number and so on), plus one healthy folder.

**Hidden checks:** Every one of the 60 broken folders gives a message naming the file and the fault with a non-zero exit code and no crash trace, the healthy folder passes, and each fault found on the way is listed with the name of the new test that catches it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every broken folder gives a clear message | Write a very small second version of the queue rules that keeps everything in plain lists in memory, then run a few hundred random sequences of produce, consume, confirm, hand back and clean-up against both and fix every difference. | 500 seeded random sequences run against the real queue and the in-memory version end with zero differences, and any difference found on the way is listed with its seed and the test added for it. |
| Now that the queue agrees with the simple in-memory version | Push the sizes: one message of 200 MB, a topic of two million tiny messages, a message with 10,000 headers, a key of 1 MB. Each must either work or be refused with the limit named, without memory running away. | For each oversized case the run prints either a byte-equal read-back or a refusal naming the limit, and the printed peak memory stays under a bound stated in the reply. |
| With oversized input handled | Make every write, flush and rename able to fail on purpose in tests, as a full disk would, and check the queue after a failure at each point in turn. | A test fails each write point in turn and after every one the check command passes on the folder, no message answered as stored is missing, and the producer was told about the failure. |
| Should any of those failed writes have needed a fix | Go through awkward input to the commands themselves: empty lines, a last line with no line break, bytes that are not valid text, an empty key, negative and enormous numbers, a topic name with a slash in it. | A table of at least 40 awkward inputs shows for each either the correct stored result or a clear refusal, none ends in a crash trace, and each has a test. |
| Given clean handling of awkward command input | Run 8 producers, 8 consumers, a clean-up and a lag reader against one folder at the same moment with the language's race checker switched on, and fix whatever it reports. | The race checker reports nothing over the run, and the counters carried in the messages show every message confirmed once or parked as a dead letter, with none lost. |
| Before leaving this round, provided the crowded run is clean | Look for time faults: a clock that jumps back an hour or forward a day in the middle of confirm limits, delayed retries and keep-for clean-up. | With a hand-moved clock jumping back an hour and forward a day, no message is handed out again before its limit, none is lost, clean-up removes nothing newer than the keep-for time by stored time, and the new tests are named. |

### S9 — Partitions, ordering and the admin report (add)

**Turn-1 intent:** One file per topic limits speed. Let a topic be split into several partitions, with messages that share a key always landing in the same one so their order is kept. Once that is in, I also want one report that tells me how healthy the whole queue is.

**Fixtures:** A generated set of 20,000 messages over 300 keys, each body holding its key and a per-key counter, sent to a topic with 4 partitions.

**Hidden checks:** Every key appears in exactly one partition, and within each partition every key's counters come out in rising order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With per-key order holding inside each partition | Share partitions out among the consumers in a group, and share them out again when a consumer joins or leaves. | With three consumers the 8 partitions are split 3, 3 and 2, and the printed owner table changes to cover all 8 again after one consumer leaves and after one joins. |
| When partitions are shared out again on join and leave | Make sure a message is never handled by two consumers during a re-share; the old owner must stop before the new one starts. | The handling log from a run with five re-shares shows no message number handled by two consumers and each old owner's stop line placed before the new owner's start line. |
| After a run of re-shares with no message handled twice | Give a consumer a merged read across all partitions ordered by message time, for jobs that want one stream. | The merged read over all partitions prints messages with stored times that never go down, and its count equals the sum of the partition counts. |
| Now that the merged read comes out in time order | Show lag, size and newest message per partition, and flag a partition that takes far more traffic than the rest. | The per-partition report prints lag, bytes and newest number for each, and flags the one partition that the generated data loads with 70% of the traffic. |
| Given a per-partition report that flags the overloaded one | Write one admin report to a text file: topics, partitions, groups, lag, dead letters, disk use and anything unhealthy at the top. | The saved text report starts with the unhealthy items, including a seeded lagging group, and its topic, partition and dead-letter counts match the list commands. |
| Provided the admin report lists the unhealthy items first | Add limits I can set (lag, dead-letter count, disk use) that make the report command exit with a failure and name the limit that was broken. | With a lag limit set below the current lag the report command exits with a non-zero code and prints the lag limit's name, and exits zero when the limit is raised. |

### S10 — Throughput measurements and speed pass (optimise)

**Turn-1 intent:** I want hard numbers. Build a load run with 4 producers and 4 consumers working at once on one million messages, measure messages per second and the delay from send to delivery, and tell me where the time goes. Then make the slowest part faster and give me the before and after numbers, with nothing lost and nothing repeated in either run.

**Fixtures:** A generated load under scratch/ of 1,000,000 messages of 100 to 1,000 bytes, each carrying a producer id and counter, sent by 4 producers to 4 consumers over a topic with 4 partitions.

**Hidden checks:** The reply names the step where most of the time went, prints messages per second and the middle, 99th-percentile and worst delay before and after, the after rate is higher, and the lost and repeated counts are zero in both runs when every counter is checked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after numbers are in | Safe mode pays for a disk flush on every batch. Measure it on 200,000 messages from 4 producers, then let batches that arrive together share one flush, and show the numbers. | Safe-mode messages per second on 200,000 messages are printed before and after with the after figure higher, and the hundred-kill run still reports zero answered messages lost. |
| With safe mode sharing its flushes | Measure the memory a consumer uses reading a 2 GB topic from start to end, say where it goes, and keep it flat however long the topic is. | Peak memory for the full read is printed before and after, the after figure stays under a bound stated in the reply, and the output of the read is byte-identical. |
| Should start-up on a large folder take more than a couple of seconds | Measure start-up on a folder holding 5 million messages, find what it rescans, and make it check only what could have changed since the last clean stop. | Start-up time on the 5-million-message folder is printed before and after with the after figure lower, and the seeded damaged folders are all still caught. |
| Now that start-up is quick | Time keep-latest clean-up on 2 million messages over 50,000 keys, show where time and memory go, and speed it up. | Time and peak memory for the keep-latest run are printed before and after, both lower or equal with time lower, and the surviving message numbers are identical in both runs. |
| Given faster clean-up with the same survivors | Measure confirms per second with 500,000 messages taken and not yet confirmed, find the cost in keeping the unconfirmed list on disk, and cut it. | Confirms per second are printed before and after with the after figure higher, and the unconfirmed list shown after a restart is the same in both versions. |
| Before closing this round, provided all five measurements improved | Put these measurements behind one benchmark command that writes a table to a file, and a compare that flags any row that got more than 20% slower than a saved table. | The benchmark file has one row per measured case, and with a test-only delay switched on in the write path the compare flags that row and exits with a non-zero code. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
