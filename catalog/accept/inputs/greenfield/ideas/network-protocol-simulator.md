# network-protocol-simulator — Network protocol simulator

## Persona

Networking student who asks for each feature to be run on realistic lossy-link scenarios and studies the numbers the written replies report.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder holds a CMake project that builds one C++ executable, plus a CTest smoke test. The command is called linksim, and its first smoke check sends three numbered messages across a loss-free pretend link with a 50 ms delay and prints their arrival times on the virtual clock. Use only the C++ standard library, and never open a real socket or touch the network. Generated files, logs and traces go under scratch/, which is not kept in the repository; scenario scripts that belong to the test suite live in scenarios/.

## Product thinking

I am a networking student and I want to learn how reliable delivery really works by building a transport protocol myself and running it over a pretend link on my own machine, with no real network involved. The hard part is that everything interacts: loss, reordering, duplication and delay all happen at once, timers fire at awkward moments, and a result is only trustworthy if the same seed gives the same run every time. The product needs a simulated link with a virtual clock, packets with checksums, stop-and-wait and sliding-window delivery, adaptive retransmission timers, congestion control, connection setup and teardown, scripted faults, several flows sharing one link, and a trace recorder with fairness reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Simulated link, virtual clock and packets** (add) | I'd like to build a network protocol simulator in C++ called linksim, for building a reliable transport protocol and running it over a pretend link on one machine. To begin, build a pretend link between two endpoints driven by a virtual clock: I set delay, loss rate and bandwidth, send numbered messages, and get a log of what arrived and when. Nothing may touch a real network. | The log has one line per message with its send time and either an arrival time or 'lost', no arrival is earlier than send time plus 50 ms, and the lost share is between 4 and 6 percent. | A generated stream of 10,000 numbered messages of 100 bytes each, sent over a pretend link set to 50 ms delay, 5 percent loss and 1 megabit per second. | See S1 | None new |
| 2 | **Stop-and-wait and sliding-window delivery** (add) | Deliver a 1 MB generated file reliably over a link with 10 percent loss, one packet at a time with an acknowledgement for each, and prove the received bytes match the original. | The transfer finishes and the checksum and length of the received file equal those of the original, with exactly one packet in flight at any time according to the log. | A generated 1 MB file of seeded random bytes and a link set to 10 percent loss, 20 ms delay and 1,000-byte packets. | See S2 | None new |
| 3 | **One sender and receiver with swappable parts** (refactor) | Stop-and-wait and the two window variants were each written as their own sender and receiver, and a lot is repeated between them. Before I ask for adaptive timers and congestion control, tidy this up: one sender core and one receiver core, with the resend rule, the timer and the decision on how much may be sent right now as separate parts that can be swapped. Runs must come out exactly as before: same seed, same log. Bring the notes on how the program is organised up to date. | The full test suite passes, all 24 runs give logs with the same checksums as before, the three delivery methods are now settings of one sender and one receiver, and the notes describe the parts. | Logs of 24 seeded runs saved before the tidy-up: stop-and-wait and both window variants, each at four loss rates and two seeds, with a checksum of every log. | See S3 | None new |
| 4 | **Retransmission timers** (add) | Replace the fixed timeout with one that adapts: measure round-trip time, smooth it, and set the timeout from the average and how much it varies. | The log shows the smoothed round-trip estimate settling between 80 and 120 ms, the timeout always equal to the stated formula of average plus a multiple of the variation, and the file checksum matches. | A generated 2 MB transfer over a link whose delay varies at random between 40 and 60 ms with 2 percent loss, with every round-trip measurement logged. | See S4 | None new |
| 5 | **Congestion control** (add) | The sender must find the link's capacity by itself. Add a congestion window that starts small, grows fast, then grows slowly, and backs off on loss. | The log shows the congestion window starting at one or two packets, doubling each round trip at first, later growing by about one packet per round trip, and falling after each queue drop, and the file matches. | A generated 5 MB transfer over a link of 2 megabits per second with 25 ms delay and a queue of 30 packets, with no random loss. | See S5 | None new |
| 6 | **Connection open and close** (add) | Add proper connection setup and teardown: a handshake that agrees starting sequence numbers, and a close that makes sure both sides got everything. | The log shows a three-step opening in which each side acknowledges the other's starting number, both checksums match after the transfer, and both sides print a final 'closed' state only after all data was acknowledged. | A generated exchange of 200 kB in each direction between two endpoints over a clean 20 ms link, each side picking its starting sequence number from a seed. | See S6 | None new |
| 7 | **Fault injection scripts** (add) | I want to write a small script that says what goes wrong and when: "at 2.0 s drop the next 5 packets", "from 3 s to 4 s the link is down", "corrupt packet 120". | The log shows exactly five packets dropped starting at 2.0 s, no deliveries between 3 s and 4 s, packet 120 failing its checksum, and the transfer still finishing with a matching file. | A generated fault script of six lines (drop the next 5 packets at 2.0 s, link down from 3 s to 4 s, corrupt packet 120, and three more) run against a 1 MB transfer. | See S7 | None new |
| 8 | **Protocol hardening under random faults** (reliability) | Now use those scenario tools to go looking for faults in the protocol yourself. Run thousands of seeded random-fault scenarios across every delivery method, with loss, reordering, duplication, corruption and outages all at once, and check each against rules that must always hold: every byte delivered once and in order, nothing delivered that was not sent, every connection ends closed or reports a failure, no run stalls forever. Fix what you find, keep each failing scenario as a script that replays it with a test, and tell me what turned up. | The run prints how many scenarios were checked against each always-true rule and ends with zero violations, the reply lists every fault found on the way, and each one has a saved scenario script that the test suite replays. | 5,000 generated seeded scenarios mixing all fault kinds over transfers of 10 kB to 2 MB, plus the hand-written scenario scripts from the fault-script work. | See S8 | None new |
| 9 | **Several flows on one link, traces and fairness reports** (add) | Run several connections at once through one shared narrow link, each with its own endpoints, and report what each one got. | The report prints one row per flow with bytes delivered, throughput, loss and finish time, every flow's received checksum matches, and the throughputs sum to no more than the link capacity. | Four generated flows of 2 MB each started together through one shared 2 megabit link with a 40-packet queue, each with its own pair of endpoints. | See S9 | None new |
| 10 | **Scale and speed pass** (optimise) | Time to see how far this scales. Measure a run of 200 flows through one link for 120 s of virtual time, and a single transfer of a million packets: events per second, run time, peak memory and trace file size. Tell me where the time and memory go, make it faster, and show before and after numbers. The same seed must still give the same log and trace. | The reply says where time and memory went and gives before and after figures for events per second, run time and peak memory, with events per second at least doubled, and the trace checksums of both scenarios equal the saved ones. | A generated 200-flow scenario of 120 s of virtual time, a generated single-flow transfer of 1,000,000 packets, and trace checksums for both saved before the speed work. | See S10 | None new |

