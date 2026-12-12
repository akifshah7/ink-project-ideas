# network-protocol-simulator — Network protocol simulator

## Persona

Networking student who runs each feature on realistic lossy-link scenarios and reports the numbers that came out.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I am a networking student and I want to learn how reliable delivery really works by building a transport protocol myself and running it over a pretend link on my own machine, with no real network involved. The hard part is that everything interacts: loss, reordering, duplication and delay all happen at once, timers fire at awkward moments, and a result is only trustworthy if the same seed gives the same run every time. The product needs a simulated link with a virtual clock, packets with checksums, stop-and-wait and sliding-window delivery, adaptive retransmission timers, congestion control, connection setup and teardown, scripted faults, several flows sharing one link, and a trace recorder with fairness reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Simulated link and virtual clock** (add) | Build a pretend link between two endpoints driven by a virtual clock: I set delay, loss rate and bandwidth, send numbered messages, and get a log of what arrived and when. Nothing may touch a real network. | The log has one line per message with its send time and either an arrival time or 'lost', no arrival is earlier than send time plus 50 ms, and the lost share is between 4 and 6 percent. | A generated stream of 10,000 numbered messages of 100 bytes each, sent over a pretend link set to 50 ms delay, 5 percent loss and 1 megabit per second. | See S1 | None new |
| 2 | **Packets and checksums** (add) | Define a packet layout with a header (sequence number, flags, length, checksum) and a payload, turned into bytes and back, and have the link corrupt some bits on the way. | Every packet turned into bytes and back equals the original in a test, the header fields print with the expected values, and the log shows about 100 packets marked as having bits flipped. | A generated set of 5,000 packets with payloads of 0 to 1,400 random bytes and all valid flag combinations, sent over a link that flips one to three bits in 2 percent of packets. | See S2 | None new |
| 3 | **Stop-and-wait delivery** (add) | Deliver a 1 MB generated file reliably over a link with 10 percent loss, one packet at a time with an acknowledgement for each, and prove the received bytes match the original. | The transfer finishes and the checksum and length of the received file equal those of the original, with exactly one packet in flight at any time according to the log. | A generated 1 MB file of seeded random bytes and a link set to 10 percent loss, 20 ms delay and 1,000-byte packets. | See S3 | None new |
| 4 | **Sliding window** (add) | Send several packets before waiting, using a window, in two variants: resend everything from the lost packet onward, or resend only what was lost. Same file, same checks. | Both variants finish with a received file whose checksum equals the original, the log shows up to 16 packets unacknowledged at once, and the resend-only-lost variant reports fewer retransmissions than the resend-all variant. | The same generated 1 MB file sent over a link with 5 percent loss and 30 ms delay, with a window of 16 packets, once for each of the two resend variants. | See S4 | None new |
| 5 | **Retransmission timers** (add) | Replace the fixed timeout with one that adapts: measure round-trip time, smooth it, and set the timeout from the average and how much it varies. | The log shows the smoothed round-trip estimate settling between 80 and 120 ms, the timeout always equal to the stated formula of average plus a multiple of the variation, and the file checksum matches. | A generated 2 MB transfer over a link whose delay varies at random between 40 and 60 ms with 2 percent loss, with every round-trip measurement logged. | See S5 | None new |
| 6 | **Congestion control** (add) | The sender must find the link's capacity by itself. Add a congestion window that starts small, grows fast, then grows slowly, and backs off on loss. | The log shows the congestion window starting at one or two packets, doubling each round trip at first, later growing by about one packet per round trip, and falling after each queue drop, and the file matches. | A generated 5 MB transfer over a link of 2 megabits per second with 25 ms delay and a queue of 30 packets, with no random loss. | See S6 | None new |
| 7 | **Connection open and close** (add) | Add proper connection setup and teardown: a handshake that agrees starting sequence numbers, and a close that makes sure both sides got everything. | The log shows a three-step opening in which each side acknowledges the other's starting number, both checksums match after the transfer, and both sides print a final 'closed' state only after all data was acknowledged. | A generated exchange of 200 kB in each direction between two endpoints over a clean 20 ms link, each side picking its starting sequence number from a seed. | See S7 | None new |
| 8 | **Fault injection scripts** (add) | I want to write a small script that says what goes wrong and when: "at 2.0 s drop the next 5 packets", "from 3 s to 4 s the link is down", "corrupt packet 120". | The log shows exactly five packets dropped starting at 2.0 s, no deliveries between 3 s and 4 s, packet 120 failing its checksum, and the transfer still finishing with a matching file. | A generated fault script of six lines (drop the next 5 packets at 2.0 s, link down from 3 s to 4 s, corrupt packet 120, and three more) run against a 1 MB transfer. | See S8 | None new |
| 9 | **Several flows sharing a link** (add) | Run several connections at once through one shared narrow link, each with its own endpoints, and report what each one got. | The report prints one row per flow with bytes delivered, throughput, loss and finish time, every flow's received checksum matches, and the throughputs sum to no more than the link capacity. | Four generated flows of 2 MB each started together through one shared 2 megabit link with a 40-packet queue, each with its own pair of endpoints. | See S9 | None new |
| 10 | **Trace recorder and fairness reports** (add) | Record every packet event of a run to a compact trace file, and build reports from the saved trace afterwards rather than during the run. | The trace file exists and its event count equals the count the simulator printed at the end of the run, and a report built only from the file gives the same per-flow byte totals as the live run. | A generated run of five flows for 60 s of virtual time producing about 200,000 packet events, recorded to one trace file. | See S10 | None new |

