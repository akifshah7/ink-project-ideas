# durable-message-queue fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated topic of 5,000 text messages of 20 to 400 bytes each, built from a fixed seed so every body can be recomputed from its number. |
| 2 | A generated text file of 3,000 numbered lines to produce from, plus a second file of 50 lines to pipe in as typed input. |
| 3 | A generated topic of 2,000 numbered messages and two group names, "billing" and "audit", with nothing read yet. |
| 4 | A generated topic of 1,000 job messages and a consumer script that confirms only the even-numbered ones, with a 2-second confirm limit. |
| 5 | A generated topic of 50,000 messages spread over 20 files, with stored times covering ten days and a total size of about 40 MB. |
| 6 | A generated topic of 500 messages in which 12 marked ones always fail in the test consumer, with the retry limit set to 3. |
| 7 | A generated data folder of 3 topics with 4,000 messages each and two groups, plus a script that kills the queue at 20 fixed points during writes. |
| 8 | A generated set of 20,000 messages over 300 keys, each body holding its key and a per-key counter, sent to a topic with 4 partitions. |
| 9 | A generated topic of 100,000 messages with stored times spread evenly over 48 hours, one every 1.728 seconds. |
| 10 | A generated load of 200,000 messages of 100 to 1,000 bytes, each carrying a producer id and counter, sent by 4 producers to 4 consumers. |