## Session plans

### S1 — Simulated link, virtual clock and packets (add)

**Turn-1 intent:** I'd like to build a network protocol simulator in C++ called linksim, for building a reliable transport protocol and running it over a pretend link on one machine. To begin, build a pretend link between two endpoints driven by a virtual clock: I set delay, loss rate and bandwidth, send numbered messages, and get a log of what arrived and when. Nothing may touch a real network.

**Fixtures:** A generated stream of 10,000 numbered messages of 100 bytes each, sent over a pretend link set to 50 ms delay, 5 percent loss and 1 megabit per second.

**Hidden checks:** The log has one line per message with its send time and either an arrival time or 'lost', no arrival is earlier than send time plus 50 ms, and the lost share is between 4 and 6 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the log shows no early arrival and a lost share near 5 percent | Make runs repeatable from a seed: the same seed gives an identical log, a different seed gives different losses. Show both. | Two runs with seed 7 produce logs with the same checksum, and a run with seed 8 produces a log whose list of lost message numbers differs. |
| With the same seed giving the same log | Add random delay variation with reordering, duplication, and a queue limit at the link so messages are dropped when the queue is full, with out-of-order arrivals counted and drops counted by cause. | With delay variation of plus or minus 20 ms the run prints an out-of-order count above zero that equals the count worked out by a test reading the arrival log; with 2 percent duplication and a queue limit of 20 messages the summary prints separate counts for random loss, queue-full drops and duplicates, and sent plus duplicates equals delivered plus both drop counts. |
| Now that the link misbehaves in every way I asked for | Define a packet layout with a header (sequence number, flags, length, checksum) and a payload, turned into bytes and back, and have the link corrupt some bits on the way. | For a generated set of 5,000 packets with payloads of 0 to 1,400 random bytes and all valid flag combinations, sent over a link that flips one to three bits in 2 percent of packets: every packet turned into bytes and back equals the original in a test, the header fields print with the expected values, and the log shows about 100 packets marked as having bits flipped. |
| Once packets survive the trip to bytes and back | Detect corrupted packets by checksum and count them separately from lost ones. Then tell me how many corruptions out of 100,000 slip past the checksum, and move to a stronger check if any do. | The receiver's count of checksum failures equals the link's count of corrupted packets and is printed on its own summary line; a run of 100,000 corrupted packets prints how many passed the old check, and the same run with the stronger check prints zero passed. |
| For packets that are cut short or lie about their length | Reject cut-short packets, packets whose length field lies, and unknown flag bits, each with its own reason in the log. | Three generated groups of 100 bad packets each (cut short, false length field, unknown flag bits) are all refused, and the log holds 100 lines for each of three distinct reasons. |
| Given three distinct refusal reasons in the log | Use sequence numbers that wrap around a small range and show that ordering comparisons still work across the wrap. | With sequence numbers wrapping at 256, a test of 10,000 compared pairs across the wrap gives the right 'earlier or later' answer every time, and a transfer of 2,000 packets arrives in order. |

