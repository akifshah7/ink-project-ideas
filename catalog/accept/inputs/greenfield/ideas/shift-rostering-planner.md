# shift-rostering-planner — Shift rostering planner

## Persona

Ward manager who asks for each feature to be shown on a generated ward of realistic size and goes by what the reply says the tool printed.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The starting folder holds a pyproject.toml, src/main.py and a tests folder of unittest cases for a command called `roster`. Its first smoke check sets up a three-person, one-week ward in memory and prints `roster: 3 staff, 21 shifts needed, 0 breaches`. Use only the Python standard library, with no network access. Generated wards, wishes files and rosters go under `scratch/`, which is not kept in the repository.

## Product thinking

I manage a hospital ward and need a tool that builds staff rosters I can defend to my team. Rostering is hard because legal rest rules, skill cover on every shift, contracted hours, leave and personal preferences pull against each other, and often not everything can be met at once, so I need to know exactly which rule is in the way. I need staff, skills and shift definitions, a rule checker, an automatic builder, fairness measures, leave handling, explanations when no roster exists, swap requests, quick repair after sickness, repeating multi-week patterns, and printed rosters and hours reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Staff, skills and shifts** (add) | I am building a shift rostering planner in Python called roster that builds staff rosters for a hospital ward under legal rest rules, skill cover, contracted hours, leave and personal preferences. Start with the basics: staff with a grade, contracted hours and skills, and shift types with start and end times and the cover each one needs. Let me enter them, list them, and save a ward file that reopens; make a sample ward of 40 staff to try. | The staff list prints 40 rows and the shift list prints 3 with start, end and cover, and the saved ward file reopens to give identical listings. | A generated ward of 40 staff in 4 grades with contracted hours of 15 to 37.5 and 1 to 3 skills each, and 3 shift types (early, late, night) with cover needs. | See S1 | None new |
| 2 | **Hard rules checking** (add) | Check a roster against the rules that must never be broken: minimum rest between shifts, maximum hours in a week, maximum nights in a row, and one shift per person per day. List every breach. | The breach list holds exactly the 18 planted breaches with the right split by rule, and a clean generated roster gives none. | A generated four-week roster for 40 staff with 18 planted breaches: 6 of short rest, 5 of weekly hours, 4 of nights in a row and 3 double shifts in one day. | See S2 | None new |
| 3 | **Hardening the ward file and the rule checker** (reliability) | Everything later stands on the ward file and the rule checker, so before the builder goes in I want you to go looking for faults in them yourself. Go through shifts crossing midnight, clock changes, month and year ends, part-time fractions, lapsed skills, joins between roster periods, broken import files and cut-off saves, fix whatever you find, and give each fault a test that would have caught it. Tell me what you found. | The reply lists each fault found with the test now covering it, all 60 awkward cases give the expected message or verdict with no crash, and the full test suite passes. | A generated set of 60 awkward cases with the expected outcome beside each: staff and cover files with missing columns, bad times, duplicate names and stray characters; shifts of zero length, of 24 hours and across the two clock-change nights; rosters whose breaches sit exactly on a limit, one minute inside it and one minute outside; and ward files cut off at ten different points. | See S3 | None new |
| 4 | **Automatic roster building** (add) | Now build the roster for me. Given the staff, the cover needs and the hard rules, fill a four-week roster that breaks none of them. | The built roster covers every needed shift, and the hard-rule checker run on it reports zero breaches. | The generated 40-staff ward with cover needs for 28 days, about 500 shifts to fill, built so that a full roster exists. | See S4 | None new |
| 5 | **Speeding up the builder** (optimise) | The builder needs to cope with my biggest ward. Measure it on the 60-staff, 8-week case and on a 120-staff, 12-week case: how long each takes to reach full cover, and where the time goes. Then make it faster and report before and after numbers, with the same seeds still giving rosters that cover everything and break no rule. | The reply shows where the time went and a table of build time before and after for both wards over the ten seeds, the after times are lower, and every built roster still has full cover and zero breaches from the checker. | Generated wards of 60 staff over 8 weeks and 120 staff over 12 weeks, each built so a full roster exists, plus ten fixed seeds and the cover and breach figures recorded for each before any change. | See S5 | None new |
| 6 | **Preferences, fairness and leave** (add) | My staff have wishes: days they would like off, shifts they prefer or dislike. Build rosters that honour as many as possible and share the unpopular shifts fairly. People also take annual leave, study days and other absences: record them, make sure the roster respects them, and count the hours properly. | The built roster breaks no hard rule and prints how many of the 300 wishes were met, a count higher than for a roster built with wishes ignored; no one is rostered on a day they are absent, and each person's hours total counts their leave days at the stated hours. | The 40-staff ward with a generated wishes file of 300 wishes (days off wanted, liked shifts and disliked shifts) and 60 generated absences of annual leave, study days and sickness, 8 of which overlap shifts in an already built four-week roster. | See S6 | None new |
| 7 | **Explaining infeasible rules** (add) | Sometimes there is simply no roster that meets every rule. When that happens, tell me why in terms I can act on, not just that it failed. | For each ward the builder reports failure together with a reason that matches the planted cause, and for a solvable ward it gives no such report. | Three generated wards that cannot be rostered: one short of total hours, one short of a skill on four named days, and one where two rules clash for a small group. | See S7 | None new |
| 8 | **One description of the rules** (refactor) | The rules now live in four places: the checker has them one way, the builder's quick tests another, the explanation code a third and the leave checks a fourth, so a new rule means changing all of them and hoping they agree. Before I add swaps and sickness repair, which need to ask the same questions yet again, give every rule one description that the checker, the builder, the explainer and the leave checks all work from, so a new rule is written once. Nothing printed may change, and the notes on how the program is organised need bringing up to date. | The whole test suite passes, the 40 saved runs give byte-identical output and ward files before and after, and the organisation notes describe the single rule description and list which parts use it. | A saved set of 40 runs over four generated wards (listings, breach lists, seeded builds with and without wishes, leave requests, fairness tables, clash explanations and what-if answers), each with its full printed output and the saved ward file, recorded before the tidy-up. | See S8 | None new |
| 9 | **Swap requests and re-planning after sickness** (add) | Two kinds of change to a roster that is already out. Staff ask to swap shifts with each other all the time: let me enter a swap request and tell me whether it is allowed. And when someone rings in sick for the next three days, repair the roster with as little disturbance to everyone else as possible. | Each swap request gets an allowed or refused verdict with exactly the 12 planted ones refused, and the repaired roster restores cover on the three shifts, breaks no hard rule, and comes with a list of which shifts changed. | A built four-week roster for 40 staff with 30 generated swap requests, 12 of which were planted to break a rule or a skill need, and a second copy of the roster with one nurse marked sick for days 10 to 12, which removes three covered shifts. | See S9 | None new |
| 10 | **Multi-week patterns and printed reports** (add) | Two last things. Some of my staff work fixed repeating patterns, like a set four-week cycle: support those and mix them with freely rostered staff. Then the paperwork: a roster I can pin on the wall, each person's own schedule, and the hours figures payroll asks for. | Each pattern person's shifts repeat exactly every 28 days from their own start point, and the mixed roster is written out as a ward roster, a personal schedule and an hours table in text files, where the total hours in the hours table equal the sum of shift lengths in the roster. | A generated four-week repeating pattern of 28 days with 12 staff assigned to it at staggered start points and 28 staff rostered freely, giving a finished four-week roster for 40 staff that includes nights, weekends, two public holidays and names of up to 30 letters. | See S10 | None new |

