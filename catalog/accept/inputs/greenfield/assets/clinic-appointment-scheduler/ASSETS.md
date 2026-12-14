# clinic-appointment-scheduler fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated clinic of 12 clinicians, 8 rooms and 6,000 patients, and a script of 60,000 book, move and cancel actions over 60 working days, of which 4,500 are built to clash, with the generator's answer for each action and the final list of appointments. |
| 2 | A generated clinic of 40 clinicians with two-week and four-week working patterns, 900 leave records, 25 rooms of 6 kinds across 3 sites, 30 appointment kinds with lengths, room needs and gaps, and a script of 120,000 booking requests with the generator's accept-or-refuse answer and reason for each. |
| 3 | A generated half-full book for 40 clinicians and 25 rooms over 8 weeks, 20,000 slot requests with preferences (site, days, mornings or afternoons, a named clinician), a batch of 6,000 requests to place at once, and 200 small batch problems whose best answer is known by trying every arrangement. |
| 4 | A generated 26 weeks with 9,000 patients joining waiting lists for 30 appointment kinds, 14,000 cancellations at varying notice, each patient's availability and notice needed, and the generator's record of who should be offered each freed slot and who accepts. |
| 5 | A generated book of 400,000 events; a damage tool that cuts, flips, repeats and reorders records from a seed; 80 generated malformed staff, room, rule and request files; 2,000 date cases around clock changes, leap days and year ends; and a separate plain checker that reads the text export of a book and tests every rule with simple loops. |
| 6 | A generated year of 250,000 appointments with arrival times, 21,000 no-shows whose chance depends on appointment kind, notice, weekday and the patient's own record in a way the generator knows, and 4,000 late arrivals; plus 500 generated sessions for testing overbooking against a rule on expected overrun. |
| 7 | Fifty saved books from the earlier sessions with the stored text of their day sheets, explanations, offers, waiting list output and reports, and a seeded script of 200,000 actions whose book file bytes were checksummed before the tidy-up. |
| 8 | A generated book of 3 sites, 40 clinicians, 25 rooms, 30,000 patients and 2,500,000 events over three years including arrivals and 60,000 no-shows, a batch of 20,000 requests, a waiting list of 12,000, and stored checksums of 5,000 slot search answers, the batch result, a week's overbooking allowances and 200 day sheets taken before any change. |
| 9 | A generated three years for 30,000 patients on 45 recall plans (single intervals, fixed series, and intervals that depend on the last result), with 140,000 recall events, 9,000 missed or moved appointments, and the generator's list of what is due for whom in every week; and for timing, the three-site book of 2,500,000 events from the speed work with its stored job times. |
| 10 | A generated three years for 3 sites with 750,000 appointments, session plans, waiting list joins and leaves, no-shows and recalls, the generator's utilisation and waiting figures per clinician, room, kind and month, and three what-if cases with known answers. |