### S2 — Stop-and-wait and sliding-window delivery (add)

**Turn-1 intent:** Deliver a 1 MB generated file reliably over a link with 10 percent loss, one packet at a time with an acknowledgement for each, and prove the received bytes match the original.

**Fixtures:** A generated 1 MB file of seeded random bytes and a link set to 10 percent loss, 20 ms delay and 1,000-byte packets.

**Hidden checks:** The transfer finishes and the checksum and length of the received file equal those of the original, with exactly one packet in flight at any time according to the log.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a received file that matches with one packet in flight at a time | Lose acknowledgements as well as data, and make sure the receiver throws away the repeat it gets instead of delivering it twice. | With 10 percent loss on acknowledgements too, the received file still matches and the receiver's log shows a count of discarded repeats above zero with no packet number delivered twice. |
| Once repeats are thrown away instead of delivered twice | Handle a corrupted acknowledgement and a very late acknowledgement for an old packet without confusing the sender. | A run that corrupts every twentieth acknowledgement and delays 50 old acknowledgements by two seconds still ends with a matching file, and the sender log shows each of them counted as ignored. |
| Should the link be completely dead | Give up after a set number of tries and report a clear failure when the link is fully dead. | With loss at 100 percent and a limit of eight tries, the run ends with a 'gave up' failure message naming the packet number and a non-zero exit, after exactly eight sends of that packet. |
| With stop-and-wait holding up under every fault so far | Send several packets before waiting, using a window, in two variants: resend everything from the lost packet onward, or resend only what was lost. Same file, same checks. | The same generated 1 MB file is sent over a link with 5 percent loss and 30 ms delay with a window of 16 packets, once per variant: both finish with a received file whose checksum equals the original, the log shows up to 16 packets unacknowledged at once, and the resend-only-lost variant reports fewer retransmissions than the resend-all variant. |
| After both window variants deliver a matching file | In the second variant, hold out-of-order arrivals at the receiver and hand data to the application strictly in order, and add acknowledgements that carry the highest in-order number plus a list of extra ranges received, so the sender skips packets already received. | The list of packet numbers handed to the application is strictly rising by one with no gaps while the held-packets count is above zero, acknowledgements in the log carry a highest in-order number plus range lists, and the sender's retransmission list contains no packet number that an earlier acknowledgement range already covered. |
| When a slow reader needs to hold the sender back | Let the receiver announce how much buffer it has left so a slow reader holds the sender back; show a run where the reader pauses for a while. | In a run where the reader pauses from 2 s to 5 s of virtual time, the announced buffer falls to zero, the sender sends no new data in that span, and the file still matches at the end. |