## Session plans

### S1 — Staff, skills and shifts (add)

**Turn-1 intent:** I am building a shift rostering planner in Python called roster that builds staff rosters for a hospital ward under legal rest rules, skill cover, contracted hours, leave and personal preferences. Start with the basics: staff with a grade, contracted hours and skills, and shift types with start and end times and the cover each one needs. Let me enter them, list them, and save a ward file that reopens; make a sample ward of 40 staff to try.

**Fixtures:** A generated ward of 40 staff in 4 grades with contracted hours of 15 to 37.5 and 1 to 3 skills each, and 3 shift types (early, late, night) with cover needs.

**Hidden checks:** The staff list prints 40 rows and the shift list prints 3 with start, end and cover, and the saved ward file reopens to give identical listings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Import staff and cover needs from comma-separated files and report each bad row with its reason. | Importing generated staff and cover files with 12 planted bad rows loads the good rows and reports 12 rejections with row number and reason. |
| Where a night shift that crosses midnight gets a negative length | Handle shifts that cross midnight and count their hours on the right days, with tests. | Tests show a 21:00 to 07:30 shift has a length of 10.5 hours, with 3 counted on the start day and 7.5 on the next. |
| With shift lengths correct | Let cover needs differ by weekday and by date, such as fewer on weekends and more on a named busy day, and by skill, such as at least one person able to take charge. | The printed cover need for a Saturday, for a named busy date and for an ordinary weekday differ as set, and the charge-skill need shows on each. |
| Now that cover needs vary | Let me assign people to shifts by hand, show the roster as a text grid of staff against days, and mark shifts that are under or over cover. | The text grid has one row per person and one column per day, and planted under-covered and over-covered shifts are marked in the cover line. |
| In case part-time staff are treated like full-time | Hold contracted hours per week as a fraction and show hours rostered against contract for each person. | A person on a 0.6 contract shows 22.5 contracted hours a week, and the hours-against-contract column equals the sum of their assigned shifts less that figure. |
| As soon as the grid works | Add skills with an expiry date, so a person whose training has lapsed stops counting towards that skill from that date. | A person whose skill expires mid-roster counts towards that skill's cover before the date and not from it, so the planted shift shows under cover afterwards. |

