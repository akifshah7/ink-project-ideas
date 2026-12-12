# shift-rostering-planner — Shift rostering planner

## Persona

Ward manager who tries each feature on a generated ward of realistic size and reports what the tool printed.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I manage a hospital ward and need a tool that builds staff rosters I can defend to my team. Rostering is hard because legal rest rules, skill cover on every shift, contracted hours, leave and personal preferences pull against each other, and often not everything can be met at once, so I need to know exactly which rule is in the way. I need staff, skills and shift definitions, a rule checker, an automatic builder, fairness measures, leave handling, explanations when no roster exists, swap requests, quick repair after sickness, repeating multi-week patterns, and printed rosters and hours reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Staff, skills and shifts** (add) | Start with the basics: staff with a grade, contracted hours and skills, and shift types with start and end times and the cover each one needs. Let me enter them, list them, and save a ward file that reopens; make a sample ward of 40 staff to try. | The staff list prints 40 rows and the shift list prints 3 with start, end and cover, and the saved ward file reopens to give identical listings. | A generated ward of 40 staff in 4 grades with contracted hours of 15 to 37.5 and 1 to 3 skills each, and 3 shift types (early, late, night) with cover needs. | See S1 | None new |
| 2 | **Hard rules checking** (add) | Check a roster against the rules that must never be broken: minimum rest between shifts, maximum hours in a week, maximum nights in a row, and one shift per person per day. List every breach. | The breach list holds exactly the 18 planted breaches with the right split by rule, and a clean generated roster gives none. | A generated four-week roster for 40 staff with 18 planted breaches: 6 of short rest, 5 of weekly hours, 4 of nights in a row and 3 double shifts in one day. | See S2 | None new |
| 3 | **Automatic roster building** (add) | Now build the roster for me. Given the staff, the cover needs and the hard rules, fill a four-week roster that breaks none of them. | The built roster covers every needed shift, and the hard-rule checker run on it reports zero breaches. | The generated 40-staff ward with cover needs for 28 days, about 500 shifts to fill, built so that a full roster exists. | See S3 | None new |
| 4 | **Preferences and fairness** (add) | My staff have wishes: days they would like off, shifts they prefer or dislike. Build rosters that honour as many as possible and share the unpopular shifts fairly. | The built roster breaks no hard rule and prints how many of the 300 wishes were met, a count higher than for a roster built with wishes ignored. | The 40-staff ward plus a generated wishes file of 300 wishes: days off wanted, liked shifts and disliked shifts. | See S4 | None new |
| 5 | **Leave and absences** (add) | People take annual leave, study days and other absences. Record them and make sure the roster respects them and that hours are counted properly. | No one is rostered on a day they are absent, and each person's hours total counts their leave days at the stated hours. | The 40-staff ward with a built four-week roster and 60 generated absences of annual leave, study days and sickness, 8 of which overlap assigned shifts. | See S5 | None new |
| 6 | **Explaining infeasible rules** (add) | Sometimes there is simply no roster that meets every rule. When that happens, tell me why in terms I can act on, not just that it failed. | For each ward the builder reports failure together with a reason that matches the planted cause, and for a solvable ward it gives no such report. | Three generated wards that cannot be rostered: one short of total hours, one short of a skill on four named days, and one where two rules clash for a small group. | See S6 | None new |
| 7 | **Swap requests** (add) | Staff ask to swap shifts with each other all the time. Let me enter a swap request and tell me whether it is allowed. | Each request gets an allowed or refused verdict, with exactly the 12 planted ones refused. | A built four-week roster for 40 staff and 30 generated swap requests, 12 of which were planted to break a rule or a skill need. | See S7 | None new |
| 8 | **Re-planning after sickness** (add) | Someone rings in sick for the next three days. Repair the roster with as little disturbance to everyone else as possible. | The repaired roster restores cover on the three shifts and breaks no hard rule, and the output lists which shifts changed. | A built four-week roster for 40 staff with one nurse marked sick for days 10 to 12, which removes three covered shifts. | See S8 | None new |
| 9 | **Multi-week patterns** (add) | Some of my staff work fixed repeating patterns, like a set four-week cycle. Support those and mix them with freely rostered staff. | Each pattern person's shifts repeat exactly every 28 days from their own start point, and the mixed roster prints with both kinds of staff. | A generated four-week repeating pattern of 28 days, 12 staff assigned to it at staggered start points, and 28 staff rostered freely. | See S9 | None new |
| 10 | **Roster and hours reports** (add) | Finally the paperwork: a roster I can pin on the wall, each person's own schedule, and the hours figures payroll asks for. | The ward roster, a personal schedule and an hours table are written as text files, and the total hours in the hours table equal the sum of shift lengths in the roster. | A finished four-week roster for 40 staff that includes nights, weekends, two public holidays and names of up to 30 letters. | See S10 | None new |