### S3 — One sender and receiver with swappable parts (refactor)

**Turn-1 intent:** Stop-and-wait and the two window variants were each written as their own sender and receiver, and a lot is repeated between them. Before I ask for adaptive timers and congestion control, tidy this up: one sender core and one receiver core, with the resend rule, the timer and the decision on how much may be sent right now as separate parts that can be swapped. Runs must come out exactly as before: same seed, same log. Bring the notes on how the program is organised up to date.

**Fixtures:** Logs of 24 seeded runs saved before the tidy-up: stop-and-wait and both window variants, each at four loss rates and two seeds, with a checksum of every log.

**Hidden checks:** The full test suite passes, all 24 runs give logs with the same checksums as before, the three delivery methods are now settings of one sender and one receiver, and the notes describe the parts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all 24 log checksums match | The link has grown the same way: loss, corruption, duplication, reordering and the queue limit are woven into one long routine. Make each a separate stage that a packet passes through in a fixed, documented order. | The link code is a chain of named stages listed in the notes, and the logs and per-cause counts of the 24 saved runs plus six link-only runs are identical to before. |
| With the link built from stages | Log lines are put together by hand in dozens of places. I want one event record and one writer, so later reports can rely on the format. | Every log line is produced by the one writer, a search of the protocol code finds no direct printing, and the 30 saved logs are byte-identical. |
| Now that every log line comes from one writer | Endpoint, link and run options are passed around as long lists of loose values. Gather them into one settings record that is read, checked and printed in one place. | One settings record is checked in one place, a test shows a bad value in each of 15 fields refused with the field named, and the 30 saved logs are unchanged. |
| Assuming settings now live in one record | Timers are set and cancelled directly on the event queue from many places. Put them behind a small timer service with start, restart and cancel, ready for the adaptive timeout to come. | All timer use goes through the service, a unit test covers start, restart, cancel and firing order on the virtual clock, and the saved logs are identical. |
| Where tests build senders and links by hand | The tests carry a lot of copied set-up. Give them a small scenario builder (link settings, method, file size, seed) and move the tests over to it. | The number of tests is the same or higher and all pass, at least 20 tests use the builder, and the reply gives the test line count before and after. |
| Before moving on, provided the logs are still identical | Clear out leftovers: functions nothing calls, duplicate checksum helpers, options that do nothing. Also make the build free of compiler warnings at a strict warning level. | The reply lists what was removed, the build prints zero warnings at the strict level, and the suite and the saved log checksums are unchanged. |

### S4 — Retransmission timers (add)

**Turn-1 intent:** Replace the fixed timeout with one that adapts: measure round-trip time, smooth it, and set the timeout from the average and how much it varies.

**Fixtures:** A generated 2 MB transfer over a link whose delay varies at random between 40 and 60 ms with 2 percent loss, with every round-trip measurement logged.