### S2 — Hard rules checking (add)

**Turn-1 intent:** Check a roster against the rules that must never be broken: minimum rest between shifts, maximum hours in a week, maximum nights in a row, and one shift per person per day. List every breach.

**Fixtures:** A generated four-week roster for 40 staff with 18 planted breaches: 6 of short rest, 5 of weekly hours, 4 of nights in a row and 3 double shifts in one day.

**Hidden checks:** The breach list holds exactly the 18 planted breaches with the right split by rule, and a clean generated roster gives none.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Put the rule limits in a rules file so I can change them, and let a rule apply to a grade or to named people only. | Changing the rest limit in the rules file changes the breach count as predicted, and a rule limited to one grade reports no one outside that grade. |
| Whenever a breach message does not say who and when | Name the person, the dates, the rule, the limit and the actual value in every breach. | Every breach line holds the person's name, the dates, the rule name, the limit and the actual value. |
| With breaches clearly worded | Add rules over longer windows: average weekly hours over a number of weeks, at least two full days off in any fourteen, and rest after a run of nights. | Planted cases for average weekly hours, fewer than two days off in fourteen and missing rest after nights are each reported, and near-miss cases just inside the limits are not. |
| Following the longer-window rules | Add weekend rules: no more than a set number of weekends worked in a row, and a weekend counts as worked if any shift touches it. | A person planted with four worked weekends in a row is reported under a limit of three, and a Friday night shift ending Saturday morning counts that weekend as worked. |
| Should the check only look inside the roster period | Take the last days of the previous roster into account so rest and run-length rules hold across the join. | A shift on the first day that follows too closely after the previous roster's last shift is reported once the previous roster is supplied, and not without it. |
| Once joins are checked | Check each hand edit as it is made and say immediately which rules the change would break, and test the full check on a 60-staff, 8-week roster for speed. | A hand edit that would break rest prints the rule at once before saving, and the full check on a 60-staff, 8-week roster prints its time. |

### S3 — Hardening the ward file and the rule checker (reliability)

**Turn-1 intent:** Everything later stands on the ward file and the rule checker, so before the builder goes in I want you to go looking for faults in them yourself. Go through shifts crossing midnight, clock changes, month and year ends, part-time fractions, lapsed skills, joins between roster periods, broken import files and cut-off saves, fix whatever you find, and give each fault a test that would have caught it. Tell me what you found.

**Fixtures:** A generated set of 60 awkward cases with the expected outcome beside each: staff and cover files with missing columns, bad times, duplicate names and stray characters; shifts of zero length, of 24 hours and across the two clock-change nights; rosters whose breaches sit exactly on a limit, one minute inside it and one minute outside; and ward files cut off at ten different points.

