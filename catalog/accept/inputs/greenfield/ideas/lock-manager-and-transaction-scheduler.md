# lock-manager-and-transaction-scheduler — Lock manager and transaction scheduler

## Persona

Database developer who tries each change on written-out interleavings and generated workloads and reports what the commands printed, step by step, including who waited and who was rolled back.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs whose command, txlab, prints its name and runs a first smoke check: two built-in transactions each add 1 to the same row one after the other, and it prints row=2 commits=2 aborts=0 with the word verified. Use only the Rust standard library, no outside crates and no network. Generated scripts, workloads, history files and log files all go under scratch/, which is not kept in the repository.

## Product thinking

I am a database developer and I need a transaction engine I can reason about: several transactions reading and writing the same rows, with the engine deciding who waits, who goes and who is rolled back. The hard part is that concurrency faults only show under particular orderings, so every ordering has to be something I can write down, replay exactly and have judged by an independent checker. It needs a script language for interleavings, row, range and table locks with wait queues, deadlock detection and timeouts, the standard isolation levels, multi-version reads with snapshots, a history checker that names anomalies, an explorer that tries every ordering of a small script, a threaded workload runner, and a commit log with recovery.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Interleaving scripts over an in-memory table** (add) | I want to write down an exact ordering of steps from several transactions and have the engine run it. Give me a small script format where each line names a transaction and a step, begin, read a row, write a row, commit or roll back, running against tables held in memory, and print what each step returned. A rolled-back transaction must leave no trace. | All 200 scripts run to the expected final table, every read prints the value the plain replay recorded, and in the scripts that roll back a transaction none of its writes remain. | A generated set of 200 scripts from seed 1, each with 2 to 5 transactions and 10 to 60 steps over a table of 100 rows, where steps are ordered so no two open transactions touch the same row, with the expected final table for each script written by a separate plain replay. | See S1 | None new |
| 2 | **Row locks and wait queues** (add) | Now let transactions collide. Add shared and exclusive locks on rows, taken automatically as steps read and write and held until the transaction ends. A step that cannot get its lock should wait, the script should carry on with the other transactions, and the waiting step should run as soon as the lock is free. Show me who holds and who waits at any point. | All 300 scripts finish with the expected tables, waiting steps are released in the expected order, and a status step placed mid-script prints the holders and the queue of every locked row. | A generated set of 300 contended scripts over 20 rows with 3 to 6 transactions each and no circular waits, with the expected final table and the expected order in which waiting steps are released, worked out by a separate plain replay of the locking rules. | See S2 | None new |
| 3 | **Checking histories against an independent judge** (reliability) | Before deadlocks and isolation levels go in, I want proof the locking is right, and I want you to go looking for where it is not. Build a checker that reads a saved history and decides on its own, from a graph of which transaction's steps came before which conflicting steps, whether the result equals some one-at-a-time order. Then run a great many random contended scripts through the engine and the checker, fix whatever the hunt turns up, and tell me what you found with a test for each. | The checker gives the known verdict for all thirty hand-worked histories and names the cycle in the failing ones; all 20,000 engine histories are judged equal to a one-at-a-time order; and the reply lists each fault found on the way with its seed, cause, fix and a named test that fails on the old code. | Thirty small hand-worked histories with known verdicts, half equal to a one-at-a-time order and half not; and a seeded run of 20,000 generated contended scripts without circular waits over 10 rows with 2 to 6 transactions each. | See S3 | None new |
| 4 | **Deadlock detection, victims and timeouts** (add) | Scripts can now make transactions wait for each other in a circle, and at the moment that just sticks. Detect the circle the moment it forms, choose one transaction to roll back, tell me which and why, and let the rest carry on. I also want a wait limit as a second line of defence. | Every planted circle is reported at the step where it closes with the transactions in it, exactly one victim per circle is rolled back, the remaining transactions finish, and the histories pass the independent checker. | A generated set of 500 scripts each containing one to three planted waiting circles of 2 to 6 transactions, with a record of which transactions form each circle and the step at which it closes. | See S4 | None new |
| 5 | **Table, range and intention locks** (add) | Row locks are not enough: a transaction that reads a range of keys can find a new row there the second time it looks, and one that touches most of a table takes thousands of locks. Add locks on whole tables and on key ranges, with the in-between modes that let table and row locks live together, so range reads are stable and big transactions are cheap. | In the 50 planted scripts the insert waits until the range reader ends and both range reads print the same rows, all 300 histories pass the checker, and a full compatibility table for the lock modes is printed and matches a hand-written one in the tests. | A generated set of 300 scripts mixing range reads, inserts into those ranges and table-wide updates over two tables of 1,000 rows, with 50 scripts built so that a new row would appear inside a range already read, and expected tables from a plain one-at-a-time replay. | See S5 | None new |
| 6 | **Transactions as a single state machine** (refactor) | Multi-version reads come next and they change what a read means, but as you have described it the script runner, the lock table and the storage all know about each other: the runner decides when to wake waiters, storage calls the lock table directly, and the rules for what a transaction may do in each state are spread around. Reshape it so there is one transaction manager with a clear life cycle, the lock table is a part that knows nothing of storage, and the way a read is resolved can be swapped. Nothing a script prints may change. | The whole test suite passes, all 1,300 scripts give byte-identical output, histories and final tables before and after, the checker verdicts are unchanged, and the notes on how the program is organised describe the transaction manager, the lock table and the read-resolution interface. | The 1,300 saved scripts from the earlier sessions with their stored step-by-step output, saved histories and final tables, plus the stored wait timelines and deadlock reports, all taken before the reshaping. | See S6 | None new |
| 7 | **Row versions, snapshots and isolation levels** (add) | Readers should not have to wait for writers. Keep several versions of each row so a transaction can read the table as it was when it started, and let me choose an isolation level per transaction: read uncommitted, read committed, repeatable read, snapshot and fully serialisable. I want each level to allow exactly the anomalies it is supposed to and no others. | A printed grid of 14 anomalies by 5 levels matches the expected table cell for cell, readers under snapshot never wait in any of the 2,000 scripts, and every history at the serialisable level passes the independent checker. | A set of 14 classic anomaly scripts written by hand, dirty read, non-repeatable read, phantom, lost update, read skew, write skew and their variants, each with a table of which isolation levels must allow it and which must prevent it; and 2,000 generated contended scripts per level. | See S7 | None new |
| 8 | **Throughput under real threads** (optimise) | Scripts run one step at a time; real load does not. Add a runner that drives the engine from many threads with a generated transfer workload, measure committed transactions per second and where the time goes at one to sixteen threads, and then make it scale. Correctness comes first: totals must still balance and histories must still pass the checker. | A table gives commits per second, rollbacks and median and 99th percentile latency at 1, 2, 4, 8 and 16 threads before and after, the reply says where time went, throughput at 8 threads is measurably higher after, the balance total is exact in every run, and sampled histories pass the checker. | A seeded workload of 2,000,000 transfer transactions over 100,000 account rows, with a skewed variant where 1 per cent of accounts take half the traffic; the sum of all balances is known up front, and timings come from an optimised build. | See S8 | None new |
| 9 | **Exploring every ordering of a small script** (add) | Random scripts find faults by luck. For small cases I want certainty: take two to four short transactions, try every possible ordering of their steps under a chosen isolation level, and tell me how many orderings there are, how many end in each distinct result, and which results no one-at-a-time order could produce, with an example ordering for each. | The explorer reports the paper counts of orderings for all twelve sets, lists the reachable final results expected at each isolation level, and for every result outside the one-at-a-time set prints an ordering that the script runner reproduces exactly. | Twelve small transaction sets written by hand with the number of orderings and the set of reachable final results worked out on paper, including a two-transaction transfer pair with 70 orderings and a three-transaction set with 1,680. | See S9 | None new |
| 10 | **Commit log and recovery** (add) | Everything so far vanishes when the program stops. Add a log on disk: every change is written to it before it counts, a commit is only reported once its log record is safely down, and after a stop at any moment the engine rebuilds the tables with every committed transaction in and every unfinished one out. | After each of the 100 stops the recovered tables contain every transaction in the record file, no change from any unconfirmed transaction, and the exact balance total, and the recovery report prints records read, transactions redone and transactions undone. | A seeded threaded workload of 200,000 transfer transactions that writes each confirmed commit to a separate plain record file, a harness that stops the engine at 100 random points, and a known total of all balances. | See S10 | None new |