## Session plans

### S1 — Staff, skills and shifts (add)

**Turn-1 intent:** Start with the basics: staff with a grade, contracted hours and skills, and shift types with start and end times and the cover each one needs. Let me enter them, list them, and save a ward file that reopens; make a sample ward of 40 staff to try.

**Fixtures:** A generated ward of 40 staff in 4 grades with contracted hours of 15 to 37.5 and 1 to 3 skills each, and 3 shift types (early, late, night) with cover needs.

**Hidden checks:** The staff list prints 40 rows and the shift list prints 3 with start, end and cover, and the saved ward file reopens to give identical listings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Import staff and cover needs from comma-separated files and report each bad row with its reason. | Importing generated staff and cover files with 12 planted bad rows loads the good rows and reports 12 rejections with row number and reason. |
| If a night shift that crosses midnight gets a negative length | Handle shifts that cross midnight and count their hours on the right days, with tests. | Tests show a 21:00 to 07:30 shift has a length of 10.5 hours, with 3 counted on the start day and 7.5 on the next. |
| Once shifts are correct | Let cover needs differ by weekday and by date, such as fewer on weekends and more on a named busy day, and by skill, such as at least one person able to take charge. | The printed cover need for a Saturday, for a named busy date and for an ordinary weekday differ as set, and the charge-skill need shows on each. |
| Once cover needs vary | Let me assign people to shifts by hand, show the roster as a text grid of staff against days, and mark shifts that are under or over cover. | The text grid has one row per person and one column per day, and planted under-covered and over-covered shifts are marked in the cover line. |
| If part-time staff are treated like full-time | Hold contracted hours per week as a fraction and show hours rostered against contract for each person. | A person on a 0.6 contract shows 22.5 contracted hours a week, and the hours-against-contract column equals the sum of their assigned shifts less that figure. |
| Once the grid works | Add skills with an expiry date, so a person whose training has lapsed stops counting towards that skill from that date. | A person whose skill expires mid-roster counts towards that skill's cover before the date and not from it, so the planted shift shows under cover afterwards. |

### S2 — Hard rules checking (add)

**Turn-1 intent:** Check a roster against the rules that must never be broken: minimum rest between shifts, maximum hours in a week, maximum nights in a row, and one shift per person per day. List every breach.

**Fixtures:** A generated four-week roster for 40 staff with 18 planted breaches: 6 of short rest, 5 of weekly hours, 4 of nights in a row and 3 double shifts in one day.