## Session plans

### S1 — Simulated link and virtual clock (add)

**Turn-1 intent:** Build a pretend link between two endpoints driven by a virtual clock: I set delay, loss rate and bandwidth, send numbered messages, and get a log of what arrived and when. Nothing may touch a real network.

**Fixtures:** A generated stream of 10,000 numbered messages of 100 bytes each, sent over a pretend link set to 50 ms delay, 5 percent loss and 1 megabit per second.

**Hidden checks:** The log has one line per message with its send time and either an arrival time or 'lost', no arrival is earlier than send time plus 50 ms, and the lost share is between 4 and 6 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make runs repeatable from a seed: the same seed gives an identical log, a different seed gives different losses. Show both. | Two runs with seed 7 produce logs with the same checksum, and a run with seed 8 produces a log whose list of lost message numbers differs. |
| If runs repeat exactly | Add random delay variation and reordering, and report how many messages arrived out of order. | With delay variation of plus or minus 20 ms the run prints an out-of-order count above zero that equals the count worked out by a test reading the arrival log, and the count is zero with variation off. |
| Once reordering is counted | Add duplication, and a queue limit at the link so messages are dropped when the queue is full, with drops counted by cause. | With 2 percent duplication and a queue limit of 20 messages the summary prints separate counts for random loss, queue-full drops and duplicates, and sent plus duplicates equals delivered plus both drop counts. |
| If queue drops are counted | Give each direction its own settings so the return path can differ from the forward path. | With 10 ms forward delay and 80 ms return delay, the measured delay of 1,000 messages in each direction is at least 10 ms one way and at least 80 ms the other. |
| Once directions differ | Read link settings from a file, and reject bad values (negative delay, loss above 100 percent) with the line number. | A valid settings file loads and the printed settings equal its values, while a file with a negative delay on line 3 and loss of 140 percent on line 5 is rejected naming both line numbers. |
| If settings files load | Push a million messages through and report how many events per second the clock handles; speed up the event queue if it is slow. | A run of 1,000,000 messages finishes and prints an events-per-second figure, with before and after figures shown if the event queue was changed. |

### S2 — Packets and checksums (add)

**Turn-1 intent:** Define a packet layout with a header (sequence number, flags, length, checksum) and a payload, turned into bytes and back, and have the link corrupt some bits on the way.

**Fixtures:** A generated set of 5,000 packets with payloads of 0 to 1,400 random bytes and all valid flag combinations, sent over a link that flips one to three bits in 2 percent of packets.