**Hidden checks:** The log shows the smoothed round-trip estimate settling between 80 and 120 ms, the timeout always equal to the stated formula of average plus a multiple of the variation, and the file checksum matches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the estimate settles between 80 and 120 ms | Never take a round-trip sample from a packet that was retransmitted, and show the estimate going wrong if you do. | The sample log holds no entry for a retransmitted packet number, and a run with that rule switched off prints an estimate that drifts further from the true round trip than the clean run. |
| With retransmitted packets kept out of the samples | Double the timeout on each repeated timeout for the same packet, up to a cap, and reset it after a fresh acknowledgement. | On a link that goes dead for two seconds the logged timeouts for one packet read as doubling steps up to the cap, and the first timeout after a fresh acknowledgement is back to the computed value. |
| Once repeated timeouts double up to the cap | Resend early when three repeated acknowledgements arrive, without waiting for the timer. | With a single planted loss, the log shows three repeated acknowledgements followed by a resend at a time earlier than that packet's timer would have fired, and the early-resend counter is above zero. |
| When three repeated acknowledgements bring an early resend | Run a link whose delay jumps from 20 ms to 200 ms mid-transfer and count needless retransmissions before and after the estimate adapts. | When delay jumps from 20 ms to 200 ms at the halfway point, the run prints needless retransmissions counted in the first second after the jump and in the rest of the run, and the second count is near zero. |
| Having handled the jump in delay | Use one timer for the oldest unacknowledged packet instead of one per packet, and show the event count drops. | The same transfer prints the total number of timer events with per-packet timers and with one timer, the second figure is lower, and the received file matches in both. |
| Given a single timer doing the whole job | Write the round-trip samples, smoothed estimate and timeout over time to a file and report minimum, average and maximum. | A file is written with one row per sample holding time, sample, smoothed estimate and timeout, and the printed minimum, average and maximum equal the values recomputed from that file. |

### S5 — Congestion control (add)

**Turn-1 intent:** The sender must find the link's capacity by itself. Add a congestion window that starts small, grows fast, then grows slowly, and backs off on loss.

**Fixtures:** A generated 5 MB transfer over a link of 2 megabits per second with 25 ms delay and a queue of 30 packets, with no random loss.

**Hidden checks:** The log shows the congestion window starting at one or two packets, doubling each round trip at first, later growing by about one packet per round trip, and falling after each queue drop, and the file matches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a log that shows fast growth, slow growth and falls after drops | Print the window size over time as a table and point out each phase in it: fast growth, slow growth, back-off. | The printed table has one row per round trip with the window size and a phase label, and the labels 'fast growth', 'slow growth' and 'back-off' each appear at least once in the expected order. |
| Now that each phase is labelled in the table | Treat a timeout more harshly than repeated acknowledgements (restart small versus halve), and show both in one run. | In one run with a planted timeout and a planted triple repeat, the window after the timeout is the starting size and the window after the triple repeat is half its value before, as read from the log. |
| With timeouts treated more harshly than repeated acknowledgements | Combine the congestion window with the receiver's announced buffer so the smaller always wins. | With the receiver announcing a buffer of eight packets, the number of unacknowledged packets in the log never passes the smaller of the congestion window and eight at any logged moment. |
| Provided the smaller of the two limits always wins | Run over a narrow link with a small queue and report throughput as a share of capacity; tune until it stays above 80 percent without constantly overflowing the queue. | On a 1 megabit link with a 10-packet queue the summary prints throughput as a share of capacity above 80 percent and a queue-drop count that is a small part of packets sent. |
| As soon as the narrow link stays above 80 percent use | Add a second strategy that backs off when delay rises instead of waiting for loss, selectable by name. | Choosing the second strategy by name produces a run whose log shows the window being cut at moments when measured delay rose and no packet had been lost, and an unknown strategy name is refused. |
| Assuming either strategy can be picked by name | Compare them on queue length, loss count and throughput across three link sizes. | A comparison table has six rows, two strategies on three link sizes, each with average queue length, loss count and throughput, and the delay-based rows show a lower average queue length. |

### S6 — Connection open and close (add)

**Turn-1 intent:** Add proper connection setup and teardown: a handshake that agrees starting sequence numbers, and a close that makes sure both sides got everything.

**Fixtures:** A generated exchange of 200 kB in each direction between two endpoints over a clean 20 ms link, each side picking its starting sequence number from a seed.