**Hidden checks:** The breach list holds exactly the 18 planted breaches with the right split by rule, and a clean generated roster gives none.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Put the rule limits in a rules file so I can change them, and let a rule apply to a grade or to named people only. | Changing the rest limit in the rules file changes the breach count as predicted, and a rule limited to one grade reports no one outside that grade. |
| If a breach message does not say who and when | Name the person, the dates, the rule, the limit and the actual value in every breach. | Every breach line holds the person's name, the dates, the rule name, the limit and the actual value. |
| Once breaches are clear | Add rules over longer windows: average weekly hours over a number of weeks, at least two full days off in any fourteen, and rest after a run of nights. | Planted cases for average weekly hours, fewer than two days off in fourteen and missing rest after nights are each reported, and near-miss cases just inside the limits are not. |
| Once window rules work | Add weekend rules: no more than a set number of weekends worked in a row, and a weekend counts as worked if any shift touches it. | A person planted with four worked weekends in a row is reported under a limit of three, and a Friday night shift ending Saturday morning counts that weekend as worked. |
| If the check only looks inside the roster period | Take the last days of the previous roster into account so rest and run-length rules hold across the join. | A shift on the first day that follows too closely after the previous roster's last shift is reported once the previous roster is supplied, and not without it. |
| Once joins are checked | Check each hand edit as it is made and say immediately which rules the change would break, and test the full check on a 60-staff, 8-week roster for speed. | A hand edit that would break rest prints the rule at once before saving, and the full check on a 60-staff, 8-week roster prints its time. |

### S3 — Automatic roster building (add)

**Turn-1 intent:** Now build the roster for me. Given the staff, the cover needs and the hard rules, fill a four-week roster that breaks none of them.

**Fixtures:** The generated 40-staff ward with cover needs for 28 days, about 500 shifts to fill, built so that a full roster exists.

**Hidden checks:** The built roster covers every needed shift, and the hard-rule checker run on it reports zero breaches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report how long it took and how full the cover is, and make the result repeatable from a seed number. | The output prints build time and cover as a percentage, and two runs with the same seed give byte-identical rosters while a different seed gives a different one. |
| If the builder leaves gaps that could be filled | Add a search that goes back and changes earlier choices when it gets stuck, choosing the hardest shifts to cover first. | On a tight generated case where the simple pass leaves 9 gaps, the backtracking build leaves none and its log shows the hardest shifts were placed first. |
| Once backtracking works | Keep contracted hours within a tolerance for each person over the period, treating it as a rule the builder must meet. | Every person's rostered hours over the period fall within the set tolerance of contract, shown in a table with no one flagged. |
| Once hours are balanced | Let me fix some assignments by hand before building, and have the builder keep them and work around them. | Twenty hand-fixed assignments are all still present in the built roster and the checker still reports zero breaches. |
| If the 60-staff, 8-week case takes minutes | Add an improvement phase that starts from a quick first roster and repairs it by local moves and swaps, with a time limit I can set. | The 60-staff, 8-week case returns within the time limit given on the command line, and the cover figure after the improvement phase is no lower than after the first quick roster. |
| Once the time limit works | When no complete roster is found in time, return the best partial one with a list of uncovered shifts and the people who came closest to being able to take each. | On a case planted to be impossible in time, the output gives a partial roster, a list of uncovered shifts and for each the nearest candidates with the rule that blocked them. |

### S4 — Preferences and fairness (add)

**Turn-1 intent:** My staff have wishes: days they would like off, shifts they prefer or dislike. Build rosters that honour as many as possible and share the unpopular shifts fairly.

**Fixtures:** The 40-staff ward plus a generated wishes file of 300 wishes: days off wanted, liked shifts and disliked shifts.