**Hidden checks:** The reply lists each fault found with the test now covering it, all 60 awkward cases give the expected message or verdict with no crash, and the full test suite passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the list of faults comes back with a test for each | Now check the checker an independent way: write a second, slow checker that walks every person minute by minute through the period, and compare breach lists on a few hundred random rosters. | A test builds 300 random rosters from fixed seeds and the breach lists from the checker and from the minute-by-minute walk are equal in all of them, with any difference found on the way listed beside its fix. |
| Whenever a save can be cut off partway | Stop the ward file save at every write and prove the old file always still opens, and that a file from an older version is upgraded with a notice or refused by name. | A test interrupts the save at every write point and each time the old file reopens with identical listings, and a file with an older version mark is upgraded with a notice or refused naming the version. |
| With saving made safe | Look hard at time: rest counted across a clock change, weekly hours for the week containing the change, a week that straddles two months, and a rule window that starts before the first roster ever. State the rule chosen for each and test it. | A test table of 20 time cases prints the chosen rule and the result for each, including that rest across the autumn clock change is counted in real elapsed hours, and all match the expected column. |
| For rules files with mistakes in them | Go through every way the rules file can be wrong: an unknown rule name, a limit of zero or a negative number, a grade nobody has, the same rule twice with different limits. Each should be refused with the line number, never silently ignored. | Fifteen faulty rules files are each refused with the file line and the reason, and a test shows no faulty file leaves the checker running on default limits. |
| Should hand edits be able to leave the roster in a state the checker never sees | Try hand edits in odd orders: assigning someone twice, to a shift type that was deleted, on a date outside the period, or a person removed from the staff list while still rostered. Each must be refused or cleaned up with a message. | A test runs 25 odd edit sequences and after each the roster holds no assignment to an unknown person, shift or date, with a message printed for each refused step. |
| Now that odd edits are covered | Push the size: 500 staff over 52 weeks through import, listing, the grid and the full check, and make each finish in reasonable time and memory or say what limit applies. | For the 500-staff, 52-week roster the output prints time and peak memory for import, grid and full check, the breach count equals the planted count, and nothing crashes. |

### S4 — Automatic roster building (add)

**Turn-1 intent:** Now build the roster for me. Given the staff, the cover needs and the hard rules, fill a four-week roster that breaks none of them.

**Fixtures:** The generated 40-staff ward with cover needs for 28 days, about 500 shifts to fill, built so that a full roster exists.

**Hidden checks:** The built roster covers every needed shift, and the hard-rule checker run on it reports zero breaches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Report how long it took and how full the cover is, and make the result repeatable from a seed number. | The output prints build time and cover as a percentage, and two runs with the same seed give byte-identical rosters while a different seed gives a different one. |
| Where the builder leaves gaps that could be filled | Add a search that goes back and changes earlier choices when it gets stuck, choosing the hardest shifts to cover first. | On a tight generated case where the simple pass leaves 9 gaps, the backtracking build leaves none and its log shows the hardest shifts were placed first. |
| With backtracking in place | Keep contracted hours within a tolerance for each person over the period, treating it as a rule the builder must meet. | Every person's rostered hours over the period fall within the set tolerance of contract, shown in a table with no one flagged. |
| Having seen hours fall within tolerance | Let me fix some assignments by hand before building, and have the builder keep them and work around them. | Twenty hand-fixed assignments are all still present in the built roster and the checker still reports zero breaches. |
| Should the 60-staff, 8-week case take minutes | Add an improvement phase that starts from a quick first roster and repairs it by local moves and swaps, with a time limit I can set. | The 60-staff, 8-week case returns within the time limit given on the command line, and the cover figure after the improvement phase is no lower than after the first quick roster. |
| Now that the time limit works | When no complete roster is found in time, return the best partial one with a list of uncovered shifts and the people who came closest to being able to take each. | On a case planted to be impossible in time, the output gives a partial roster, a list of uncovered shifts and for each the nearest candidates with the rule that blocked them. |

### S5 — Speeding up the builder (optimise)

**Turn-1 intent:** The builder needs to cope with my biggest ward. Measure it on the 60-staff, 8-week case and on a 120-staff, 12-week case: how long each takes to reach full cover, and where the time goes. Then make it faster and report before and after numbers, with the same seeds still giving rosters that cover everything and break no rule.

**Fixtures:** Generated wards of 60 staff over 8 weeks and 120 staff over 12 weeks, each built so a full roster exists, plus ten fixed seeds and the cover and breach figures recorded for each before any change.

