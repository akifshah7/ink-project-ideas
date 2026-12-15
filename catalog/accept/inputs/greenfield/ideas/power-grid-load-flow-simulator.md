# power-grid-load-flow-simulator — Power grid load-flow simulator

## Persona

Grid planning engineer who asks for each feature to be shown on realistic invented networks and on the published test cases, and goes by the flows and voltages in the written output.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The folder starts as a CMake C++ executable called `gridflow` with one CTest smoke test; the smoke check solves a two-substation, one-line case and prints the flow on the line and the voltage at the far end. Use only the C++ standard library, no outside packages and no network. samples/ already holds real data staged before the first session: the IEEE 14, 30, 57 and 118 bus test cases with their published solutions. Generated networks, results files and timing files go in scratch/, which is not kept in the repository.

## Product thinking

I am a grid planning engineer and I need a tool on my own machine that solves power flows on invented networks and on the standard published test cases, and tests what happens when equipment is lost. The hard parts are that the full equations are not straight-line and can fail to settle near voltage collapse, networks are large and sparse, limits on generators change the problem while it is being solved, and an outage can split the network in two. The product needs a network data layout, a quick approximate solver and a full one, limit checks, generator dispatch, outage screening, transformer and compensation control, island detection, scenario comparison and planning reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Network data format** (add) | I want to build a power grid load-flow simulator in C++ called gridflow that solves power flows on invented networks and on the standard published test cases, and tests what happens when equipment is lost. To begin, give me a text layout for a network: substations, lines, transformers, generators and loads, with ratings. Make up a 300-substation network and load it. Also read the published test cases waiting in samples/ieee-cases/ in the layout they come in, and bring them into ours. | Loading the generated file prints the count of each kind of equipment matching the file, and writing the network back out gives the same text. Reading the four real cases prints substation counts of 14, 30, 57 and 118, and for each a line-and-transformer count equal to the number of branch rows counted separately in the published file. | samples/ieee-cases/: the IEEE 14, 30, 57 and 118 bus test cases as published, each carrying its solved voltages and angles. Plus a generated network file of 300 substations at three voltage levels, 410 lines, 60 transformers, 45 generators and 220 loads, all with ratings. | See S1 | None new |
| 2 | **Direct-current approximation** (add) | Solve the quick straight-line version first: angles and real power flows only, ignoring voltage size and losses. | Angles and line flows print, the reference substation's angle is zero, and total generation equals total load. | A generated 12-substation ring-and-branch network with 3 generators and 9 loads, small enough to solve by hand. | See S2 | None new |
| 3 | **Full load-flow solution** (add) | Now the real thing: voltages, angles, real and reactive power, with losses, solved by repeated correction until the mismatch is tiny. Prove it on the published test cases in samples/ieee-cases/, which come with their solved answers. | The solve on the small network prints voltage size and angle at every substation with a final mismatch below the tolerance, and generation equals load plus printed losses. Solving each of the four real cases prints, per case, the worst gap in voltage size and in angle against the published solution, each within the stated tolerance. | samples/ieee-cases/: the IEEE 14, 30, 57 and 118 bus test cases with their published solved voltages and angles. Plus the generated 12-substation network with line resistances and reactive loads added, and the 300-substation case. | See S3 | None new |
| 4 | **Hardening the readers and the solvers** (reliability) | Everything from here on leans on the two solvers and the file readers, so go looking for faults in them yourself before I build on top. Feed them broken and awkward files, networks at the edge of what can be solved, very large networks, and saves interrupted partway, and compare results against the published solutions and against a second independent way of working out the same answer. Fix what you find, each fix with a test that would have caught it, and tell me what you found. | The reply lists every fault found with the input that showed it and the test added for it, the whole test suite passes, every damaged file gives a named message with its line and a non-zero code, all four real cases still match their published solutions, and no solve prints a not-a-number value or runs without a round limit. | samples/ieee-cases/: the four published test cases with their solved voltages and angles, plus copies of them damaged on purpose in scratch/ (a row cut short, a section end marker missing, text where a number belongs). Plus generated networks chosen to be hard: load close to collapse, a line with almost no impedance, a substation hanging on one weak line, and a 50,000-substation network. | See S4 | None new |
| 5 | **Limits, taps and compensation** (add) | Check the answer against limits: lines and transformers over their rating, voltages outside the allowed band. Then let transformers change tap and let capacitor and reactor banks switch, to hold voltages in band automatically. | The check lists exactly the 8 overloaded lines and 5 low-voltage substations and nothing else. After the solve with controls on, fewer substations are outside the band than with controls off, and every control's final position is printed. | The solved 300-substation case with 8 lines deliberately rated below their flow and 5 substations with planted low voltages. Plus the same case with 20 tap-changing transformers, 6 capacitor banks and 12 substations starting below the voltage band. | See S5 | None new |
| 6 | **Generator dispatch** (add) | Decide how much each generator should produce: cheapest total cost while meeting load and respecting each unit's range. | The dispatch prints an output per generator within its range, the outputs sum to the load, and total cost is printed. | A generated set of 45 generators with lowest and highest output and cost curves, serving a total load of 6,200 megawatts. | See S6 | None new |
| 7 | **One network model with small reversible changes** (refactor) | Limit checks, controls and dispatch each rebuild their own copy of the network tables and each keep the solved answer in their own form. Before I start taking equipment out hundreds of times over, tidy this: one network model, one record for a solved case that everything reads, and a way to apply a small change (a line out, a tap moved, a generator off) and undo it without rebuilding from the file. Nothing may behave differently: save the output of a set of sample runs before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date. | The same 40 saved samples give byte-identical output before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised describe the network model, the solved-case record and how a change is applied and undone. | A set of 40 sample commands covering every feature so far (loading, summaries, quick solves, factors, full solves on generated and published cases, limit checks, controls, dispatch), with their outputs saved to scratch/ before the tidy-up. | See S7 | None new |
| 8 | **Outage screening and islands** (add) | Take each line, transformer and generator out one at a time and tell me which losses cause trouble. When an outage splits the network, find the separate pieces and deal with each one sensibly. | A results file has one row per outage with solved or not and the breach count, and removing a planted critical line shows the overloads it causes. For the six-outage list the output reports four pieces with their substation counts, and the counts sum to 300. | The solved 300-substation case with 515 single outages to try: every line, transformer and generator in turn. Plus a generated list of 6 outages that cuts the same network into four pieces, one of them with no generator. | See S8 | None new |
| 9 | **Faster screening on the large network** (optimise) | Screening is now the long job. Measure first: run the full single-outage screen on the 10,000-substation network, tell me how long it takes, how much memory it peaks at and where the time goes, then make it faster. Report the numbers before and after, and show the results file has not changed. | The reply gives a breakdown of where the time went, run time and peak memory before and after, and a comparison showing the results file is byte-identical to the one saved before the change. | The generated 10,000-substation network with every line, transformer and generator taken out in turn, and the results file from the first run saved to scratch/ before any change. | See S9 | None new |
| 10 | **Scenario comparison and planning reports** (add) | Compare planning options: a new line, a new generator, load growth in five years, peak against low-load hours. Then produce the documents I hand on: a clear plain-text study report and tables other tools can read. | A table prints total losses, breach count and worst loading for the base and each option, and the base row equals a plain solve of the base. One command writes a text report and table files from the study folder, and a spot check of ten numbers in them matches the stored results. | The 300-substation base network with four generated option files: a new line, a new 400 megawatt generator, load scaled up 12 percent, and a low-load hour. Plus a study folder that gathers the network, its solved state, the breach list, an outage ranking and the option results. | See S10 | None new |