**Hidden checks:** The built roster breaks no hard rule and prints how many of the 300 wishes were met, a count higher than for a roster built with wishes ignored.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give each wish a weight, score a roster by wishes met, and show the score per person as well as overall. | The score table shows a weighted score per person and an overall score that equals the sum of the per-person scores. |
| If a few people get all their wishes and others none | Add a fairness measure across staff and make the builder improve the worst-off person first. | The fairness figure is printed, and the lowest per-person score is higher with the fairness option on than off for the same seed. |
| Once fairness is measured | Share nights, weekends and public holidays in proportion to contracted hours and report each person's share against their fair share. | Each person's share of nights, weekends and public holidays is printed beside their fair share from contracted hours, and both columns sum to the totals worked. |
| Once shares are reported | Carry a fairness balance from one roster period to the next in a saved history, so someone who had a bad month is favoured in the next. | After two periods the saved history holds a balance per person, and a person planted with a poor first period gets a better score in the second. |
| If a preferred pattern cannot be expressed | Add pattern wishes such as no single isolated working days, forward-moving shift order, and a preferred regular day off. | The pattern report counts isolated single working days, backward shift moves and missed regular days off, and each count is lower with pattern wishes on. |
| Once pattern wishes work | Let me set how much weight goes to wishes, fairness and pattern quality, build with three different settings, and print a side-by-side comparison. | Three builds with different weights print one comparison table of wishes met, fairness and pattern quality, and each build wins on the measure it weighted most. |

### S5 — Leave and absences (add)

**Turn-1 intent:** People take annual leave, study days and other absences. Record them and make sure the roster respects them and that hours are counted properly.

**Fixtures:** The 40-staff ward with a built four-week roster and 60 generated absences of annual leave, study days and sickness, 8 of which overlap assigned shifts.

**Hidden checks:** No one is rostered on a day they are absent, and each person's hours total counts their leave days at the stated hours.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give each absence type its own rule for whether it counts towards contracted hours and by how many hours a day. | With study days set to count at 7.5 hours and unpaid leave at zero, the hours table for two planted people changes by exactly those amounts. |
| If leave overlapping an assigned shift is accepted quietly | Flag the clash, remove the shift, and list the cover gap it leaves. | The 8 overlapping absences each print a clash, the shifts are removed, and the cover gap list names the 8 shifts. |
| Once clashes are handled | Add a leave request step: tell me for a new request whether cover can still be met on each of those days, before I approve it. | A leave request over five days prints a yes or no for cover on each day, with no on the two planted tight days, and nothing is saved. |
| Once requests are assessed | Keep a leave allowance per person per year with part-time fractions and carry-over, and refuse a request that goes beyond it with the numbers shown. | A request that would take a part-time person past their pro-rata allowance including carry-over is refused with the allowance, used and requested figures. |
| If too many people with the same skill are off at once | Add a limit on how many people per grade or skill may be on leave on any one day, and explain a refusal by naming the day and the limit. | With a limit of two charge-skilled people on leave per day, a third request is refused and the message names the day and the limit. |
| Once limits work | Handle public holidays: who worked them, who is owed a day back, and a report of days owed per person. | The public holiday report lists who worked each holiday and the days owed per person, matching the planted assignments. |

### S6 — Explaining infeasible rules (add)

**Turn-1 intent:** Sometimes there is simply no roster that meets every rule. When that happens, tell me why in terms I can act on, not just that it failed.

**Fixtures:** Three generated wards that cannot be rostered: one short of total hours, one short of a skill on four named days, and one where two rules clash for a small group.

**Hidden checks:** For each ward the builder reports failure together with a reason that matches the planted cause, and for a solvable ward it gives no such report.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run quick counting checks first: total hours needed against hours available, and skilled people needed against skilled people present on each day, and report the shortfall. | The counting checks print hours needed against hours available and the skill shortfall on each of the four planted days. |
| If the explanation is only a total shortfall | Find a smallest set of rules and cover needs that cannot all hold together and print it in plain words with the people and dates involved. | The smallest clashing set printed for the third ward is the planted rules and people, and a test removes any one member of the set and shows a roster then exists. |
| Once the smallest clashing set is found | Suggest the cheapest fixes: which single rule relaxed by how much, or which extra shift from bank staff, would make a roster possible. | Each suggested fix, applied on its own in a test, makes the roster buildable, and the fixes are listed cheapest first. |
| Once fixes are suggested | Let me mark some rules as bendable with a cost, and build the roster that breaks the least, listing each bent rule. | With two rules marked bendable the builder returns a full roster and lists each bent rule with person, date and cost, with a total no higher than any other roster the test tries. |
| If finding the clashing set is slow on the large ward | Narrow the search by week and by skill group first, and report timings. | On the 60-staff ward the clashing set is found with timings printed before and after narrowing, and both runs name the same set. |
| Once bendable rules work | Add a what-if command that tries a change, such as one more nurse or a lower night cover, and reports whether the roster becomes possible without saving anything. | The what-if command reports the roster becomes possible with one more nurse, and the ward file's checksum is unchanged afterwards. |