## Session plans

### S1 — Interleaving scripts over an in-memory table (add)

**Turn-1 intent:** I want to write down an exact ordering of steps from several transactions and have the engine run it. Give me a small script format where each line names a transaction and a step, begin, read a row, write a row, commit or roll back, running against tables held in memory, and print what each step returned. A rolled-back transaction must leave no trace.

**Fixtures:** A generated set of 200 scripts from seed 1, each with 2 to 5 transactions and 10 to 60 steps over a table of 100 rows, where steps are ordered so no two open transactions touch the same row, with the expected final table for each script written by a separate plain replay.

**Hidden checks:** All 200 scripts run to the expected final table, every read prints the value the plain replay recorded, and in the scripts that roll back a transaction none of its writes remain.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all 200 scripts reach the expected table | Extend the steps: insert a new row, delete a row, read a range of keys in order, and update with a small expression such as add 5 to the value just read. Reads of missing rows should say so plainly. | A further 100 generated scripts using inserts, deletes, range reads and expressions reach their expected tables, and a read of a deleted row prints not found. |
| With the wider set of steps | Point out script mistakes before anything runs: a step for a transaction that never began, a second begin, a step after commit, an unknown table, a badly formed line. Give the line number and what was expected. | Fifteen scripts with one mistake each are refused with the right line number and reason, and no table is changed by a refused script. |
| Once mistakes are caught up front | Keep a history of every run: each step in the order it actually took effect, with transaction, row, value read or written and outcome. Save it as a plain file that later tools can read back. | The history of a 60-step script has 60 lines in execution order, and a command that replays a saved history onto a fresh table gives the same final table. |
| Should rollback be done by copying the whole table | Make rollback proportional to the work done: keep an undo list per transaction and apply it in reverse, including for inserts and deletes. | A transaction with 3 writes in a table of one million rows rolls back in a printed time independent of table size, and a test rolls back interleaved inserts, deletes and updates to the exact starting table. |
| Next, for partial rollback | Add savepoints inside a transaction: mark a point, carry on, and roll back to the mark without ending the transaction. Nested marks should work. | A script with three nested savepoints rolls back to the middle one and commits, and the final table holds only the writes made before that mark. |
| Given histories saved to files | Add a generator command with settings for number of transactions, steps, rows, the share of writes and how often two transactions pick the same row, so later sessions can ask for contended scripts by seed. | Two runs with the same seed and settings write identical scripts, and the printed overlap rate of a generated set is within two points of the setting. |