**Hidden checks:** The reply shows where the time went and a table of build time before and after for both wards over the ten seeds, the after times are lower, and every built roster still has full cover and zero breaches from the checker.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the before and after table is printed | Much of the time goes on asking whether a person can take a shift. Keep running totals per person (hours this week, nights in a row, end of last shift) so that question does not re-read the whole roster, and show the answers are the same. | A test asks the can-take question 100,000 times on random part-built rosters and the quick answer equals the full checker's every time, and the builds from the ten seeds are byte-identical to those from just before this change but faster. |
| Should the improvement phase spend its time on moves that never help | Measure which kinds of move and swap in the improvement phase are tried and how often each helps, and spend the time limit on the ones that pay. | The output prints tries and successes per move kind before and after, and with the same time limit the cover reached on the tight 60-staff case is no lower and is reached sooner. |
| With the improvement phase tuned | Look at memory on the 120-staff case and say what holds the most. Bring the peak down without slowing the build. | Peak memory for the 120-staff, 12-week build is printed before and after and is lower, with build time no more than a tenth higher and full cover with zero breaches. |
| When the same dead end is explored again and again | Have the backtracking remember combinations already shown to fail, so it does not walk into the same dead end twice. Report how many repeats were avoided. | On the tight generated case the log prints the number of dead ends met before and after, the later number is lower, and the roster still has no gaps. |
| Given a faster search | The full check after every hand edit is also slow on the big ward. Make it recheck only the people and days the edit touched, and prove it agrees with the full check. | For 1,000 random hand edits on the 120-staff roster the quick recheck reports the same breaches as the full check, and the printed time per edit is lower than before. |
| Before moving on, provided the figures hold | Keep the timing run as a command I can ask for again, writing its figures to a dated file, with a test that fails if a small build gets more than twice as slow as its saved figure. | The timing command writes one line per ward and seed to a dated file, and a test with a deliberately slowed can-take check fails naming the build while the normal run passes. |

### S6 — Preferences, fairness and leave (add)

**Turn-1 intent:** My staff have wishes: days they would like off, shifts they prefer or dislike. Build rosters that honour as many as possible and share the unpopular shifts fairly. People also take annual leave, study days and other absences: record them, make sure the roster respects them, and count the hours properly.

**Fixtures:** The 40-staff ward with a generated wishes file of 300 wishes (days off wanted, liked shifts and disliked shifts) and 60 generated absences of annual leave, study days and sickness, 8 of which overlap shifts in an already built four-week roster.

**Hidden checks:** The built roster breaks no hard rule and prints how many of the 300 wishes were met, a count higher than for a roster built with wishes ignored; no one is rostered on a day they are absent, and each person's hours total counts their leave days at the stated hours.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Give each wish a weight, score a roster by wishes met, and show the score per person as well as overall. | The score table shows a weighted score per person and an overall score that equals the sum of the per-person scores. |
| With per-person scores adding up to the overall score | Share nights, weekends and public holidays in proportion to contracted hours and report each person's share against their fair share. | Each person's share of nights, weekends and public holidays is printed beside their fair share from contracted hours, and both columns sum to the totals worked. |
| Now that shares are reported | Carry a fairness balance from one roster period to the next in a saved history, so someone who had a bad month is favoured in the next. | After two periods the saved history holds a balance per person, and a person planted with a poor first period gets a better score in the second. |
| Next, provided the saved balance favours last period's worst-off | Give each absence type its own rule for whether it counts towards contracted hours and by how many hours a day. | With study days set to count at 7.5 hours and unpaid leave at zero, the hours table for two planted people changes by exactly those amounts. |
| Where leave overlapping an assigned shift is accepted quietly | Flag the clash, remove the shift, and list the cover gap it leaves. | The 8 overlapping absences each print a clash, the shifts are removed, and the cover gap list names the 8 shifts. |
| As soon as clashes are handled | Add a leave request step: tell me for a new request whether cover can still be met on each of those days, before I approve it. | A leave request over five days prints a yes or no for cover on each day, with no on the two planted tight days, and nothing is saved. |

### S7 — Explaining infeasible rules (add)

**Turn-1 intent:** Sometimes there is simply no roster that meets every rule. When that happens, tell me why in terms I can act on, not just that it failed.

**Fixtures:** Three generated wards that cannot be rostered: one short of total hours, one short of a skill on four named days, and one where two rules clash for a small group.

