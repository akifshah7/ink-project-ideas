# power-grid-load-flow-simulator — Power grid load-flow simulator

## Persona

Grid planning engineer who tests each feature on realistic invented networks and reports the flows and voltages that came out.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I am a grid planning engineer and I need a tool on my own machine that solves power flows on an invented network and tests what happens when equipment is lost. The hard parts are that the full equations are not straight-line and can fail to settle near voltage collapse, networks are large and sparse, limits on generators change the problem while it is being solved, and an outage can split the network in two. The product needs a network data layout, a quick approximate solver and a full one, limit checks, generator dispatch, outage screening, transformer and compensation control, island detection, scenario comparison and planning reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Network data format** (add) | Give me a text layout for a network: substations, lines, transformers, generators and loads, with ratings. Make up a 300-substation network and load it. | Loading prints the count of each kind of equipment matching the file, and writing the network back out gives the same text. | A generated network file of 300 substations at three voltage levels, 410 lines, 60 transformers, 45 generators and 220 loads, all with ratings. | See S1 | None new |
| 2 | **Direct-current approximation** (add) | Solve the quick straight-line version first: angles and real power flows only, ignoring voltage size and losses. | Angles and line flows print, the reference substation's angle is zero, and total generation equals total load. | A generated 12-substation ring-and-branch network with 3 generators and 9 loads, small enough to solve by hand. | See S2 | None new |
| 3 | **Full load-flow solution** (add) | Now the real thing: voltages, angles, real and reactive power, with losses, solved by repeated correction until the mismatch is tiny. | The solve on the small network prints voltage size and angle at every substation with a final mismatch below the tolerance, and generation equals load plus printed losses. | The generated 12-substation network with line resistances and reactive loads added, plus the 300-substation case. | See S3 | None new |
| 4 | **Voltage limits and overloads** (add) | Check the answer against limits: lines and transformers over their rating, voltages outside the allowed band. | The check lists exactly the 8 overloaded lines and 5 low-voltage substations and nothing else. | The solved 300-substation case with 8 lines deliberately rated below their flow and 5 substations with planted low voltages. | See S4 | None new |
| 5 | **Generator dispatch** (add) | Decide how much each generator should produce: cheapest total cost while meeting load and respecting each unit's range. | The dispatch prints an output per generator within its range, the outputs sum to the load, and total cost is printed. | A generated set of 45 generators with lowest and highest output and cost curves, serving a total load of 6,200 megawatts. | See S5 | None new |
| 6 | **Single-outage screening** (add) | Take each line, transformer and generator out one at a time and tell me which losses cause trouble. | A results file has one row per outage with solved or not and the breach count, and removing a planted critical line shows the overloads it causes. | The solved 300-substation case with 515 single outages to try: every line, transformer and generator in turn. | See S6 | None new |
| 7 | **Transformer taps and compensation** (add) | Let transformers change tap and let capacitor and reactor banks switch, to hold voltages in band automatically. | After the solve with controls on, fewer substations are outside the band than with controls off, and every control's final position is printed. | The 300-substation case with 20 tap-changing transformers, 6 capacitor banks and 12 substations starting below the voltage band. | See S7 | None new |
| 8 | **Islanding detection** (add) | When an outage splits the network, find the separate pieces and deal with each one sensibly. | The output reports four pieces with their substation counts, and the counts sum to 300. | The 300-substation case with a generated list of 6 outages that cuts the network into four pieces, one of them with no generator. | See S8 | None new |
| 9 | **Scenario comparison** (add) | Compare planning options: a new line, a new generator, load growth in five years, peak against low-load hours. | A table prints total losses, breach count and worst loading for the base and each option, and the base row equals a plain solve of the base. | The 300-substation base network with four generated option files: a new line, a new 400 megawatt generator, load scaled up 12 percent, and a low-load hour. | See S9 | None new |
| 10 | **Planning reports** (add) | Produce the documents I hand on: a clear plain-text study report and tables other tools can read. | One command writes a text report and table files, and a spot check of ten numbers in them matches the stored results. | A generated study folder with the 300-substation network, its solved state, the breach list, an outage ranking and three option results. | See S10 | None new |

## Session plans

### S1 — Network data format (add)

**Turn-1 intent:** Give me a text layout for a network: substations, lines, transformers, generators and loads, with ratings. Make up a 300-substation network and load it.

**Fixtures:** A generated network file of 300 substations at three voltage levels, 410 lines, 60 transformers, 45 generators and 220 loads, all with ratings.