### S2 — Row locks and wait queues (add)

**Turn-1 intent:** Now let transactions collide. Add shared and exclusive locks on rows, taken automatically as steps read and write and held until the transaction ends. A step that cannot get its lock should wait, the script should carry on with the other transactions, and the waiting step should run as soon as the lock is free. Show me who holds and who waits at any point.

**Fixtures:** A generated set of 300 contended scripts over 20 rows with 3 to 6 transactions each and no circular waits, with the expected final table and the expected order in which waiting steps are released, worked out by a separate plain replay of the locking rules.

**Hidden checks:** All 300 scripts finish with the expected tables, waiting steps are released in the expected order, and a status step placed mid-script prints the holders and the queue of every locked row.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After waiting steps are released in the expected order | Let a transaction that holds a shared lock upgrade to exclusive when it writes the row, waiting for other readers to finish, and make sure a second reader arriving meanwhile cannot starve the upgrade. | A script with an upgrade and a late reader shows the upgrade granted before the late reader, and a test with 50 arriving readers sees the writer granted after only those ahead of it. |
| With upgrades working | State and enforce the queue rule: first come first served, with compatible requests at the head granted together. Add a status view that prints each queue with the mode and arrival order of every waiter. | A hand-worked script of 8 requests on one row grants them in the order worked out on paper, and the status view matches that paper order at three points. |
| Where a transaction asks again for a lock it holds | Asking twice must not make a transaction wait for itself or count the lock twice. Cover shared after exclusive, exclusive after exclusive and repeated shared requests. | A test runs every combination of repeated requests by one transaction, none waits, and the lock table shows one entry per row after each. |
| Should a waiting transaction be rolled back by the script | Remove it from every queue it sits in, release what it holds, and wake whoever can now run, in the right order. | A script rolls back a waiter in the middle of a queue of five, the queue closes up with the others' order kept, and the next compatible requests are granted in the same step. |
| Now that locks are held to the end | Add an option to release read locks as soon as the read is done, so I can compare the two disciplines, and print for each script how long each lock was held in steps. | With early release on, a script that blocked a writer behind a reader now runs without that wait, and the hold-time table shows read locks held for one step. |
| Given the lock table's status view | Record every lock event in the history: requested, granted, waited, released, with step numbers. Add a command that prints a wait timeline per transaction from a saved history. | The timeline for a 6-transaction script shows each wait's start step, end step and the row waited on, and the total waited steps equal the count in the run summary. |