**Hidden checks:** For each ward the builder reports failure together with a reason that matches the planted cause, and for a solvable ward it gives no such report.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Run quick counting checks first: total hours needed against hours available, and skilled people needed against skilled people present on each day, and report the shortfall. | The counting checks print hours needed against hours available and the skill shortfall on each of the four planted days. |
| Where the explanation is only a total shortfall | Find a smallest set of rules and cover needs that cannot all hold together and print it in plain words with the people and dates involved. | The smallest clashing set printed for the third ward is the planted rules and people, and a test removes any one member of the set and shows a roster then exists. |
| With the smallest clashing set found | Suggest the cheapest fixes: which single rule relaxed by how much, or which extra shift from bank staff, would make a roster possible. | Each suggested fix, applied on its own in a test, makes the roster buildable, and the fixes are listed cheapest first. |
| Following the suggested fixes | Let me mark some rules as bendable with a cost, and build the roster that breaks the least, listing each bent rule. | With two rules marked bendable the builder returns a full roster and lists each bent rule with person, date and cost, with a total no higher than any other roster the test tries. |
| In case finding the clashing set is slow on the large ward | Narrow the search by week and by skill group first, and report timings. | On the 60-staff ward the clashing set is found with timings printed before and after narrowing, and both runs name the same set. |
| Once bendable rules work | Add a what-if command that tries a change, such as one more nurse or a lower night cover, and reports whether the roster becomes possible without saving anything. | The what-if command reports the roster becomes possible with one more nurse, and the ward file's checksum is unchanged afterwards. |

### S8 — One description of the rules (refactor)

**Turn-1 intent:** The rules now live in four places: the checker has them one way, the builder's quick tests another, the explanation code a third and the leave checks a fourth, so a new rule means changing all of them and hoping they agree. Before I add swaps and sickness repair, which need to ask the same questions yet again, give every rule one description that the checker, the builder, the explainer and the leave checks all work from, so a new rule is written once. Nothing printed may change, and the notes on how the program is organised need bringing up to date.

**Fixtures:** A saved set of 40 runs over four generated wards (listings, breach lists, seeded builds with and without wishes, leave requests, fairness tables, clash explanations and what-if answers), each with its full printed output and the saved ward file, recorded before the tidy-up.

**Hidden checks:** The whole test suite passes, the 40 saved runs give byte-identical output and ward files before and after, and the organisation notes describe the single rule description and list which parts use it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved runs match byte for byte | Show me the point was reached: for the weekend rule, name the one place it is now written and the copies that went. Then do the same job for cover needs, which are also worked out separately by the grid, the builder and the leave-request check. | The reply names the single place where the weekend rule and the cover calculation each now live and the copies removed, and the saved runs still match. |
| With cover worked out in one place | Hours counting is repeated too: the hours-against-contract column, the builder's tolerance, the fairness shares and leave hours each add up shifts their own way. Give them one hours calculator that splits shifts at midnight. | The hours figures in every saved run are unchanged, and a test compares the one calculator with a minute-by-minute count on 500 random rosters with no difference. |
| Where the builder file has grown too long to follow | Split the builder into its stages (first pass, backtracking, improvement, scoring) with a clear hand-over between them, keeping the same seed giving the same roster. | Builds from ten fixed seeds are byte-identical before and after, the reply lists the stages with one line on each, and no stage reaches into another's internal data. |
| Given a builder in clear stages | Reading and writing the ward file, the rules file, the wishes file and the fairness history are mixed into the commands. Put file handling in one part with the layouts and version marks, and show files saved before the tidy-up still open. | Four files saved before the change reopen and save again byte-identically, the saved runs still match, and the organisation notes describe each file layout once. |
| Before swaps go in, provided nothing printed has changed | The tests set up their wards by hand in many places. Move them onto one shared ward maker driven by a seed, the same one the sample command uses. | The test suite passes with the same number of tests, the sample command and the tests produce identical wards from the same seed, and the reply names the test files that lost duplicated set-up code. |
| Having moved the tests over | Clear out what is left behind: functions nothing calls, the old copies of each rule, and options nothing reads. List what went. | The reply lists each removed function and option, a search for the old rule copies finds none, and the test suite and the 40 saved runs still pass unchanged. |

### S9 — Swap requests and re-planning after sickness (add)