## Session plans

### S1 — Network data format (add)

**Turn-1 intent:** I want to build a power grid load-flow simulator in C++ called gridflow that solves power flows on invented networks and on the standard published test cases, and tests what happens when equipment is lost. To begin, give me a text layout for a network: substations, lines, transformers, generators and loads, with ratings. Make up a 300-substation network and load it. Also read the published test cases waiting in samples/ieee-cases/ in the layout they come in, and bring them into ours.

**Fixtures:** samples/ieee-cases/: the IEEE 14, 30, 57 and 118 bus test cases as published, each carrying its solved voltages and angles. Plus a generated network file of 300 substations at three voltage levels, 410 lines, 60 transformers, 45 generators and 220 loads, all with ratings.

**Hidden checks:** Loading the generated file prints the count of each kind of equipment matching the file, and writing the network back out gives the same text. Reading the four real cases prints substation counts of 14, 30, 57 and 118, and for each a line-and-transformer count equal to the number of branch rows counted separately in the published file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Check the data on load and report each fault with its line: a line to an unknown substation, zero impedance, a rating missing, two reference generators. | A copy with one planted fault of each of the four kinds prints four messages, each with the right line number. |
| With each planted fault reported on its own line | Convert between real units and per-unit on a common base, across voltage levels, and show both. | A sample line and transformer print in ohms and in per-unit, and converting back gives the starting values at each of the three voltage levels. |
| Now that ohms and per-unit convert both ways at every voltage level | Build the network's admittance table in a sparse form and print its size and fill for the 300-substation case. | The table prints as 300 by 300 with its non-zero count and fill percent, and every row sums to the shunt value at that substation. |
| Given an admittance table whose rows sum as they should | Generate believable networks of any size from a seed, up to 10,000 substations, with meshed cores and radial edges. | A 10,000-substation network from a seed loads with no faults, is one connected piece, and the same seed gives a byte-identical file. |
| As soon as a 10,000-substation network generates in one piece | Print a summary: totals of generation, load and line length by voltage level, and the most connected substations. | The summary prints generation, load and line length per voltage level adding up to the totals, and the ten most connected substations with their link counts. |
| When the summary totals add up | Save the network in a compact form and confirm it reopens identically. | The compact file is smaller than the text file and reopens to a network that writes out byte-identical text. |