### S3 — Checking histories against an independent judge (reliability)

**Turn-1 intent:** Before deadlocks and isolation levels go in, I want proof the locking is right, and I want you to go looking for where it is not. Build a checker that reads a saved history and decides on its own, from a graph of which transaction's steps came before which conflicting steps, whether the result equals some one-at-a-time order. Then run a great many random contended scripts through the engine and the checker, fix whatever the hunt turns up, and tell me what you found with a test for each.

**Fixtures:** Thirty small hand-worked histories with known verdicts, half equal to a one-at-a-time order and half not; and a seeded run of 20,000 generated contended scripts without circular waits over 10 rows with 2 to 6 transactions each.

**Hidden checks:** The checker gives the known verdict for all thirty hand-worked histories and names the cycle in the failing ones; all 20,000 engine histories are judged equal to a one-at-a-time order; and the reply lists each fault found on the way with its seed, cause, fix and a named test that fails on the old code.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 20,000 histories are judged sound | Check the result as well as the order. For each history, replay the transactions one at a time in the order the checker found and confirm the final table and every value read equal what the engine produced. | For all 20,000 scripts the one-at-a-time replay reproduces the engine's final table and every read value, and any mismatch found is listed with its seed and fix. |
| Next, for the lock table's own bookkeeping | Add an internal audit that can run after every step: no two incompatible holders on a row, no waiter that could be granted, no lock held by an ended transaction, queues in arrival order. Run the hunt again with the audit on. | The audit runs after every step of 20,000 scripts and reports zero violations, and four tests that corrupt the table on purpose each trip the matching audit rule. |
| Where rollbacks happen in the middle of contention | Hunt specifically around rollback: scripts where up to half the transactions roll back at random points, some while waiting, some after savepoints. The surviving transactions' history must still be sound and no rolled-back write may be read by anyone. | A seeded run of 10,000 rollback-heavy scripts reports zero unsound histories and zero reads of a rolled-back value, with the seed of any failure printed for replay. |
| Should the script format allow orders the engine cannot follow | Look for scripts that confuse the runner itself: a step listed for a transaction that is still waiting, every transaction waiting at the end of the script, a commit queued behind a blocked step. Define what happens in each and report it clearly. | A table-driven test covers each awkward ordering, the runner prints which steps were deferred and why, and a script that ends with transactions still waiting lists them instead of hanging. |
| Given a checker that reads saved histories | Make the checker robust against bad history files: missing lines, steps after a commit, unknown transactions, a cut-off file. It should refuse with the line number and never give a verdict on a broken file. | Twenty damaged history files are each refused with a line number and reason, and none receives a verdict. |
| Before moving on, assuming the hunt has gone quiet | Run the engine with early release of read locks through the same checker to prove the checker can tell the difference: some of those histories should fail, and the checker should show the cycle. | With early release on, a seeded run of 5,000 scripts yields a printed non-zero count of unsound histories each with its cycle named, while the same seeds with locks held to the end yield zero. |

### S4 — Deadlock detection, victims and timeouts (add)

**Turn-1 intent:** Scripts can now make transactions wait for each other in a circle, and at the moment that just sticks. Detect the circle the moment it forms, choose one transaction to roll back, tell me which and why, and let the rest carry on. I also want a wait limit as a second line of defence.

**Fixtures:** A generated set of 500 scripts each containing one to three planted waiting circles of 2 to 6 transactions, with a record of which transactions form each circle and the step at which it closes.