**Hidden checks:** Every packet turned into bytes and back equals the original in a test, the header fields print with the expected values, and the log shows about 100 packets marked as having bits flipped.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Detect corrupted packets by checksum and count them separately from lost ones. | The receiver's count of checksum failures equals the link's count of corrupted packets, and that count is printed on a different summary line from the lost-packet count. |
| If corrupted packets are caught | Tell me how many corruptions out of 100,000 slip past the checksum, and move to a stronger check if any do. | A run of 100,000 corrupted packets prints how many passed the old check, and the same run with the stronger check prints zero passed. |
| Once the stronger check is in | Reject cut-short packets, packets whose length field lies, and unknown flag bits, each with its own reason in the log. | Three generated groups of 100 bad packets each (cut short, false length field, unknown flag bits) are all refused, and the log holds 100 lines for each of three distinct reasons. |
| If malformed packets are refused | Print any packet as a readable one-line summary and as a byte dump. | The one-line summary of a known packet matches an expected text with its sequence number, flags and length, and the byte dump turned back into bytes equals the packet. |
| Once packets print | Split a large message into packets of a maximum size and put it back together at the far end, including when pieces arrive out of order. | A 1 MB generated message split at a maximum of 1,200 bytes is put back together with the same checksum as the original, both with pieces in order and with them shuffled by a seed. |
| If reassembly works | Use sequence numbers that wrap around a small range and show that ordering comparisons still work across the wrap. | With sequence numbers wrapping at 256, a test of 10,000 compared pairs across the wrap gives the right 'earlier or later' answer every time, and a transfer of 2,000 packets arrives in order. |

### S3 — Stop-and-wait delivery (add)

**Turn-1 intent:** Deliver a 1 MB generated file reliably over a link with 10 percent loss, one packet at a time with an acknowledgement for each, and prove the received bytes match the original.

**Fixtures:** A generated 1 MB file of seeded random bytes and a link set to 10 percent loss, 20 ms delay and 1,000-byte packets.

**Hidden checks:** The transfer finishes and the checksum and length of the received file equal those of the original, with exactly one packet in flight at any time according to the log.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report useful throughput, number of retransmissions and total virtual time. | The summary prints useful throughput, retransmission count and total virtual time, and throughput equals file size divided by the printed total time. |
| If the file matches | Lose acknowledgements as well as data, and make sure the receiver throws away the repeat it gets instead of delivering it twice. | With 10 percent loss on acknowledgements too, the received file still matches and the receiver's log shows a count of discarded repeats above zero with no packet number delivered twice. |
| Once repeats are dropped | Handle a corrupted acknowledgement and a very late acknowledgement for an old packet without confusing the sender. | A run that corrupts every twentieth acknowledgement and delays 50 old acknowledgements by two seconds still ends with a matching file, and the sender log shows each of them counted as ignored. |
| If late acknowledgements are ignored correctly | Give up after a set number of tries and report a clear failure when the link is fully dead. | With loss at 100 percent and a limit of eight tries, the run ends with a 'gave up' failure message naming the packet number and a non-zero exit, after exactly eight sends of that packet. |
| Once giving up works | Sweep loss from 0 to 50 percent and delay from 1 to 200 ms and write a table of throughput for each combination. | The sweep writes a table file with one row per combination of six loss rates and five delays, 30 rows in all, each with a throughput value above zero. |
| If the table is written | Compare measured throughput with what simple arithmetic predicts and explain any gap larger than 10 percent. | For each of the 30 table rows the report prints measured and predicted throughput and their percent gap, with a written reason beside every row where the gap is over 10 percent. |

### S4 — Sliding window (add)

**Turn-1 intent:** Send several packets before waiting, using a window, in two variants: resend everything from the lost packet onward, or resend only what was lost. Same file, same checks.

**Fixtures:** The same generated 1 MB file sent over a link with 5 percent loss and 30 ms delay, with a window of 16 packets, once for each of the two resend variants.

**Hidden checks:** Both variants finish with a received file whose checksum equals the original, the log shows up to 16 packets unacknowledged at once, and the resend-only-lost variant reports fewer retransmissions than the resend-all variant.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | In the second variant, hold out-of-order arrivals at the receiver and hand data to the application strictly in order. | The receiver log shows a held-packets count above zero during the run, and the list of packet numbers handed to the application is strictly rising by one with no gaps. |
| If in-order delivery holds | Add acknowledgements that carry the highest in-order number plus a list of extra ranges received, and show the sender skipping packets already received. | Acknowledgements in the log carry a highest in-order number plus range lists, and the sender's retransmission list contains no packet number that an earlier acknowledgement range already covered. |
| Once ranges are used | Let the receiver announce how much buffer it has left so a slow reader holds the sender back; show a run where the reader pauses for a while. | In a run where the reader pauses from 2 s to 5 s of virtual time, the announced buffer falls to zero, the sender sends no new data in that span, and the file still matches at the end. |
| If a paused reader stalls the sender safely | Make the sender probe and resume when the buffer reopens, even if the reopening notice is lost. | With the buffer-reopened notice dropped by the link, the sender log shows probe packets during the stall and data flowing again within a few probe intervals, and the transfer completes. |
| Once resume works | Check the window size against the sequence-number range and refuse settings that would let old and new packets be confused. | A window of 200 with a sequence range of 256 is refused with a message giving the largest safe window for each variant, and a window of 100 is accepted. |
| If bad settings are refused | Compare both variants and stop-and-wait across window sizes 1 to 64 at three loss rates in one table. | One table file holds throughput for stop-and-wait and both variants at window sizes 1, 2, 4, 8, 16, 32 and 64 and three loss rates, and at window 1 the three methods are within a few percent of each other. |