### S2 — Direct-current approximation (add)

**Turn-1 intent:** Solve the quick straight-line version first: angles and real power flows only, ignoring voltage size and losses.

**Fixtures:** A generated 12-substation ring-and-branch network with 3 generators and 9 loads, small enough to solve by hand.

**Hidden checks:** Angles and line flows print, the reference substation's angle is zero, and total generation equals total load.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a balanced solve of the 12-substation case | Solve the 300-substation network and check that power in equals power out at every substation. | On the 300-substation case the largest power imbalance at any substation prints at rounding level. |
| Provided power in equals power out at every substation | Solve the 10,000-substation network using a sparse method with a good elimination order and report time and fill-in. | The 10,000-substation solve prints its time and the fill-in count for the chosen order beside the count for the natural order, which is larger. |
| With the large case solving on a good elimination order | Compute how much each line's flow changes for an injection at each substation, for a chosen set of lines. | For 20 chosen lines a factor table prints, and injecting one unit at a test substation in a fresh solve changes each line's flow by its factor. |
| Once the factor table predicts a one-unit injection correctly | Use those factors to predict flows after a transfer between two areas without re-solving, and compare with a fresh solve. | Predicted flows after a 100 megawatt transfer print beside fresh-solve flows with a largest gap at rounding level. |
| Assuming predicted and fresh-solve flows agree | Add phase-shifting transformers to the quick model and show how a shift moves flow between parallel paths. | On two parallel paths, a table of shift angle against flow shows flow moving from one path to the other while their sum stays constant. |
| Next, with phase shifters moving flow between parallel paths | Refuse to solve a network with no reference generator or a disconnected part, and explain which. | A network with no reference generator, and one with 14 substations cut off, are each refused with the reason and the cut-off substations listed. |

### S3 — Full load-flow solution (add)

**Turn-1 intent:** Now the real thing: voltages, angles, real and reactive power, with losses, solved by repeated correction until the mismatch is tiny. Prove it on the published test cases in samples/ieee-cases/, which come with their solved answers.