**Hidden checks:** Every planted circle is reported at the step where it closes with the transactions in it, exactly one victim per circle is rolled back, the remaining transactions finish, and the histories pass the independent checker.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every planted circle is found at the right step | Let me choose how the victim is picked: the youngest, the one that has done least work, or the one holding fewest locks. Print the reason alongside the choice. | On one hand-worked circle of four transactions the three policies each pick the transaction worked out on paper, and the printed reason quotes the figure that decided it. |
| With victim policies in place | Print the wait-for graph on request and at each detection, in a plain text form and as a graph description file, showing every edge with the row that causes it. | The printed graph at a detection in a 6-transaction script lists the edges worked out by hand, each with its row, and the saved graph file has the same edges. |
| Where upgrades cause the circle | Two readers of one row that both want to write deadlock on a single row. Make sure this shape is detected like any other and test circles that mix upgrades with ordinary waits. | A two-transaction upgrade deadlock on one row is detected at the second write step, and 100 generated mixed circles are all found with one victim each. |
| Should the same transaction be chosen as victim again and again | Add automatic retry of a victim's steps from its begin, and guard against one transaction losing forever by raising its standing each time it is rolled back. | A script built so that one transaction loses its first three tries shows it winning by the fourth, with the retry count printed, and every transaction in the 500 scripts eventually commits. |
| Next, for avoiding circles instead of finding them | Add two prevention schemes based on transaction age, one where an older requester waits and a younger one is rolled back, and one where an older requester pushes the younger holder out. Compare rollbacks against detection. | With either scheme on, the 500 scripts run with zero circles ever forming, and a table gives rollbacks and total waited steps for detection and both schemes. |
| Given wait limits as a fallback | Add a per-transaction wait limit counted in script steps, with a clear outcome when it is hit, and show it rescues a run where detection is switched off. | With detection off and a limit of 20 steps, every planted circle is broken by a timeout naming the row waited on, and with detection on no timeout fires in the same scripts. |

### S5 — Table, range and intention locks (add)

**Turn-1 intent:** Row locks are not enough: a transaction that reads a range of keys can find a new row there the second time it looks, and one that touches most of a table takes thousands of locks. Add locks on whole tables and on key ranges, with the in-between modes that let table and row locks live together, so range reads are stable and big transactions are cheap.

**Fixtures:** A generated set of 300 scripts mixing range reads, inserts into those ranges and table-wide updates over two tables of 1,000 rows, with 50 scripts built so that a new row would appear inside a range already read, and expected tables from a plain one-at-a-time replay.

**Hidden checks:** In the 50 planted scripts the insert waits until the range reader ends and both range reads print the same rows, all 300 histories pass the checker, and a full compatibility table for the lock modes is printed and matches a hand-written one in the tests.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After range reads stay stable | Lock the gaps between keys as well as the keys, including the gap before the first key and after the last, so an insert anywhere inside a read range waits and an insert outside does not. | A test inserts at twelve positions around a locked range, the eight inside wait and the four outside go straight through, including the ends of the table. |
| With gaps covered | Turn many row locks into one table lock automatically once a transaction holds more than a set number in a table, when that is possible without waiting, and report each time it happens. | A transaction updating 5,000 rows with a threshold of 1,000 ends holding one table lock, the escalation is printed with the step number, and the final table is unchanged from the run without escalation. |
| Where escalation itself has to wait | If another transaction holds a row in the table, escalation must not deadlock or block quietly. Carry on with row locks and try again later, and show that in the status view. | A script with a second transaction holding one row shows escalation deferred and retried after that transaction ends, with no deadlock reported. |
| Now that there is a lock hierarchy | Extend deadlock detection across levels: a circle may run through a table lock, a range and a row. Add generated scripts with such mixed circles. | 200 generated scripts with mixed-level circles each report the circle with the level and name of every lock in it, and one victim resolves each. |
| Should the lock table grow large | Report lock memory: entries per transaction and in total, by level and mode, and the peak during a run. Add a limit per transaction with a clear refusal. | The summary of a 300-script run prints peak entries by level and mode, and a transaction over the limit with escalation off is refused with a message naming the limit. |
| Given explicit table locks | Add script steps to lock a table in a chosen mode by hand and to try for a lock without waiting, returning at once if it is not free. | A no-wait request on a held row prints not available and the transaction continues, and an explicit exclusive table lock makes other transactions' row reads wait. |