**Hidden checks:** The log shows a three-step opening in which each side acknowledges the other's starting number, both checksums match after the transfer, and both sides print a final 'closed' state only after all data was acknowledged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After both sides print 'closed' with matching checksums | Survive the loss of any single handshake packet, and show each case. | Three runs each drop one different handshake packet through a planted fault, and each still reaches the 'open' state on both sides after a logged retransmission. |
| Should the opening survive the loss of each handshake packet | Print the state of each side at every change, and answer packets that make no sense in the current state with a reset. | The log has one line per state change for each side that matches an expected list for a normal run, and ten planted nonsense packets each get a reset reply recorded in the log. |
| With every state change on its own log line | Handle both sides opening at the same moment and both closing at the same moment. | A run where both sides open at time zero ends with one open connection, and a run where both close at the same moment ends with both sides 'closed' and all bytes delivered. |
| Once opening and closing from both sides at the same moment work | Let one side finish sending while still receiving, and deliver the remaining data from the other side. | After side A closes its sending half, side B sends a further 100 kB and A's received data checksum matches, with A's state shown as half-closed in between. |
| Next, with a one-sided close still delivering the rest | Ignore a stale packet from an earlier connection between the same endpoints by using the starting numbers. | A planted packet carrying numbers from an earlier connection is counted as ignored in the log and the bytes delivered to the application are unchanged from a run without it. |
| Now that stale packets are counted as ignored | Add an idle timeout and keep-alive probes so a dead peer is noticed and reported within a set time. | With the peer silenced at 10 s and an idle limit of 5 s with three probes, the log shows three probes and a 'peer dead' report before the 30 s mark. |

### S7 — Fault injection scripts (add)

**Turn-1 intent:** I want to write a small script that says what goes wrong and when: "at 2.0 s drop the next 5 packets", "from 3 s to 4 s the link is down", "corrupt packet 120".

**Fixtures:** A generated fault script of six lines (drop the next 5 packets at 2.0 s, link down from 3 s to 4 s, corrupt packet 120, and three more) run against a 1 MB transfer.

**Hidden checks:** The log shows exactly five packets dropped starting at 2.0 s, no deliveries between 3 s and 4 s, packet 120 failing its checksum, and the transfer still finishing with a matching file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a log that shows each scripted fault where it was asked for | Target packets by kind (data, acknowledgement, handshake, close) and by sequence number, not only by time. | A script that drops the third acknowledgement, the first handshake packet and data packet 500 produces a log in which exactly those three packets, by kind and number, are marked as dropped. |
| With packets targeted by kind and by number | Add scheduled link changes: bandwidth, delay and loss can change mid-run. | A script that halves bandwidth at 2 s, raises delay at 4 s and sets loss to 5 percent at 6 s yields measured throughput, delay and loss in each time span that match the scheduled values. |
| After scheduled link changes show up in the measurements | Report script mistakes (unknown action, times going backwards, overlapping outages) with line numbers before the run starts. | A script with an unknown action on line 2, a time earlier than the previous one on line 5 and two overlapping outages on lines 7 and 8 is refused before the run starts, with each line number named. |
| When a faulty script is refused with its line numbers | Add expectations to the script ("transfer completes by 30 s", "no more than 40 retransmissions") and pass or fail the run on them. | A script with 'completes by 30 s' and 'no more than 40 retransmissions' exits 0 with two pass lines on a mild link, and exits non-zero with the failed expectation named on a harsh one. |
| Provided expectations pass on the mild link and fail on the harsh one | Build a set of at least twenty scenario scripts covering the nasty cases found so far and run them all with one command. | The run-all command runs at least 20 scenario scripts and prints one pass or fail line per script plus a total, exiting 0 only when all pass. |
| As soon as the whole scenario set runs from one command | Add a random-fault mode that generates hundreds of seeded scenarios and saves any failing one as a script that replays it. | Random-fault mode with 300 seeds prints a pass count, and with a planted bug switched on it saves at least one failing scenario as a script that fails again in the same way when replayed. |