**Fixtures:** samples/ieee-cases/: the IEEE 14, 30, 57 and 118 bus test cases with their published solved voltages and angles. Plus the generated 12-substation network with line resistances and reactive loads added, and the 300-substation case.

**Hidden checks:** The solve on the small network prints voltage size and angle at every substation with a final mismatch below the tolerance, and generation equals load plus printed losses. Solving each of the four real cases prints, per case, the worst gap in voltage size and in angle against the published solution, each within the stated tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Print the mismatch after every round for the 300-substation case and show it shrinks very fast near the answer. | The 300-substation solve prints the mismatch per round, and near the end each round's mismatch is about the square of the one before. |
| With the mismatch shrinking round by round | Start from the quick solution instead of a flat start and report the rounds saved. | Round counts from a flat start and from the quick solution print side by side, with the same final voltages. |
| Should a warm start save rounds without changing the answer | Add a second, cheaper method that splits the problem in two and compare rounds and time. | The cheaper method reaches the same voltages within tolerance, and a table shows rounds and time for both. |
| Now that both methods reach the same voltages | When it fails to settle, say why: load too high for the network, bad data, or a poor start, and name the worst substations. | A case with load tripled, one with a planted bad impedance and one with a wild start each print a different stated cause with the five worst substations. |
| Given a stated cause for each kind of failure | Add step damping so hard cases settle that failed before, and report which ones. | A list of ten hard generated cases shows which settle with damping and failed without it. |
| Then, with damping rescuing the hard cases | Solve the 10,000-substation case in a few seconds and report where the time goes. | The 10,000-substation solve prints total time and a breakdown into building, factoring and solving that adds up to the total. |

### S4 — Hardening the readers and the solvers (reliability)

**Turn-1 intent:** Everything from here on leans on the two solvers and the file readers, so go looking for faults in them yourself before I build on top. Feed them broken and awkward files, networks at the edge of what can be solved, very large networks, and saves interrupted partway, and compare results against the published solutions and against a second independent way of working out the same answer. Fix what you find, each fix with a test that would have caught it, and tell me what you found.

**Fixtures:** samples/ieee-cases/: the four published test cases with their solved voltages and angles, plus copies of them damaged on purpose in scratch/ (a row cut short, a section end marker missing, text where a number belongs). Plus generated networks chosen to be hard: load close to collapse, a line with almost no impedance, a substation hanging on one weak line, and a 50,000-substation network.

**Hidden checks:** The reply lists every fault found with the input that showed it and the test added for it, the whole test suite passes, every damaged file gives a named message with its line and a non-zero code, all four real cases still match their published solutions, and no solve prints a not-a-number value or runs without a round limit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Having heard the first list of faults | Go through every way a network file can be malformed, in our own layout and in the published one: cut off halfway, a missing section, a column short, text where a number belongs, the same substation number twice, an empty file. Make sure each gives a clear message with the line, not a crash. | A table lists each kind of damage tried on each layout with the message it now gives, every case exits with a non-zero code, and each has a test. |
| With broken files answered clearly | Check each solved real case a third way that shares no code with the solvers: from the solved voltages alone, work out the power arriving at and leaving every substation with separately written sums, and compare the full method, the cheaper method and the published answer against it. | For each of the four real cases the output prints the worst power imbalance from the separate sums and the worst gap between the full method, the cheaper method and the published solution, all within stated tolerances. |
| For networks at the edge of what can be solved | Hunt for cases that make the solvers misbehave: load a hair below collapse, a line with almost no impedance, very lossy lines, a negative load, a tap ratio far from normal, a generator set to zero output. Each must settle or stop with a stated cause inside the round limit. | A printed list of the hard cases shows each one settling or stopping with a named cause and its round count, none past the round limit, and tests for those that went wrong before. |
| Whenever a save could be cut off halfway | Make saving the compact network file and any results file safe against being interrupted: cut the write at many points and show that either the old file is whole or the new one is, never a half file that loads as if it were fine. | A test cuts the write at 200 points, and each time the file on disk loads as the old one, loads as the new one, or is refused with a named message. |
| Now that interrupted saves are safe | Try a 50,000-substation generated network through loading, the quick solve and the full solve, and make sure each stage works within a stated memory limit or stops with a clear message saying which limit was hit. | Each stage prints its time and peak memory or a named limit message, and the power balance at every substation of the solved case is at rounding level. |
| Should the order of rows in a file ever change an answer | Prove that it cannot: take the real cases and 200 seeded generated networks, shuffle the order of substations and lines and renumber them, solve again, and compare flows and voltages after mapping the numbers back. Also write each real case out in our layout, read it back and solve again. | The summary prints the number of networks tried and the worst change in any flow or voltage, at rounding level, and the real cases solved after the round trip match the published solutions as before. |

