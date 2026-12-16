# medication-interaction-and-dispensing-checker fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded generator that writes an invented formulary of 3,000 products over 900 ingredients and 120 classes (about 1 MB) with made-up names, and 50,000 prescription lines (about 4 MB) in the shorthand with the expected single dose, daily dose per ingredient and total quantity computed by the generator in exact fractions. |
| 2 | A generated interaction table of 20,000 entries (ingredient pairs, ingredient to class, class to class) with four severities; 4,000 patient files with 3 to 25 active prescriptions each (about 5 MB); and 20,000 new prescriptions with the expected interaction and duplication findings computed by the generator by brute force over ingredient pairs. |
| 3 | Dose rules for 900 ingredients (about 6,000 rule rows); 10,000 generated patients from newborn to 98 years with weight, height, sex and a kidney blood result with its date; 40,000 prescriptions with the expected verdict and limit computed by the generator in exact fractions; and 60 hand-worked cases. |
| 4 | 20,000 patients with 200,000 active prescriptions generated in memory from a seed; the 3,000-product formulary, 20,000-entry interaction table and 6,000 dose rule rows; and the saved findings of the earlier sessions with checksums. |
| 5 | Allergy and condition records for the 10,000 patients, with 2,500 planted allergy conflicts (direct, cross-sensitivity, inactive ingredient) and 2,000 planted condition conflicts; cross-sensitivity groups and condition rules in table files; and 30,000 prescriptions with the generator's expected findings and expected top-ranked finding. |
| 6 | A boundary generator producing 60,000 prescriptions in memory that sit on, just under and just over every band edge in the dose rules; a mangler producing 20,000 damaged formulary, table, patient and prescription inputs in memory; and an independent plain checker of about 250 lines sharing no code with the main one. |
| 7 | Generated stock of 3,000 products in 9,000 lots across 4 locations kept in a stock file; a scripted fortnight of 30,000 dispensing events (supplies, part supplies, repeats, returns, expired-stock removals, deliveries) with the expected stock by lot and the expected controlled register after every day, from the generator. |
| 8 | Equivalence data for the 3,000 products (same ingredient, strength, form and release type, plus a not-interchangeable flag on 150 of them); a scripted week of 8,000 supply requests of which 1,500 hit an empty shelf; and 3,000 scripted override decisions by 20 named staff with roles, with the expected journal contents. |
| 9 | The 4,000 patient files, the stock file and the saved reasons from forced supplies of the earlier sessions; the scripted dispensing fortnight and override week to replay on the new footing; and the expected patient lists, stock by lot and register from before the change. |
| 10 | Forty saved sample runs covering shorthand reading, interactions, dose limits, allergies, ranking, dispensing, substitution, overrides and the journal conversion, with checksums of every output and of the journals, taken before the tidy-up. |