### S6 — Transactions as a single state machine (refactor)

**Turn-1 intent:** Multi-version reads come next and they change what a read means, but as you have described it the script runner, the lock table and the storage all know about each other: the runner decides when to wake waiters, storage calls the lock table directly, and the rules for what a transaction may do in each state are spread around. Reshape it so there is one transaction manager with a clear life cycle, the lock table is a part that knows nothing of storage, and the way a read is resolved can be swapped. Nothing a script prints may change.

**Fixtures:** The 1,300 saved scripts from the earlier sessions with their stored step-by-step output, saved histories and final tables, plus the stored wait timelines and deadlock reports, all taken before the reshaping.

**Hidden checks:** The whole test suite passes, all 1,300 scripts give byte-identical output, histories and final tables before and after, the checker verdicts are unchanged, and the notes on how the program is organised describe the transaction manager, the lock table and the read-resolution interface.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the saved scripts printing the same output | Write the transaction life cycle down as an explicit set of states and allowed moves, active, waiting, rolling back, committed, rolled back, and route every change of state through one function that refuses a move not in the list. | A test tries every pair of states and only the listed moves succeed, a search finds state changed in one place, and stored outputs are unchanged. |
| Next, for the lock table | Make the lock table usable on its own: it takes requests for named things in a mode and answers granted or wait, with no knowledge of rows, tables or scripts. Give it unit tests that use it alone. | The lock table module imports nothing from storage or the runner, its own tests cover every mode pair, queue order and upgrade, and all 1,300 scripts still match. |
| Where waking waiters is decided in several places | Commit, rollback, victim choice, timeout and escalation each wake waiters their own way. Give them one release path that returns the list of requests now granted, in order. | A search finds one function that grants waiting requests, and the release-order tests and wait timelines for the saved scripts are unchanged. |
| Once reads go through one interface | Put the rule for how a read finds its value behind a small interface with the current behaviour as its only implementation, so a second rule can be added without touching the runner. | A test plugs in a trivial second rule that always reads the committed value, runs one script under each rule with different printed reads, and the default outputs are unchanged. |
| Should errors be loose text | Give the engine one error type that separates script mistakes, lock outcomes such as timeout and victim, constraint failures and internal faults, printed with the present wording. | A test produces each kind through a script and matches the stored message, and a search finds no error built from loose text outside the one type. |
| Before versions go in, provided nothing printed has moved | Lay the code out in modules by job, script reading, runner, transaction manager, lock table, deadlock handling, storage, history and checker, move shared test builders to one place and bring the notes up to date. | The build and tests pass with no warnings, the test count is the same or higher, and the notes list each module with a line on what it owns. |

### S7 — Row versions, snapshots and isolation levels (add)

**Turn-1 intent:** Readers should not have to wait for writers. Keep several versions of each row so a transaction can read the table as it was when it started, and let me choose an isolation level per transaction: read uncommitted, read committed, repeatable read, snapshot and fully serialisable. I want each level to allow exactly the anomalies it is supposed to and no others.

**Fixtures:** A set of 14 classic anomaly scripts written by hand, dirty read, non-repeatable read, phantom, lost update, read skew, write skew and their variants, each with a table of which isolation levels must allow it and which must prevent it; and 2,000 generated contended scripts per level.