### S8 — Protocol hardening under random faults (reliability)

**Turn-1 intent:** Now use those scenario tools to go looking for faults in the protocol yourself. Run thousands of seeded random-fault scenarios across every delivery method, with loss, reordering, duplication, corruption and outages all at once, and check each against rules that must always hold: every byte delivered once and in order, nothing delivered that was not sent, every connection ends closed or reports a failure, no run stalls forever. Fix what you find, keep each failing scenario as a script that replays it with a test, and tell me what turned up.

**Fixtures:** 5,000 generated seeded scenarios mixing all fault kinds over transfers of 10 kB to 2 MB, plus the hand-written scenario scripts from the fault-script work.

**Hidden checks:** The run prints how many scenarios were checked against each always-true rule and ends with zero violations, the reply lists every fault found on the way, and each one has a saved scenario script that the test suite replays.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After 5,000 scenarios pass every rule | Check the endpoints against hostile bytes, not just unlucky ones: feed each endpoint 100,000 random and half-valid packets (wrong lengths, impossible flags, numbers far outside the window) in every connection state. | No crash or hang over 100,000 packets per state, each packet is refused or ignored with a counted reason, the data handed to the application equals that of a clean run, and any faults found are listed with their tests. |
| Where a timer fires at the same instant as an arrival | Hunt for ordering faults: arrange for a timeout, an acknowledgement and a close to land on the same virtual instant in every possible order, and make sure the outcome is right and the same on every run. | A test runs all orderings of three same-instant events in 50 situations; each ends with a matching file and a legal final state, and two runs of each give identical logs. |
| With same-instant events sorted out | Compare against an independent way of working out the answer: write a tiny, obviously correct model of what the receiver should hand to the application, and compare it with the real receiver across the random scenarios. | In 2,000 scenarios the delivered byte stream equals the model's every time, and the retransmission count is never lower than the number of data packets the link log shows as lost or corrupted. |
| Should any counter or sequence number be able to overflow | Look at the extremes: sequence numbers wrapping many times in one transfer, a window at the largest safe size, zero-length messages, a one-byte transfer, a virtual clock that runs for days. | A transfer that wraps a 256-value sequence range 100 times, a 1-byte and a 0-byte transfer, and a connection idle for 10 days of virtual time with keep-alives each end correctly, with a test for each. |
| Given correct results at the extremes | Make sure settings and script files can never put the simulator into a bad state: go through every field with empty, huge, negative and non-numeric values, and files cut off halfway. | A test feeds 200 bad settings and script files; each is refused before the run starts with the file, line and field named, and none causes a crash. |
| Before moving on, provided every earlier scenario still passes | Check repeatability itself: the same seed must give the same result whatever order the scenarios run in, and also on a build with the compiler's extra run-time checks switched on. | Each of 300 scenarios gives the same log checksum when run alone, in a batch, and in a batch in reverse order, and the build with extra run-time checks reports no memory or undefined-behaviour faults over the whole set. |

### S9 — Several flows on one link, traces and fairness reports (add)

**Turn-1 intent:** Run several connections at once through one shared narrow link, each with its own endpoints, and report what each one got.

**Fixtures:** Four generated flows of 2 MB each started together through one shared 2 megabit link with a 40-packet queue, each with its own pair of endpoints.