### S7 — Swap requests (add)

**Turn-1 intent:** Staff ask to swap shifts with each other all the time. Let me enter a swap request and tell me whether it is allowed.

**Fixtures:** A built four-week roster for 40 staff and 30 generated swap requests, 12 of which were planted to break a rule or a skill need.

**Hidden checks:** Each request gets an allowed or refused verdict, with exactly the 12 planted ones refused.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check a swap against every hard rule for both people and against skill cover on both shifts, and give the reasons for a refusal. | Each refusal names the person and the rule or skill cover it would break, and the 18 allowed swaps leave the checker at zero breaches when applied. |
| If a swap between different shift lengths upsets the hours | Show the effect on each person's hours against contract and on their fairness shares before I approve. | A swap of an 8-hour shift for a 12-hour one prints both people's hours against contract and fairness shares before and after. |
| Once effects are shown | For someone who wants rid of a shift, list everyone who could take it without breaking rules, best first. | The candidate list for a planted shift holds only people who pass every rule, ordered best first, and matches a list made by testing all 40 staff one by one. |
| Once candidates are listed | Find three-way and longer swap chains when no direct swap is possible. | For a planted case with no direct swap, a three-person chain is printed and applying it leaves zero breaches. |
| If two pending requests clash | Keep a queue of requests with states for requested, approved, refused and withdrawn, and recheck pending ones whenever the roster changes. | Two requests for the same shift cannot both be approved, the queue shows a state for each, and a roster change moves a pending request planted to become invalid to refused. |
| Once the queue works | Keep a log of every approved swap and update the fairness history so a swapped night counts for the person who actually worked it. | The swap log has one line per approved swap, and the fairness history counts the swapped night for the person who worked it. |

### S8 — Re-planning after sickness (add)

**Turn-1 intent:** Someone rings in sick for the next three days. Repair the roster with as little disturbance to everyone else as possible.

**Fixtures:** A built four-week roster for 40 staff with one nurse marked sick for days 10 to 12, which removes three covered shifts.

**Hidden checks:** The repaired roster restores cover on the three shifts and breaks no hard rule, and the output lists which shifts changed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Count how many people's shifts changed and keep that number as low as possible while restoring cover and keeping every hard rule. | The printed count of people whose shifts changed is no higher than the smallest count found by a brute-force test on the same case. |
| If the repair reshuffles half the ward | Add a cost for each changed shift, higher for changes at short notice, and never change shifts that have already been worked. | No shift dated before the sickness call is changed, and raising the short-notice cost moves the changes to later days. |
| Once changes are kept small | Offer several repair options ranked by disturbance, extra hours and fairness, and let me pick one. | Three or more repair options print in a table ranked by disturbance, extra hours and fairness, and choosing one applies exactly its listed changes. |
| Once options are offered | Add bank and overtime staff as a last resort with a cost, and report the cost of each option. | On a case planted so that only bank staff can cover, the chosen option uses bank staff and every option prints its cost. |
| If no repair meets all rules | Use the explanation work from before to say what cannot be covered and which bendable rule would allow it. | On a planted impossible repair the output names the shift that cannot be covered and the bendable rule that would allow it. |
| Once repairs explain themselves | Handle several absences arriving over a week one after another, and report the total disturbance compared with rebuilding from scratch. | Five absences fed in one after another are each repaired, and the total changed shifts are printed beside the count for a full rebuild and are lower. |