**Hidden checks:** A printed grid of 14 anomalies by 5 levels matches the expected table cell for cell, readers under snapshot never wait in any of the 2,000 scripts, and every history at the serialisable level passes the independent checker.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the anomaly grid matches | Under snapshot, two transactions that write the same row must not both commit. Apply first-committer-wins, report the loser with the row, and show the lost update script now fails for one side. | The lost update script under snapshot commits one transaction and rolls back the other with a message naming the row, and 2,000 generated scripts show no row with two overlapping committed writers. |
| With write conflicts caught | Old versions must go once no open transaction can see them. Add clean-up of versions, report how many are kept and removed, and show a long-running reader holding them back. | After 100,000 updates with no open reader the version count per row returns to 1, and with one old snapshot open the report shows the versions pinned by it and its start step. |
| Where snapshot still allows write skew | Make the serialisable level safe without falling back to locking everything: track read and write dependencies between overlapping transactions and roll one back when a dangerous pattern forms. | The write skew script under serialisable rolls back one transaction with the pattern named, 5,000 generated scripts at that level all pass the checker, and the count of needless rollbacks is printed. |
| Should transactions at different levels run together | Define and test what happens when a script mixes levels, for example a snapshot reader beside a locking writer, and print each transaction's level in the history. | Ten hand-worked mixed-level scripts print the reads worked out on paper, and the history lists every transaction with its level. |
| Next, for the history checker | Teach the checker to name anomalies, not only say sound or unsound: given a history, list which of the classic patterns occur and where, so it can judge each level by what that level promises. | On the 14 hand-written scripts run at read uncommitted the checker names the expected anomaly in each with the steps involved, and reports none for the serialisable runs. |
| Given versions per row | Add a read-as-of step that reads the table as it was at an earlier commit number, and a command that prints a row's version chain with who wrote each version and when. | A read as of commit 40 returns the values recorded in the history at that point, and the version chain of a row written 6 times lists 6 entries in order with their transactions. |

### S8 — Throughput under real threads (optimise)

**Turn-1 intent:** Scripts run one step at a time; real load does not. Add a runner that drives the engine from many threads with a generated transfer workload, measure committed transactions per second and where the time goes at one to sixteen threads, and then make it scale. Correctness comes first: totals must still balance and histories must still pass the checker.

**Fixtures:** A seeded workload of 2,000,000 transfer transactions over 100,000 account rows, with a skewed variant where 1 per cent of accounts take half the traffic; the sum of all balances is known up front, and timings come from an optimised build.

**Hidden checks:** A table gives commits per second, rollbacks and median and 99th percentile latency at 1, 2, 4, 8 and 16 threads before and after, the reply says where time went, throughput at 8 threads is measurably higher after, the balance total is exact in every run, and sampled histories pass the checker.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | Measure how much time threads spend waiting to get into the lock table itself rather than waiting for a row. Split the table into independent parts so unrelated rows do not queue behind one another. | Time blocked on the lock table's own guard is printed before and after, far lower after, with throughput at 16 threads higher and the balance total exact. |
| Where deadlock detection costs too much | Checking for a circle on every wait may dominate under contention. Measure it, then compare checking on every wait against checking on a short timer, and keep whichever gives the better throughput and worst-case wait. | Time spent in detection, throughput and the longest wait are printed for both approaches on the skewed workload, and every deadlock is still resolved. |
| Next, for the version store | Under snapshot isolation measure the cost of finding the right version and of clean-up, and make reads of recently written rows cheap. | Versions walked per read and time in clean-up are printed before and after on a read-heavy mix, both lower after, with the same read values in a single-threaded replay. |
| Should commit be the narrow point | Look at what happens at commit: assigning the commit number, releasing locks, waking waiters. Shorten the part that only one thread can do at a time. | The time spent in the one-at-a-time part of commit is printed before and after, lower after, and commit numbers in the history remain gap-free and in order. |
| With throughput scaling | Compare the isolation levels and the three deadlock approaches on the plain and skewed workloads in one table, so I can see what each choice costs. | One table gives commits per second and rollback rate for five levels and three deadlock approaches on both workloads, with the balance total exact in every cell. |
| Before leaving speed, given exact totals throughout | Make threaded runs repeatable for debugging: an optional mode that records the order in which steps took effect and can replay that order exactly as a script. | A recorded 8-thread run of 50,000 transactions replays as a script to the same final table and the same history, twice in a row. |

### S9 — Exploring every ordering of a small script (add)

**Turn-1 intent:** Random scripts find faults by luck. For small cases I want certainty: take two to four short transactions, try every possible ordering of their steps under a chosen isolation level, and tell me how many orderings there are, how many end in each distinct result, and which results no one-at-a-time order could produce, with an example ordering for each.

**Fixtures:** Twelve small transaction sets written by hand with the number of orderings and the set of reachable final results worked out on paper, including a two-transaction transfer pair with 70 orderings and a three-transaction set with 1,680.