**Hidden checks:** Loading prints the count of each kind of equipment matching the file, and writing the network back out gives the same text.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check the data on load and report each fault with its line: a line to an unknown substation, zero impedance, a rating missing, two reference generators. | A copy with one planted fault of each of the four kinds prints four messages, each with the right line number. |
| If faults are reported | Convert between real units and per-unit on a common base, across voltage levels, and show both. | A sample line and transformer print in ohms and in per-unit, and converting back gives the starting values at each of the three voltage levels. |
| Once units convert | Build the network's admittance table in a sparse form and print its size and fill for the 300-substation case. | The table prints as 300 by 300 with its non-zero count and fill percent, and every row sums to the shunt value at that substation. |
| If the table builds | Generate believable networks of any size from a seed, up to 10,000 substations, with meshed cores and radial edges. | A 10,000-substation network from a seed loads with no faults, is one connected piece, and the same seed gives a byte-identical file. |
| Once large networks generate | Print a summary: totals of generation, load and line length by voltage level, and the most connected substations. | The summary prints generation, load and line length per voltage level adding up to the totals, and the ten most connected substations with their link counts. |
| If the summary prints | Save the network in a compact form and confirm it reopens identically. | The compact file is smaller than the text file and reopens to a network that writes out byte-identical text. |

### S2 — Direct-current approximation (add)

**Turn-1 intent:** Solve the quick straight-line version first: angles and real power flows only, ignoring voltage size and losses.

**Fixtures:** A generated 12-substation ring-and-branch network with 3 generators and 9 loads, small enough to solve by hand.

**Hidden checks:** Angles and line flows print, the reference substation's angle is zero, and total generation equals total load.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Solve the 300-substation network and check that power in equals power out at every substation. | On the 300-substation case the largest power imbalance at any substation prints at rounding level. |
| If the balance holds | Solve the 10,000-substation network using a sparse method with a good elimination order and report time and fill-in. | The 10,000-substation solve prints its time and the fill-in count for the chosen order beside the count for the natural order, which is larger. |
| Once the large case solves | Compute how much each line's flow changes for an injection at each substation, for a chosen set of lines. | For 20 chosen lines a factor table prints, and injecting one unit at a test substation in a fresh solve changes each line's flow by its factor. |
| If the factors print | Use those factors to predict flows after a transfer between two areas without re-solving, and compare with a fresh solve. | Predicted flows after a 100 megawatt transfer print beside fresh-solve flows with a largest gap at rounding level. |
| Once predictions match | Add phase-shifting transformers to the quick model and show how a shift moves flow between parallel paths. | On two parallel paths, a table of shift angle against flow shows flow moving from one path to the other while their sum stays constant. |
| If shifters work | Refuse to solve a network with no reference generator or a disconnected part, and explain which. | A network with no reference generator, and one with 14 substations cut off, are each refused with the reason and the cut-off substations listed. |

### S3 — Full load-flow solution (add)

**Turn-1 intent:** Now the real thing: voltages, angles, real and reactive power, with losses, solved by repeated correction until the mismatch is tiny.

**Fixtures:** The generated 12-substation network with line resistances and reactive loads added, plus the 300-substation case.

**Hidden checks:** The solve on the small network prints voltage size and angle at every substation with a final mismatch below the tolerance, and generation equals load plus printed losses.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the mismatch after every round for the 300-substation case and show it shrinks very fast near the answer. | The 300-substation solve prints the mismatch per round, and near the end each round's mismatch is about the square of the one before. |
| If it settles | Start from the quick solution instead of a flat start and report the rounds saved. | Round counts from a flat start and from the quick solution print side by side, with the same final voltages. |
| Once warm start works | Add a second, cheaper method that splits the problem in two and compare rounds and time. | The cheaper method reaches the same voltages within tolerance, and a table shows rounds and time for both. |
| If both methods agree | When it fails to settle, say why: load too high for the network, bad data, or a poor start, and name the worst substations. | A case with load tripled, one with a planted bad impedance and one with a wild start each print a different stated cause with the five worst substations. |
| Once failures are explained | Add step damping so hard cases settle that failed before, and report which ones. | A list of ten hard generated cases shows which settle with damping and failed without it. |
| If hard cases settle | Solve the 10,000-substation case in a few seconds and report where the time goes. | The 10,000-substation solve prints total time and a breakdown into building, factoring and solving that adds up to the total. |

### S4 — Voltage limits and overloads (add)

**Turn-1 intent:** Check the answer against limits: lines and transformers over their rating, voltages outside the allowed band.

**Fixtures:** The solved 300-substation case with 8 lines deliberately rated below their flow and 5 substations with planted low voltages.