### S5 — Retransmission timers (add)

**Turn-1 intent:** Replace the fixed timeout with one that adapts: measure round-trip time, smooth it, and set the timeout from the average and how much it varies.

**Fixtures:** A generated 2 MB transfer over a link whose delay varies at random between 40 and 60 ms with 2 percent loss, with every round-trip measurement logged.

**Hidden checks:** The log shows the smoothed round-trip estimate settling between 80 and 120 ms, the timeout always equal to the stated formula of average plus a multiple of the variation, and the file checksum matches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Never take a round-trip sample from a packet that was retransmitted, and show the estimate going wrong if you do. | The sample log holds no entry for a retransmitted packet number, and a run with that rule switched off prints an estimate that drifts further from the true round trip than the clean run. |
| If samples are clean | Double the timeout on each repeated timeout for the same packet, up to a cap, and reset it after a fresh acknowledgement. | On a link that goes dead for two seconds the logged timeouts for one packet read as doubling steps up to the cap, and the first timeout after a fresh acknowledgement is back to the computed value. |
| Once backoff works | Resend early when three repeated acknowledgements arrive, without waiting for the timer. | With a single planted loss, the log shows three repeated acknowledgements followed by a resend at a time earlier than that packet's timer would have fired, and the early-resend counter is above zero. |
| If early resend triggers | Run a link whose delay jumps from 20 ms to 200 ms mid-transfer and count needless retransmissions before and after the estimate adapts. | When delay jumps from 20 ms to 200 ms at the halfway point, the run prints needless retransmissions counted in the first second after the jump and in the rest of the run, and the second count is near zero. |
| Once the delay jump is handled | Use one timer for the oldest unacknowledged packet instead of one per packet, and show the event count drops. | The same transfer prints the total number of timer events with per-packet timers and with one timer, the second figure is lower, and the received file matches in both. |
| If the single timer works | Write the round-trip samples, smoothed estimate and timeout over time to a file and report minimum, average and maximum. | A file is written with one row per sample holding time, sample, smoothed estimate and timeout, and the printed minimum, average and maximum equal the values recomputed from that file. |

### S6 — Congestion control (add)

**Turn-1 intent:** The sender must find the link's capacity by itself. Add a congestion window that starts small, grows fast, then grows slowly, and backs off on loss.

**Fixtures:** A generated 5 MB transfer over a link of 2 megabits per second with 25 ms delay and a queue of 30 packets, with no random loss.

**Hidden checks:** The log shows the congestion window starting at one or two packets, doubling each round trip at first, later growing by about one packet per round trip, and falling after each queue drop, and the file matches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the window size over time as a table and point out each phase in it: fast growth, slow growth, back-off. | The printed table has one row per round trip with the window size and a phase label, and the labels 'fast growth', 'slow growth' and 'back-off' each appear at least once in the expected order. |
| If the phases show | Treat a timeout more harshly than repeated acknowledgements (restart small versus halve), and show both in one run. | In one run with a planted timeout and a planted triple repeat, the window after the timeout is the starting size and the window after the triple repeat is half its value before, as read from the log. |
| Once both reactions show | Combine the congestion window with the receiver's announced buffer so the smaller always wins. | With the receiver announcing a buffer of eight packets, the number of unacknowledged packets in the log never passes the smaller of the congestion window and eight at any logged moment. |
| If the smaller wins | Run over a narrow link with a small queue and report throughput as a share of capacity; tune until it stays above 80 percent without constantly overflowing the queue. | On a 1 megabit link with a 10-packet queue the summary prints throughput as a share of capacity above 80 percent and a queue-drop count that is a small part of packets sent. |
| Once the link is well used | Add a second strategy that backs off when delay rises instead of waiting for loss, selectable by name. | Choosing the second strategy by name produces a run whose log shows the window being cut at moments when measured delay rose and no packet had been lost, and an unknown strategy name is refused. |
| If both strategies are selectable | Compare them on queue length, loss count and throughput across three link sizes. | A comparison table has six rows, two strategies on three link sizes, each with average queue length, loss count and throughput, and the delay-based rows show a lower average queue length. |