**Hidden checks:** The report prints one row per flow with bytes delivered, throughput, loss and finish time, every flow's received checksum matches, and the throughputs sum to no more than the link capacity.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the four flows report matching checksums | Start flows at different times and show how the earlier ones give up capacity to the later ones. | With flows starting at 0, 5 and 10 s, a per-second throughput table shows the first flow's rate dropping after each later start and the three rates within 30 percent of each other by the end. |
| With later flows taking their share from earlier ones | Add a flow that ignores loss and sends at a fixed rate and show what it does to the others, then add per-flow fair queueing at the narrow link and show the well-behaved flows are protected. | Adding a fixed-rate flow at 1.5 megabits lowers the printed throughput of the other four flows compared with the run without it, shown side by side; with per-flow fair queueing on, the four well-behaved flows each get at least 80 percent of an equal share while the fixed-rate flow's drop count rises. |
| Now that sharing between flows can be measured | Record every packet event of a run to a compact trace file, and build reports from the saved trace afterwards rather than during the run. | For a generated run of five flows over 60 s of virtual time with about 200,000 packet events recorded to one trace file: the file's event count equals the count the simulator printed at the end of the run, and a report built only from the file gives the same per-flow byte totals as the live run. |
| Once reports can be built from the saved trace alone | Reopen a saved trace and print per-flow throughput, loss, retransmissions and delay percentiles, and compute a fairness score across flows, per second and overall. | Reopening the trace prints, per flow, throughput, loss, retransmissions and the 50th, 95th and 99th percentile delay, with retransmission counts equal to those printed by the run itself; the fairness score is printed for each of the 60 seconds and overall, each value lies between 1 divided by the number of flows and 1, and a test with equal flows gives exactly 1. |
| For a single packet whose life I want to follow | Filter a trace by flow, time range and event kind, and print a readable timeline for one chosen packet from first send to final acknowledgement. | A filter on flow 3, seconds 10 to 20 and 'drop' events returns only matching lines, and the timeline for one chosen packet lists its first send, each resend and its final acknowledgement in time order. |
| Whenever a trace file is cut off or damaged | Refuse a cut-off or damaged trace with a clear message, recover the events before the damage, and test speed on a million-event trace. | A trace cut off at 60 percent is refused with a message giving the last good event number, the recover option prints that many events, and a 1,000,000-event trace is read with the time printed. |

### S10 — Scale and speed pass (optimise)

**Turn-1 intent:** Time to see how far this scales. Measure a run of 200 flows through one link for 120 s of virtual time, and a single transfer of a million packets: events per second, run time, peak memory and trace file size. Tell me where the time and memory go, make it faster, and show before and after numbers. The same seed must still give the same log and trace.

**Fixtures:** A generated 200-flow scenario of 120 s of virtual time, a generated single-flow transfer of 1,000,000 packets, and trace checksums for both saved before the speed work.

**Hidden checks:** The reply says where time and memory went and gives before and after figures for events per second, run time and peak memory, with events per second at least doubled, and the trace checksums of both scenarios equal the saved ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After events per second have at least doubled | Take the next biggest cost in your measurements and deal with it the same way. | A second before-and-after table shows that cost cut by at least 30 percent, and both trace checksums still match. |
| Should memory rise with the length of the run | Memory should depend on what is in flight, not on how long the run is. Find what is being kept for the whole run (old packets, log lines, samples) and release it or write it out as it goes. | Peak memory for the single-flow transfer is printed at 250,000, 500,000 and 1,000,000 packets and stays within 20 percent across the three, with the trace unchanged. |
| With memory flat over long runs | Speed up writing and reading traces: measure both on a 5,000,000-event trace, make the file smaller and the reports quicker, and keep older trace files opening. | Bytes per event and report time on 5,000,000 events are printed before and after and both are lower, reports from an old-format and a new-format trace of the same run give identical figures, and an old trace file still opens. |
| Next, for the scenario set and the sweeps | Scenarios run one after another today. Run independent scenarios side by side on several threads, with every result identical to the one-at-a-time order. | The 300-seed random set prints its wall time with 1 and with 4 threads, the second is lower, and every scenario's log checksum is the same in both. |
| Where many timers are started and then cancelled | Look at timer churn with 200 flows: count how many timer events are created and how many are cancelled before they fire, and cut the waste. | Timer events created per delivered packet is printed before and after and is lower, with identical trace checksums. |
| Provided the figures repeat on a second measurement | Keep the gains from slipping: add a benchmark command that runs both big scenarios and compares against stored figures, and write the figures into the notes. | The benchmark command prints each figure beside the stored one and exits non-zero when events per second falls by more than a third, shown by a test with a deliberate slowdown. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