**Hidden checks:** The check lists exactly the 8 overloaded lines and 5 low-voltage substations and nothing else.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | List every breach sorted by how bad it is, with loading in percent and voltage in per-unit and kilovolts. | The breach list is sorted worst first, with loading in percent and voltages in both per-unit and kilovolts. |
| If breaches are listed | Enforce generator reactive limits during the solve, switching a generator from holding voltage to fixed output when it hits a limit, and back. | The solve log names each generator switched to fixed output and any switched back, and every generator's final reactive output lies within its limits. |
| Once limit switching works | Report losses by line, by area and in total. | Losses print per line, per area and in total, and the three sums agree with generation minus load. |
| If losses are reported | Raise load step by step until the solve fails and report the margin to voltage collapse and the weakest substations. | The stepping run prints the last load level that solved as the margin, with the five substations whose voltage fell furthest. |
| Once the margin is found | Trace the full voltage-against-load curve past the tip using a method that does not break down there. | The curve file holds load against voltage for a chosen substation, rising to a tip and continuing on the lower branch with voltage still falling. |
| If the curve is traced | Support separate normal and emergency ratings and summer and winter ratings chosen by a setting. | The breach count changes as expected between normal and emergency and between summer and winter ratings, with the setting in use printed. |

### S5 — Generator dispatch (add)

**Turn-1 intent:** Decide how much each generator should produce: cheapest total cost while meeting load and respecting each unit's range.

**Fixtures:** A generated set of 45 generators with lowest and highest output and cost curves, serving a total load of 6,200 megawatts.

**Hidden checks:** The dispatch prints an output per generator within its range, the outputs sum to the load, and total cost is printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give generators cost curves and dispatch them in cost order, ignoring the network, and report total cost. | Units are loaded in cost order with one part-loaded unit at the margin, and the total cost matches a hand sum for a five-unit test. |
| If the simple dispatch works | Add line limits using the quick model so the dispatch avoids overloads, and report which limits bind. | With line limits on, no line flow exceeds its limit, the binding lines are listed, and the total cost is no lower than the unlimited dispatch. |
| Once limits bind | Report the price of power at every substation and explain why they differ across a congested line. | Prices print for every substation, are all equal with no congestion, and differ on the two sides of a binding line with a note naming it. |
| If prices are reported | Account for losses in the dispatch and compare with the lossless answer. | Total cost and outputs with losses print beside the lossless answer, and generation exceeds load by the printed loss. |
| Once losses are included | Add reserve: enough spare output held back to cover loss of the largest unit. | The spare output held back prints as at least the largest unit's output, and cost rises against the run with no reserve. |
| If reserve is held | Say clearly when no dispatch can meet load, and how much load would have to be shed and where. | With load set above total capacity the tool prints that no dispatch exists, the shortfall in megawatts and the substations where load is shed. |

### S6 — Single-outage screening (add)

**Turn-1 intent:** Take each line, transformer and generator out one at a time and tell me which losses cause trouble.

**Fixtures:** The solved 300-substation case with 515 single outages to try: every line, transformer and generator in turn.

**Hidden checks:** A results file has one row per outage with solved or not and the breach count, and removing a planted critical line shows the overloads it causes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Screen all single outages on the 300-substation case with the full solver and list the ones causing breaches. | The full screen lists each outage causing breaches with the worst loading or voltage, and the row count equals the outages tried. |
| If the list prints | Use quick outage factors to rank every outage first and run the full solver only on the worst, and show nothing serious is missed. | The quick ranking sends a printed number to the full solver, and every outage flagged by the full screen of all 515 is in that set. |
| Once screening is ranked | Screen the 10,000-substation case in reasonable time using several processor cores, with identical results to one core. | The 10,000-substation screen prints its run time, and the results file from several cores is byte-identical to the one-core file. |
| If the large screen finishes | After a generator outage, share the lost output among the remaining units by their response setting. | After a generator outage the pickup per unit prints in proportion to its response setting, and the pickups sum to the lost output. |
| Once pickup is shared | Rank outages by a single severity score and report the equipment that is most often overloaded. | A severity ranking prints all outages sorted by score, with a table of equipment by how many outages overload it. |
| If the ranking prints | Screen chosen pairs of outages as well, from a list file, and reject entries naming unknown equipment. | A list file of 50 pairs is screened, and two entries naming unknown equipment are rejected with their line numbers. |

### S7 — Transformer taps and compensation (add)

**Turn-1 intent:** Let transformers change tap and let capacitor and reactor banks switch, to hold voltages in band automatically.

**Fixtures:** The 300-substation case with 20 tap-changing transformers, 6 capacitor banks and 12 substations starting below the voltage band.

**Hidden checks:** After the solve with controls on, fewer substations are outside the band than with controls off, and every control's final position is printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add tap changers that hold a target voltage within discrete steps and limits, and show the taps chosen. | Each tap printed is a whole step within its limits, and every controlled voltage sits within one step's effect of its target. |
| If taps settle | Stop two controls fighting over the same voltage and report when it would have happened. | On a case with two transformers set to control the same substation, the output reports the clash and the solve still settles with one in charge. |
| Once hunting is prevented | Add switched banks in steps, and a smoothly variable compensator with limits. | Banks print whole steps switched in, and the variable compensator's output sits within its limits or at a limit with the voltage off target. |
| If compensation works | Add control of a remote substation's voltage, and real-power control by phase shifters in the full model. | The remote substation's voltage prints at its target, and a phase shifter holds its line's flow at the set value within tolerance. |
| Once remote control works | Find the best place and size for a new bank to fix a list of low voltages. | The suggested site and size print, and re-solving with the bank added brings every listed low voltage into the band. |
| If placement is suggested | Choose taps and banks together to cut total losses and report the saving. | Total losses before and after the joint choice print with the saving, and no voltage or tap limit is broken in the after case. |