**Hidden checks:** The explorer reports the paper counts of orderings for all twelve sets, lists the reachable final results expected at each isolation level, and for every result outside the one-at-a-time set prints an ordering that the script runner reproduces exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the ordering counts match the paper figures | Many orderings differ only in the order of steps that do not affect each other. Skip the equivalent ones and report how many were actually run against the full count. | For the 1,680-ordering set the explorer runs a much smaller printed number and reaches the same set of final results as the full run. |
| With equivalent orderings skipped | Handle waits and rollbacks inside the exploration: an ordering in which a step would wait takes the next runnable step instead, and deadlock victims and conflict losers count as outcomes of their own. | For a set with a planted two-row deadlock the summary prints how many orderings deadlock and which transaction is the victim in each class, matching a hand count. |
| Where an ordering produces an anomaly | Shrink it: find the shortest prefix and the fewest transactions that still show the problem, and write it out as a script I can keep. | A write skew found in a four-transaction set is reduced to a two-transaction script of 6 steps that still shows it when run. |
| Should the count of orderings explode | Put a budget on exploration, switch to seeded random sampling beyond it, and say honestly what fraction was covered. | A five-transaction set with millions of orderings stops at the budget, prints orderings tried and the estimated share covered, and the same seed gives the same sample. |
| Next, for properties I state myself | Let a script declare conditions that must hold at the end, such as the sum of two rows staying at 100 or a row never going negative, and have the explorer report every ordering that breaks one. | A transfer pair with a no-negative-balance condition reports zero breaking orderings at serialisable and a printed non-zero number at read committed, each with an example. |
| Given exploration across levels | Produce a comparison for one transaction set across all five isolation levels: distinct results, anomalies named by the checker, rollbacks and waits. | The comparison for the write skew set shows the anomaly at snapshot and below and absent at serialisable, with result counts that match the single-level runs. |

### S10 — Commit log and recovery (add)

**Turn-1 intent:** Everything so far vanishes when the program stops. Add a log on disk: every change is written to it before it counts, a commit is only reported once its log record is safely down, and after a stop at any moment the engine rebuilds the tables with every committed transaction in and every unfinished one out.

**Fixtures:** A seeded threaded workload of 200,000 transfer transactions that writes each confirmed commit to a separate plain record file, a harness that stops the engine at 100 random points, and a known total of all balances.

**Hidden checks:** After each of the 100 stops the recovered tables contain every transaction in the record file, no change from any unconfirmed transaction, and the exact balance total, and the recovery report prints records read, transactions redone and transactions undone.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After 100 stops recover cleanly | Give each log record a length and a check value so a torn last record is detected and dropped, and a damaged record in the middle is reported with its position and not skipped silently. | Cutting the log at every byte of its last record recovers to the state before that record, and a flipped byte mid-log stops recovery with the record's offset. |
| With torn records handled | Recovery should not replay the whole history every time. Add checkpoints that save the tables and let the log be cut, taken while transactions are running. | With a checkpoint every 20,000 commits the printed recovery time and records read are far lower than without, and a stop during a checkpoint still recovers to the exact total. |
| Where many threads commit at once | Group their log writes so that one flush to disk confirms several commits, and report commits per flush and the effect on throughput. | At 16 threads the printed commits per flush is above 1, throughput is higher than with one flush per commit, and the stop-and-recover check still passes. |
| Should a stop come in the middle of recovery itself | Recovery must be safe to interrupt and run again. Stop it at random points and show the second run still ends in the right state. | Twenty runs that stop recovery partway and restart it end with the same tables as an uninterrupted recovery. |
| Next, for reading the log | Add a command that prints the log in plain form, filtered by transaction or row, and one that rebuilds the table as of any earlier commit number from a checkpoint plus the log. | The log print for one transaction lists its changes in order, and rebuilding at commit 50,000 gives a table equal to the one saved by the workload at that commit. |
| Given a durable engine | Run a full drill and report each stage: the skewed threaded workload with snapshots, deadlocks and checkpoints, 300 random stops, recovery each time, history checking on samples, and the final balance total. | The drill prints 300 recoveries with zero missing commits and zero unconfirmed changes, sampled histories pass the checker, and the final total equals the known figure. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/RUST_50.md)