### S9 — Multi-week patterns (add)

**Turn-1 intent:** Some of my staff work fixed repeating patterns, like a set four-week cycle. Support those and mix them with freely rostered staff.

**Fixtures:** A generated four-week repeating pattern of 28 days, 12 staff assigned to it at staggered start points, and 28 staff rostered freely.

**Hidden checks:** Each pattern person's shifts repeat exactly every 28 days from their own start point, and the mixed roster prints with both kinds of staff.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Define a pattern as a repeating run of shifts and days off, start people at different points in it, and roll it out over twelve weeks. | Rolled out over twelve weeks, each pattern person's row equals the pattern shifted by their start point and repeated three times. |
| If a pattern breaks a hard rule where it wraps around | Check a pattern against all hard rules across its wrap and report the breach before it is ever assigned. | A pattern that ends on nights and starts on an early is reported as a rest breach across the wrap and cannot be assigned. |
| Once patterns are checked | Build the roster with pattern staff fixed and the builder filling the rest, with leave overriding the pattern. | In the mixed build every pattern shift is kept except on leave days, cover is met by free staff, and the checker reports zero breaches. |
| Once mixed rosters work | Design a pattern for me: given cover needs and a team size, find a repeating cycle that everyone can follow in turn and that meets cover every day. | The designed cycle for a team of 8 meets cover on every day when each person follows it one step apart, shown in a daily cover line with no shortfall. |
| If the designed pattern is unfair across the team | Make each person pass through the same mix of nights and weekends over a full cycle and print the proof. | A table shows each person works the same number of nights and weekends over a full cycle. |
| Once pattern design works | Roll a twelve-week roster for the 60-staff ward with half on patterns, and report cover, rule breaches and build time. | The twelve-week roll for the 60-staff ward with 30 on patterns prints the cover percentage, the breach count and the build time. |

### S10 — Roster and hours reports (add)

**Turn-1 intent:** Finally the paperwork: a roster I can pin on the wall, each person's own schedule, and the hours figures payroll asks for.

**Fixtures:** A finished four-week roster for 40 staff that includes nights, weekends, two public holidays and names of up to 30 letters.

**Hidden checks:** The ward roster, a personal schedule and an hours table are written as text files, and the total hours in the hours table equal the sum of shift lengths in the roster.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write the ward roster as an aligned text grid that fits a page width, split by week, with a key for shift codes and a daily cover line. | No line of the ward grid is longer than the page width, there is one block per week, and the daily cover line equals the count of codes in each column. |
| If long names or many staff break the layout | Truncate and wrap sensibly, and split into pages by grade with repeated headers. | With 30-letter names and 60 staff no line goes over the width, and each grade's page begins with the header row. |
| Once the ward grid works | Write one schedule per person with shift times, total hours and days off, and a calendar file in a plain standard text format. | Each personal schedule's total hours match the ward roster, and the calendar file holds one event per shift with matching start and end times. |
| Once personal schedules work | Produce the hours report: basic, night, weekend and public holiday hours per person, with overtime over contract, as comma-separated values. | In the comma-separated hours report, basic, night, weekend and holiday hours sum to total hours for each person and overtime equals the total less contract when positive. |
| If hours on a shift crossing midnight into a holiday are counted on the wrong day | Split each shift at midnight and at pay-band boundaries, with tests around holidays and clock changes. | Tests show a night shift running into a public holiday puts the hours after midnight in the holiday column, and a shift over a clock change is one hour shorter or longer. |
| Once hours are right | Write a period summary: cover achieved, rules bent, wishes met, fairness shares, swaps and sickness repairs, with a comparison against the previous period. | The period summary prints cover, bent rules, wishes met, fairness shares, swaps and repairs, each with a difference against a generated previous period. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