### S7 — Connection open and close (add)

**Turn-1 intent:** Add proper connection setup and teardown: a handshake that agrees starting sequence numbers, and a close that makes sure both sides got everything.

**Fixtures:** A generated exchange of 200 kB in each direction between two endpoints over a clean 20 ms link, each side picking its starting sequence number from a seed.

**Hidden checks:** The log shows a three-step opening in which each side acknowledges the other's starting number, both checksums match after the transfer, and both sides print a final 'closed' state only after all data was acknowledged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Survive the loss of any single handshake packet, and show each case. | Three runs each drop one different handshake packet through a planted fault, and each still reaches the 'open' state on both sides after a logged retransmission. |
| If handshake loss is handled | Print the state of each side at every change, and answer packets that make no sense in the current state with a reset. | The log has one line per state change for each side that matches an expected list for a normal run, and ten planted nonsense packets each get a reset reply recorded in the log. |
| Once states print | Handle both sides opening at the same moment and both closing at the same moment. | A run where both sides open at time zero ends with one open connection, and a run where both close at the same moment ends with both sides 'closed' and all bytes delivered. |
| If the simultaneous cases work | Let one side finish sending while still receiving, and deliver the remaining data from the other side. | After side A closes its sending half, side B sends a further 100 kB and A's received data checksum matches, with A's state shown as half-closed in between. |
| Once one-sided close works | Ignore a stale packet from an earlier connection between the same endpoints by using the starting numbers. | A planted packet carrying numbers from an earlier connection is counted as ignored in the log and the bytes delivered to the application are unchanged from a run without it. |
| If stale packets are ignored | Add an idle timeout and keep-alive probes so a dead peer is noticed and reported within a set time. | With the peer silenced at 10 s and an idle limit of 5 s with three probes, the log shows three probes and a 'peer dead' report before the 30 s mark. |

### S8 — Fault injection scripts (add)

**Turn-1 intent:** I want to write a small script that says what goes wrong and when: "at 2.0 s drop the next 5 packets", "from 3 s to 4 s the link is down", "corrupt packet 120".

**Fixtures:** A generated fault script of six lines (drop the next 5 packets at 2.0 s, link down from 3 s to 4 s, corrupt packet 120, and three more) run against a 1 MB transfer.

**Hidden checks:** The log shows exactly five packets dropped starting at 2.0 s, no deliveries between 3 s and 4 s, packet 120 failing its checksum, and the transfer still finishing with a matching file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Target packets by kind (data, acknowledgement, handshake, close) and by sequence number, not only by time. | A script that drops the third acknowledgement, the first handshake packet and data packet 500 produces a log in which exactly those three packets, by kind and number, are marked as dropped. |
| If targeting works | Add scheduled link changes: bandwidth, delay and loss can change mid-run. | A script that halves bandwidth at 2 s, raises delay at 4 s and sets loss to 5 percent at 6 s yields measured throughput, delay and loss in each time span that match the scheduled values. |
| Once link changes apply | Report script mistakes (unknown action, times going backwards, overlapping outages) with line numbers before the run starts. | A script with an unknown action on line 2, a time earlier than the previous one on line 5 and two overlapping outages on lines 7 and 8 is refused before the run starts, with each line number named. |
| If bad scripts are explained | Add expectations to the script ("transfer completes by 30 s", "no more than 40 retransmissions") and pass or fail the run on them. | A script with 'completes by 30 s' and 'no more than 40 retransmissions' exits 0 with two pass lines on a mild link, and exits non-zero with the failed expectation named on a harsh one. |
| Once expectations are checked | Build a set of at least twenty scenario scripts covering the nasty cases found so far and run them all with one command. | The run-all command runs at least 20 scenario scripts and prints one pass or fail line per script plus a total, exiting 0 only when all pass. |
| If the set runs | Add a random-fault mode that generates hundreds of seeded scenarios and saves any failing one as a script that replays it. | Random-fault mode with 300 seeds prints a pass count, and with a planted bug switched on it saves at least one failing scenario as a script that fails again in the same way when replayed. |

