# durable-message-queue fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated topic of 5,000 text messages of 20 to 400 bytes each, built from a fixed seed so every body can be recomputed from its number. |
| 2 | A generated text file of 3,000 numbered lines to produce from, plus a second file of 50 lines to pipe in as typed input. |
| 3 | A generated topic of 2,000 numbered messages and two group names, "billing" and "audit", with nothing read yet. |
| 4 | A generated topic of 1,000 job messages and a consumer script that confirms only the even-numbered ones, with a 2-second confirm limit. Plus a generated topic of 500 messages in which 12 marked ones always fail in the test consumer, with the retry limit set to 3. |
| 5 | A generated set of 30 saved data folders under scratch/ that between them use every command so far (split topics, keys and headers, two groups, unconfirmed lists, dead letters), each with the recorded output of one fixed list of commands taken before the tidy-up. |
| 6 | A generated topic of 50,000 messages spread over 20 files, with stored times covering ten days and a total size of about 40 MB. |
| 7 | A generated data folder of 3 topics with 4,000 messages each and two groups, plus a script that kills the queue at 20 fixed points during writes. |
| 8 | A generated set of 60 deliberately broken data folders under scratch/, one fault each (an empty topic file, a lookup longer than its topic, a zero-byte position file, an unconfirmed list naming a message that does not exist, an unknown format number and so on), plus one healthy folder. |
| 9 | A generated set of 20,000 messages over 300 keys, each body holding its key and a per-key counter, sent to a topic with 4 partitions. |
| 10 | A generated load under scratch/ of 1,000,000 messages of 100 to 1,000 bytes, each carrying a producer id and counter, sent by 4 producers to 4 consumers over a topic with 4 partitions. |