### S8 — Islanding detection (add)

**Turn-1 intent:** When an outage splits the network, find the separate pieces and deal with each one sensibly.

**Fixtures:** The 300-substation case with a generated list of 6 outages that cuts the network into four pieces, one of them with no generator.

**Hidden checks:** The output reports four pieces with their substation counts, and the counts sum to 300.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Find all islands after any set of outages and report their size, generation and load. | For three different outage sets each island prints its size, generation and load, and every substation appears in exactly one island. |
| If islands are reported | Solve each live island separately, picking a reference generator for each, and mark dead islands as blacked out. | Each live island prints its chosen reference generator and a settled solve, and the generator-less island is marked blacked out. |
| Once islands solve | Balance each island by shedding load or backing off generation by a stated rule, and report the amounts. | Each island's shed load or backed-off generation prints, and afterwards generation equals load plus losses in every live island. |
| If balancing works | Find the single lines and substations whose loss would split the network, for the 10,000-substation case, quickly. | The split-point list for the 10,000-substation case prints with its run time, and ten spot checks confirm that removing each one raises the island count. |
| Once split points are found | Include island handling in outage screening so splitting outages are reported rather than failed. | The outage screen now shows splitting outages with a split result and island sizes, and the count of failed rows from that cause is zero. |
| If screening handles splits | Report unserved energy for each splitting outage given a restoration time. | Unserved energy for each splitting outage prints as lost load times the given restoration hours. |

### S9 — Scenario comparison (add)

**Turn-1 intent:** Compare planning options: a new line, a new generator, load growth in five years, peak against low-load hours.

**Fixtures:** The 300-substation base network with four generated option files: a new line, a new 400 megawatt generator, load scaled up 12 percent, and a low-load hour.

**Hidden checks:** A table prints total losses, breach count and worst loading for the base and each option, and the base row equals a plain solve of the base.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep each option as a small change file on a base network and reject changes that do not apply. | Each option is a change file of a few lines that applies, and one adding a line to an unknown substation is rejected with its line. |
| If change files apply | Run base and options and list differences in flows, voltages, losses and breaches. | For each option the lines whose flow changes most, the voltage changes, the loss change and breaches added or removed are listed. |
| Once differences print | Run the outage screen for each option and compare how many problems each removes or creates. | A table shows outage problems per option with counts removed and created against the base. |
| If outage results compare | Run a year as 8,760 hourly load and generation patterns, made up with daily and seasonal shape, and report hours of overload for each line. | A generated 8,760-hour pattern file runs for each option, and the report prints hours of overload per line that sum correctly from the hourly results file. |
| Once the year runs | Rank options by benefit against a given build cost. | The ranking prints benefit, build cost and their ratio per option, sorted by ratio. |
| If options are ranked | Store results so any comparison reprints without re-solving. | A comparison reprinted from stored results is byte-identical to the first with no solve logged. |

### S10 — Planning reports (add)

**Turn-1 intent:** Produce the documents I hand on: a clear plain-text study report and tables other tools can read.

**Fixtures:** A generated study folder with the 300-substation network, its solved state, the breach list, an outage ranking and three option results.

**Hidden checks:** One command writes a text report and table files, and a spot check of ten numbers in them matches the stored results.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write a report with network summary, solved state, breaches, outage ranking and option comparison. | The report holds the five named sections in order, and its totals match the solved state. |
| If the report is written | Export every table as comma-separated files with units in the headings. | One comma-separated file per table is written, every heading carries a unit, and row counts match the report tables. |
| Once tables export | Add a text single-line sketch of any substation and its neighbours with flows and voltages on it. | The text sketch of a chosen substation lists each neighbour with the flow on the joining line and both voltages, matching the solved state. |
| If the sketch prints | Record every setting and input file checksum in the report so a study can be repeated exactly. | The report lists every setting and a checksum per input file, and changing one input changes exactly that checksum. |
| Once studies repeat | Open a network saved in the earliest layout and bring it forward without loss. | A generated network in the first layout opens, is saved in the current layout and solves to the same voltages. |
| If old files open | Add a self-test command that solves small cases with hand-checked answers and prints pass or fail for each. | The self-test prints a pass or fail line for each small case against its hand-checked flows and exits zero when all pass. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