### S9 — Several flows sharing a link (add)

**Turn-1 intent:** Run several connections at once through one shared narrow link, each with its own endpoints, and report what each one got.

**Fixtures:** Four generated flows of 2 MB each started together through one shared 2 megabit link with a 40-packet queue, each with its own pair of endpoints.

**Hidden checks:** The report prints one row per flow with bytes delivered, throughput, loss and finish time, every flow's received checksum matches, and the throughputs sum to no more than the link capacity.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Start flows at different times and show how the earlier ones give up capacity to the later ones. | With flows starting at 0, 5 and 10 s, a per-second throughput table shows the first flow's rate dropping after each later start and the three rates within 30 percent of each other by the end. |
| If flows adapt | Mix flows with short and long round-trip delays and measure how unevenly they share. | With two flows at 10 ms and two at 100 ms round trip, the report prints each flow's share of the link and the ratio between the short-delay and long-delay groups. |
| Once uneven sharing is measured | Add a choice of queue behaviour at the narrow link: drop new arrivals when full, or drop early at random as the queue fills. | Both queue choices can be picked by name, the log shows early random drops happening before the queue is full only in the second choice, and the average queue length it prints is lower. |
| If the queue choice works | Add a flow that ignores loss and sends at a fixed rate, and show what it does to the others. | Adding a fixed-rate flow at 1.5 megabits lowers the printed throughput of the other four flows compared with the run without it, and the report shows both sets of figures side by side. |
| Once the greedy flow is shown | Add per-flow fair queueing at the narrow link and show the well-behaved flows are protected. | With per-flow fair queueing on, the four well-behaved flows each get at least 80 percent of an equal share while the fixed-rate flow's drop count rises, as shown in the report. |
| If fair queueing protects them | Run 200 flows at once and report run time and memory; fix whatever does not scale. | A run of 200 flows finishes and prints run time and peak memory, with before and after figures for anything changed to make it scale. |

### S10 — Trace recorder and fairness reports (add)

**Turn-1 intent:** Record every packet event of a run to a compact trace file, and build reports from the saved trace afterwards rather than during the run.

**Fixtures:** A generated run of five flows for 60 s of virtual time producing about 200,000 packet events, recorded to one trace file.

**Hidden checks:** The trace file exists and its event count equals the count the simulator printed at the end of the run, and a report built only from the file gives the same per-flow byte totals as the live run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Reopen a saved trace and print per-flow throughput, loss, retransmissions and delay percentiles. | Reopening the saved trace prints, per flow, throughput, loss, retransmissions and the 50th, 95th and 99th percentile delay, and the retransmission counts equal those printed by the run itself. |
| If the trace reopens | Compute a fairness score across flows, per second and overall. | The fairness score is printed for each of the 60 seconds and overall, each value lies between 1 divided by the number of flows and 1, and a test with equal flows gives exactly 1. |
| Once fairness is computed | Filter a trace by flow, time range and event kind, and print a readable timeline for one chosen packet from first send to final acknowledgement. | A filter on flow 3, seconds 10 to 20 and 'drop' events returns only matching lines, and the timeline for one chosen packet lists its first send, each resend and its final acknowledgement in time order. |
| If the timeline prints | Compare two traces of the same scenario and list the first point where they differ. | Comparing two traces from the same seed prints 'identical', and comparing against a trace from a run with one planted extra drop prints the event number and time of the first difference. |
| Once traces compare | Write time-series tables (window, queue length, throughput per flow) to comma-separated files with a summary of each column. | Three comma-separated files are written for window, queue length and per-flow throughput, and the printed minimum, average and maximum of each column equal values recomputed from the files. |
| If the tables are written | Refuse a cut-off or damaged trace with a clear message, recover the events before the damage, and test speed on a million-event trace. | A trace cut off at 60 percent is refused with a message giving the last good event number, the recover option prints that many events, and a 1,000,000-event trace is read with the time printed. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
