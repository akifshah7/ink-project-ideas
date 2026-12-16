# age-of-sail-fleet-battle-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated table of four ship classes, 100-gun first rate, 74-gun third rate, frigate and sloop, each with a speed curve by wind angle for three sail settings; a script of 300 turns of helm and sail orders for six ships; hand-worked tracks for three short cases of five turns each. |
| 2 | The four ship classes with gun decks by weight of shot, 32, 24, 18 and 9 pounders and short-range heavy guns; hit and damage tables as data files; 5,000 seeded one-on-one duels at set ranges and angles; three hand-worked broadsides with fixed dice. |
| 3 | Crew tables per ship class with seamen, gunners, marines and officers and quality grades from raw to crack; a morale event table as a data file; 4,000 seeded close actions between pairs of ships; a scripted boarding with fixed dice worked by hand. |
| 4 | Six generated scenario files from a 2 against 2 frigate action up to 27 ships against 33 in two columns against a line; an order script for each side of the largest scenario covering 120 turns; a log of that battle of about 3 MB. |
| 5 | Sixty damaged or truncated logs and saves, 40 malformed scenario and order files, extreme scenarios (one ship, 200 ships, dead calm for the whole battle, a storm, every ship starting entangled, a fleet with no crew quality given), and 500 seeded battles each run twice. |
| 6 | A generated signal book of 60 numbered signals as a data file; the largest scenario with frigates posted to repeat signals; a scripted battle in which the flagship is wrapped in smoke from turn 20; 1,000 seeded runs of a line of 12 ordered to tack in succession. |
| 7 | The 500 seeded battle logs saved before the session, the six scenarios' saved turn reports, and the complete test suite. |
| 8 | The six scenarios plus four new ones built to favour different plans; three admiral temperaments as data files, cautious, orthodox and aggressive; 2,000 seeded computer-against-computer battles; a fixed-rule opponent from the duel session as the baseline. |
| 9 | 200 seeded computer-against-computer runs of the 60-ship scenario for the first measurement and 3,000 for the last, with logs kept in memory and discarded and only a summary of under 1 MB written; the 500 saved battle logs for comparison. |
| 10 | The four ship classes extended to eight with crew quality grades; 3,000 seeded computer battles per candidate scenario run through the fast batch runner; a set of 12 generated scenarios at 500, 1,000 and 2,000 points a side. |