### S5 — Limits, taps and compensation (add)

**Turn-1 intent:** Check the answer against limits: lines and transformers over their rating, voltages outside the allowed band. Then let transformers change tap and let capacitor and reactor banks switch, to hold voltages in band automatically.

**Fixtures:** The solved 300-substation case with 8 lines deliberately rated below their flow and 5 substations with planted low voltages. Plus the same case with 20 tap-changing transformers, 6 capacitor banks and 12 substations starting below the voltage band.

**Hidden checks:** The check lists exactly the 8 overloaded lines and 5 low-voltage substations and nothing else. After the solve with controls on, fewer substations are outside the band than with controls off, and every control's final position is printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | List every breach sorted by how bad it is, with loading in percent and voltage in per-unit and kilovolts. | The breach list is sorted worst first, with loading in percent and voltages in both per-unit and kilovolts. |
| With breaches sorted worst first | Enforce generator reactive limits during the solve, switching a generator from holding voltage to fixed output when it hits a limit, and back. | The solve log names each generator switched to fixed output and any switched back, and every generator's final reactive output lies within its limits. |
| Once generators switch at their reactive limits and back | Raise load step by step until the solve fails and report the margin to voltage collapse and the weakest substations. | The stepping run prints the last load level that solved as the margin, with the five substations whose voltage fell furthest. |
| Given a printed margin to voltage collapse | Add tap changers that hold a target voltage within discrete steps and limits, and show the taps chosen. | Each tap printed is a whole step within its limits, and every controlled voltage sits within one step's effect of its target. |
| Where two controls are set to hold the same voltage | Stop two controls fighting over the same voltage and report when it would have happened. | On a case with two transformers set to control the same substation, the output reports the clash and the solve still settles with one in charge. |
| Now that the clash is reported and the solve still settles | Add switched banks in steps, and a smoothly variable compensator with limits. | Banks print whole steps switched in, and the variable compensator's output sits within its limits or at a limit with the voltage off target. |

### S6 — Generator dispatch (add)

**Turn-1 intent:** Decide how much each generator should produce: cheapest total cost while meeting load and respecting each unit's range.

**Fixtures:** A generated set of 45 generators with lowest and highest output and cost curves, serving a total load of 6,200 megawatts.

**Hidden checks:** The dispatch prints an output per generator within its range, the outputs sum to the load, and total cost is printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Give generators cost curves and dispatch them in cost order, ignoring the network, and report total cost. | Units are loaded in cost order with one part-loaded unit at the margin, and the total cost matches a hand sum for a five-unit test. |
| When cost-order loading matches the hand sum | Add line limits using the quick model so the dispatch avoids overloads, and report which limits bind. | With line limits on, no line flow exceeds its limit, the binding lines are listed, and the total cost is no lower than the unlimited dispatch. |
| As soon as line limits bind and are listed | Report the price of power at every substation and explain why they differ across a congested line. | Prices print for every substation, are all equal with no congestion, and differ on the two sides of a binding line with a note naming it. |
| With prices differing across the congested line | Account for losses in the dispatch and compare with the lossless answer. | Total cost and outputs with losses print beside the lossless answer, and generation exceeds load by the printed loss. |
| Assuming losses are covered by extra generation | Add reserve: enough spare output held back to cover loss of the largest unit. | The spare output held back prints as at least the largest unit's output, and cost rises against the run with no reserve. |
| Unless load can always be met | Say clearly when no dispatch can meet load, and how much load would have to be shed and where. | With load set above total capacity the tool prints that no dispatch exists, the shortfall in megawatts and the substations where load is shed. |