**Turn-1 intent:** Two kinds of change to a roster that is already out. Staff ask to swap shifts with each other all the time: let me enter a swap request and tell me whether it is allowed. And when someone rings in sick for the next three days, repair the roster with as little disturbance to everyone else as possible.

**Fixtures:** A built four-week roster for 40 staff with 30 generated swap requests, 12 of which were planted to break a rule or a skill need, and a second copy of the roster with one nurse marked sick for days 10 to 12, which removes three covered shifts.

**Hidden checks:** Each swap request gets an allowed or refused verdict with exactly the 12 planted ones refused, and the repaired roster restores cover on the three shifts, breaks no hard rule, and comes with a list of which shifts changed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Check a swap against every hard rule for both people and against skill cover on both shifts, and give the reasons for a refusal. | Each refusal names the person and the rule or skill cover it would break, and the 18 allowed swaps leave the checker at zero breaches when applied. |
| With refusals giving their reasons | For someone who wants rid of a shift, list everyone who could take it without breaking rules, best first. | The candidate list for a planted shift holds only people who pass every rule, ordered best first, and matches a list made by testing all 40 staff one by one. |
| When two pending requests clash | Keep a queue of requests with states for requested, approved, refused and withdrawn, and recheck pending ones whenever the roster changes. | Two requests for the same shift cannot both be approved, the queue shows a state for each, and a roster change moves a pending request planted to become invalid to refused. |
| Next, provided the request queue rechecks itself after a roster change | Count how many people's shifts changed and keep that number as low as possible while restoring cover and keeping every hard rule. | The printed count of people whose shifts changed is no higher than the smallest count found by a brute-force test on the same case. |
| Should the repair reshuffle half the ward | Add a cost for each changed shift, higher for changes at short notice, and never change shifts that have already been worked. | No shift dated before the sickness call is changed, and raising the short-notice cost moves the changes to later days. |
| Now that changes are kept small | Offer several repair options ranked by disturbance, extra hours and fairness, and let me pick one. | Three or more repair options print in a table ranked by disturbance, extra hours and fairness, and choosing one applies exactly its listed changes. |

### S10 — Multi-week patterns and printed reports (add)

**Turn-1 intent:** Two last things. Some of my staff work fixed repeating patterns, like a set four-week cycle: support those and mix them with freely rostered staff. Then the paperwork: a roster I can pin on the wall, each person's own schedule, and the hours figures payroll asks for.

**Fixtures:** A generated four-week repeating pattern of 28 days with 12 staff assigned to it at staggered start points and 28 staff rostered freely, giving a finished four-week roster for 40 staff that includes nights, weekends, two public holidays and names of up to 30 letters.

**Hidden checks:** Each pattern person's shifts repeat exactly every 28 days from their own start point, and the mixed roster is written out as a ward roster, a personal schedule and an hours table in text files, where the total hours in the hours table equal the sum of shift lengths in the roster.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Define a pattern as a repeating run of shifts and days off, start people at different points in it, and roll it out over twelve weeks. | Rolled out over twelve weeks, each pattern person's row equals the pattern shifted by their start point and repeated three times. |
| Where a pattern breaks a hard rule as it wraps around | Check a pattern against all hard rules across its wrap and report the breach before it is ever assigned. | A pattern that ends on nights and starts on an early is reported as a rest breach across the wrap and cannot be assigned. |
| With patterns checked before they are assigned | Build the roster with pattern staff fixed and the builder filling the rest, with leave overriding the pattern. | In the mixed build every pattern shift is kept except on leave days, cover is met by free staff, and the checker reports zero breaches. |
| Next, provided the mixed build keeps every pattern shift | Write the ward roster as an aligned text grid that fits a page width, split by week, with a key for shift codes and a daily cover line. | No line of the ward grid is longer than the page width, there is one block per week, and the daily cover line equals the count of codes in each column. |
| As soon as the ward grid fits the page | Write one schedule per person with shift times, total hours and days off, and a calendar file in a plain standard text format. | Each personal schedule's total hours match the ward roster, and the calendar file holds one event per shift with matching start and end times. |
| Now that personal schedules match the ward roster | Produce the hours report: basic, night, weekend and public holiday hours per person, with overtime over contract, as comma-separated values. | In the comma-separated hours report, basic, night, weekend and holiday hours sum to total hours for each person and overtime equals the total less contract when positive. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