### S7 — One network model with small reversible changes (refactor)

**Turn-1 intent:** Limit checks, controls and dispatch each rebuild their own copy of the network tables and each keep the solved answer in their own form. Before I start taking equipment out hundreds of times over, tidy this: one network model, one record for a solved case that everything reads, and a way to apply a small change (a line out, a tap moved, a generator off) and undo it without rebuilding from the file. Nothing may behave differently: save the output of a set of sample runs before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date.

**Fixtures:** A set of 40 sample commands covering every feature so far (loading, summaries, quick solves, factors, full solves on generated and published cases, limit checks, controls, dispatch), with their outputs saved to scratch/ before the tidy-up.

**Hidden checks:** The same 40 saved samples give byte-identical output before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised describe the network model, the solved-case record and how a change is applied and undone.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Now that changes can be applied and undone | The quick solver and the full solver each have their own sparse table building, ordering and factoring. Give them one shared set of sparse routines. | The reply names the duplicate routines removed, both solvers call the shared ones, and the 40 samples are byte-identical. |
| With the sparse work shared | Generator limits, taps and banks are each wired into the solve loop by hand. Put them behind one common shape, an adjustment the loop asks after each round, so a new control is one small addition. | The solve loop has no control-specific branches, as the reply shows, and every control sample gives identical output. |
| Where unit conversion is still done on the spot | Move the conversion between real units and per-unit, and the printing of both, into one place used by every command. | The reply lists the places that used to convert on their own, and all 40 samples still match byte for byte. |
| Seeing error handling done differently in each command | Give named errors and exit codes one list and one way of reporting, with the wording unchanged. | A printed list shows every named error with its exit code, each still reached by a test, and the bad-input outputs are identical to before. |
| Once errors share one list | Split the code by subject (network model, readers, sparse routines, quick solver, full solver, controls, limits, dispatch, commands) with a short note at the top of each part saying what belongs there. | The reply lists each part with its line count and purpose, no part is over the stated size, and the samples and tests are unchanged. |
| Before outages go in | Tidy the tests too: shared helpers for the small hand-solved networks, the four published cases as one shared check that any solver change must pass, clear names, and no copies of the same check. | The test list prints with the count before and after, every removed test is named beside the one that covers it, and the suite passes. |

### S8 — Outage screening and islands (add)

**Turn-1 intent:** Take each line, transformer and generator out one at a time and tell me which losses cause trouble. When an outage splits the network, find the separate pieces and deal with each one sensibly.

**Fixtures:** The solved 300-substation case with 515 single outages to try: every line, transformer and generator in turn. Plus a generated list of 6 outages that cuts the same network into four pieces, one of them with no generator.

**Hidden checks:** A results file has one row per outage with solved or not and the breach count, and removing a planted critical line shows the overloads it causes. For the six-outage list the output reports four pieces with their substation counts, and the counts sum to 300.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Use quick outage factors to rank every outage first and run the full solver only on the worst, and show nothing serious is missed. | The quick ranking sends a printed number to the full solver, and every outage flagged by the full screen of all 515 is in that set. |
| Given a quick ranking that misses nothing serious | After a generator outage, share the lost output among the remaining units by their response setting. | After a generator outage the pickup per unit prints in proportion to its response setting, and the pickups sum to the lost output. |
| With lost output shared by response setting | Rank outages by a single severity score and report the equipment that is most often overloaded. | A severity ranking prints all outages sorted by score, with a table of equipment by how many outages overload it. |
| In case an outage set leaves several islands | Find all islands after any set of outages and report their size, generation and load. | For three different outage sets each island prints its size, generation and load, and every substation appears in exactly one island. |
| Once every substation lands in exactly one island | Solve each live island separately, picking a reference generator for each, and mark dead islands as blacked out. | Each live island prints its chosen reference generator and a settled solve, and the generator-less island is marked blacked out. |
| Finally, with live islands solving and dead ones marked | Include island handling in outage screening so splitting outages are reported rather than failed. | The outage screen now shows splitting outages with a split result and island sizes, and the count of failed rows from that cause is zero. |

### S9 — Faster screening on the large network (optimise)

**Turn-1 intent:** Screening is now the long job. Measure first: run the full single-outage screen on the 10,000-substation network, tell me how long it takes, how much memory it peaks at and where the time goes, then make it faster. Report the numbers before and after, and show the results file has not changed.

**Fixtures:** The generated 10,000-substation network with every line, transformer and generator taken out in turn, and the results file from the first run saved to scratch/ before any change.

**Hidden checks:** The reply gives a breakdown of where the time went, run time and peak memory before and after, and a comparison showing the results file is byte-identical to the one saved before the change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the first before-and-after numbers | Stop factoring the whole table afresh for every outage: treat each outage as a small change to the base case and reuse the base factoring, and report how many full factorings a screen costs before and after. | The count of full factorings and the screen time print before and after, and the results file is unchanged. |
| Should each outage still start its solve from scratch | Start every outage solve from the base solution and report the rounds per outage before and after. | Mean and worst rounds per outage print before and after with the run time, and the results file is unchanged. |
| With single-core time cut down | Screen the 10,000-substation case in reasonable time using several processor cores, with identical results to one core. | The 10,000-substation screen prints its run time, and the results file from several cores is byte-identical to the one-core file. |
| Now that several cores give the same file | Turn to memory: report the peak, find what each core's working copy holds, and share what does not change between them. | Peak memory prints before and after for one, four and eight cores, the after figures are under the stated limit, and the results file is unchanged. |
| Where finding split points is the next slow spot | Find the single lines and substations whose loss would split the network, for the 10,000-substation case, quickly. | The split-point list for the 10,000-substation case prints with its run time, and ten spot checks confirm that removing each one raises the island count. |
| Before leaving speed work | Add a timing command that runs a fixed set of standard workloads (the four published cases, the 300 and 10,000 solves, a 300 screen) and writes the times to a file, so a later slowdown is noticed at once. | The timing command prints one row per workload, writes them to a file, and a second run prints the percent change against that file for each row. |

### S10 — Scenario comparison and planning reports (add)

**Turn-1 intent:** Compare planning options: a new line, a new generator, load growth in five years, peak against low-load hours. Then produce the documents I hand on: a clear plain-text study report and tables other tools can read.

**Fixtures:** The 300-substation base network with four generated option files: a new line, a new 400 megawatt generator, load scaled up 12 percent, and a low-load hour. Plus a study folder that gathers the network, its solved state, the breach list, an outage ranking and the option results.

**Hidden checks:** A table prints total losses, breach count and worst loading for the base and each option, and the base row equals a plain solve of the base. One command writes a text report and table files from the study folder, and a spot check of ten numbers in them matches the stored results.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Keep each option as a small change file on a base network and reject changes that do not apply. | Each option is a change file of a few lines that applies, and one adding a line to an unknown substation is rejected with its line. |
| With change files applying and bad ones turned away | Run base and options and list differences in flows, voltages, losses and breaches. | For each option the lines whose flow changes most, the voltage changes, the loss change and breaches added or removed are listed. |
| When the differences for each option are listed | Run the outage screen for each option and compare how many problems each removes or creates. | A table shows outage problems per option with counts removed and created against the base. |
| Now that outage problems are compared across options | Write a report with network summary, solved state, breaches, outage ranking and option comparison. | The report holds the five named sections in order, and its totals match the solved state. |
| Assuming the report's totals match the solved state | Export every table as comma-separated files with units in the headings. | One comma-separated file per table is written, every heading carries a unit, and row counts match the report tables. |
| Last, once every table exports with units | Record every setting and input file checksum in the report so a study can be repeated exactly. | The report lists every setting and a checksum per input file, and changing one input changes exactly that checksum. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
