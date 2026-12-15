# plain-text-accounting-ledger — Plain-text accounting ledger

## Persona

Freelancer who tries each change on a realistic year of bookkeeping, valued with real published exchange rates, and reports what happened.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The folder starts as a Cargo binary with src/main.rs and one test. The program is called books, and its first smoke check reads a two-entry journal written inside the test and prints the entry count and a total of exactly 0.00. Use only the Rust standard library, no outside crates and no network access. The folder samples/ecb-rates/ already holds real data: the European Central Bank's daily euro reference exchange rates from 1999 on. Generated journals, statements, budgets and report output go in scratch/, which is not kept in the repository.

## Product thinking

I am a freelancer and I keep my books in plain text files, so I need a command-line tool that reads them and gives me balances, budgets and reports I can trust. The hard parts are exactness and time: amounts must never pick up rounding errors, foreign-currency invoices change value between the day I bill and the day I am paid, bank statements never quite match what I typed, and a closed year must not change afterwards. I need a journal format with clear error messages, an accounts tree, several currencies with gains and losses, budgets, recurring entries, statement import with matching, balance assertions, period closing, a set of reports, and a yearly archive with an audit trail.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Journal file format** (add) | I'm writing a plain-text accounting ledger in Rust called books, a command-line tool that reads bookkeeping kept in plain text files and gives balances, budgets and reports. The books are written as dated entries in a text file: a date, a description, and two or more lines each naming an account and an amount, which must add up to zero. Read that file, and make a sample year of about 800 entries for a freelancer so we have something to test with. | The read command reports 800 entries and the total of all amounts is exactly zero, with first and last dates inside the sample year. | A generated journal of 800 dated entries over one year for a freelancer, across 30 accounts, each entry with two to four lines that sum to zero. | See S1 | None new |
| 2 | **Balances and accounts tree** (add) | Account names have levels, like expenses, then office, then software. Show me balances as a tree with subtotals, and a register of every line in one account with a running balance. | The tree printout shows each parent's subtotal equal to the sum of its children and a grand total of zero, and the register for one account ends at the same balance the tree shows for it. | A generated journal of 400 entries across 35 accounts in three levels under five top-level names. | See S2 | None new |
| 3 | **Multiple currencies** (add) | Some clients pay me in other currencies. Let amounts carry a currency, let an entry convert between two at a stated rate, and keep a separate balance for each currency. My home currency is the euro, and the real daily rates are in samples/ecb-rates/, so use those wherever a rate has to be looked up. | The balance report shows a separate figure per currency for each account, every conversion entry balances at its stated rate, each currency's totals match a test's own sums, and the tool reports how many days and currencies it read from the real table, equal to a plain count of the table's rows and columns. | samples/ecb-rates/: the real daily euro reference rate table from 1999 on, one row per working day and one column per currency, with its gaps left in. Plus a generated journal of 300 entries in euros and two other currencies from that table, with 40 conversion entries each stating a rate, for the exact checks. | See S3 | None new |
| 4 | **Speed pass on reading and rate lookups** (optimise) | Before more features go on top, do a speed pass on the two things every command does: reading the journal and looking up rates. Take a ten-year journal of 100,000 entries in four currencies and the whole real rate history in samples/ecb-rates/, time the balance tree, a register and the valued balance report, tell me where the time goes, then make them clearly faster. I want the times before and after, and every figure must be the same to the last digit. | The reply says where the time went, prints the time for reading and for each of the three reports before and after with the later figures clearly lower, and all three report files are byte-identical to the kept ones. | samples/ecb-rates/: the whole real daily rate table from 1999 on, turned into a price file. Plus a generated journal of 100,000 entries over ten years in four currencies, with the balance tree, one register and the valued balance report from the code as it stands kept in scratch/ for comparison. | See S4 | None new |
| 5 | **Budgets and recurring entries** (add) | I want to plan my spending and stop retyping what repeats. Let me write budget amounts per account per month in a file and compare them with what actually happened. And let me write a rule once with a schedule (rent, subscriptions, a retainer invoice) and have the tool create the entries. | The comparison lists budget and actual for each account and month with the three overspent accounts showing actual above budget, and the tool creates the expected number of recurring entries for the year (for example 12 for the monthly rent), each balanced and dated to its schedule. | A generated budget file with monthly amounts for 15 expense accounts over 12 months and a matching journal of 500 entries with three accounts overspent, plus a generated rules file with 6 recurring rules (rent, three subscriptions, a retainer invoice, a quarterly payment) and a one-year date range. | See S5 | None new |
| 6 | **Import and matching of statement files** (add) | My bank gives me statement files as tables of date, description and amount. Read one of those, turn the rows into journal entries, and work out which rows I have already recorded. | The import reports 70 rows as already recorded and 50 as new, adds 50 balanced entries, and the bank account's balance then equals the statement total. | A generated bank statement table of 120 rows (date, description, amount) and a journal that already holds entries for 70 of those rows. | See S6 | None new |
| 7 | **Hardening round** (reliability) | These are my real books, so before the tool starts locking periods, go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with what it reads: go through every way a journal, an accounts file, a price file, a budget file, a rules file, an import profile and a statement can be malformed (empty, cut off halfway, a date that does not exist, an amount with two decimal marks, a currency with no amount, a file that includes itself) and make sure each gives a clear message with file and line, never a crash and never a changed journal. Use the real rate table in samples/ecb-rates/ as well, since it has gaps of its own. Tell me what you found. | Every damaged file ends with a message naming the file and line and a non-zero exit, the journal is byte-for-byte unchanged after each, and the reply lists each fault found with the test added for it. | samples/ecb-rates/: the real daily rate table from 1999 on with its weekends, holidays and empty cells, used to check every lookup. Plus a generated folder scratch/broken/ of at least 80 damaged files, about a dozen for each of the seven kinds of file, each made from a good file by one named kind of damage. | See S7 | None new |
| 8 | **Assertions and period closing** (add) | I want the books to check themselves and then stay put. Let me write "on this date this account's balance is this much" in the journal and have the tool fail loudly when it is not true. And at the end of a period let me lock it: close a month or a year, check that everything balances, move income and expenses into equity, and refuse later edits to that period. | With the wrong assertion in place the tool exits with a failure code and names it by file and line while the other 5 pass; once it is corrected, closing January succeeds and moves that month's income and expense totals into equity, and a later attempt to add or change a January entry through the tool is refused. | A generated journal of 600 entries covering January to June, all balanced, with income and expense activity in every month and 6 month-end balance assertions on the bank account, one of them deliberately wrong by 45.00. | See S8 | None new |
| 9 | **Tidy-up of everything that writes to the books** (refactor) | Last I want reports, a yearly archive and a trail of every change the tool makes. The trail will be hard as things stand: by now the formatter, the rename command, the recurring run, the import, the closing entry and reopening each change journal files, and I expect each does it in its own way. Tidy that. Every change the tool makes to a file should be described first as a small record (which file, which lines, what they become, which command asked) and applied through one place that writes safely; and reading should likewise give every command the same loaded set of books, not a private walk through the files. No output and no file the tool writes may differ. Bring the notes on how the program is organised up to date. | The whole test suite passes, the same 40 jobs give byte-identical files and printed output before and after the tidy-up, and a test asks for a rename as change records without applying them and sees exactly the lines the command prints as about to change. | A generated folder scratch/before/ holding 40 saved sample jobs made with the code as it stands: for each, the starting journal files, the command run (format, rename, recurring, import, close, reopen, and every report so far) and the resulting files and printed output. | See S9 | None new |
| 10 | **Reports, year archive and audit trail** (add) | Give me the reports an accountant asks for (an income statement, a balance sheet and a cash flow report for any period, in euros at the real rates in samples/ecb-rates/) and then make the books durable. At year end, archive the closed year into its own folder with every report, start the new year from opening balances, and keep a trail of every change made through the tool. | For a chosen quarter the income statement's net figure equals the change in equity on the balance sheet, the balance sheet balances, the cash flow total equals the change in bank balances, and one foreign balance on the sheet equals its amount valued at the closing day's real rate as worked separately in a test; the archive folder holds the year's journal and one file per report, the new-year journal starts with an opening balances entry, and the trail file lists the archive step. | samples/ecb-rates/: the real daily rate table, used as the price file for valuing in euros. Plus a generated two-year journal of 1,500 entries with income, expenses, assets and liabilities in three currencies from that table, its first year closed and ready for archiving. | See S10 | None new |

## Session plans

### S1 — Journal file format (add)

**Turn-1 intent:** I'm writing a plain-text accounting ledger in Rust called books, a command-line tool that reads bookkeeping kept in plain text files and gives balances, budgets and reports. The books are written as dated entries in a text file: a date, a description, and two or more lines each naming an account and an amount, which must add up to zero. Read that file, and make a sample year of about 800 entries for a freelancer so we have something to test with.

**Fixtures:** A generated journal of 800 dated entries over one year for a freelancer, across 30 accounts, each entry with two to four lines that sum to zero.

**Hidden checks:** The read command reports 800 entries and the total of all amounts is exactly zero, with first and last dates inside the sample year.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report every mistake with file and line: an entry that does not balance, a bad date, an amount that cannot be read, an entry with only one line. Keep reading so I see them all. | A copy of the journal with 8 planted faults (two of each kind) prints 8 messages, each with file name and the right line number, in one run. |
| With mistakes reported by line | Keep amounts exact, with no rounding drift, for any number of decimal places, and let one line per entry leave its amount blank to be filled in. | An entry with amounts to eight decimal places sums to exactly zero, 10,000 additions of 0.1 give exactly 1,000, and a blank line amount is filled with the balancing figure. |
| Now that blank amounts are filled in | Add comments, tags on entries and lines, a cleared or pending mark, and an optional reference number. | A dump of parsed entries shows comments, entry and line tags, the cleared or pending mark and the reference number for a test entry that carries all of them. |
| Given tags and marks that are read | Let a journal include other files, by pattern too (one file per month), and explain a missing file or two files that include each other. | A main file including twelve monthly files by pattern reads 800 entries, and a missing file and a two-file loop each get a message naming the files. |
| As soon as includes work | Add a formatter that rewrites a journal with aligned amounts and consistent dates without changing its meaning, and prove the meaning is unchanged. | The formatted file has amounts in one column and one date style, and the balances of every account are equal before and after formatting. |
| Should a 100,000-entry journal read slowly | Speed up reading and report the time before and after. | A generated 100,000-entry journal prints read times before and after, the later lower, with the same entry count and totals. |

### S2 — Balances and accounts tree (add)

**Turn-1 intent:** Account names have levels, like expenses, then office, then software. Show me balances as a tree with subtotals, and a register of every line in one account with a running balance.

**Fixtures:** A generated journal of 400 entries across 35 accounts in three levels under five top-level names.

**Hidden checks:** The tree printout shows each parent's subtotal equal to the sum of its children and a grand total of zero, and the register for one account ends at the same balance the tree shows for it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Add an accounts file that declares each account with its kind (asset, liability, income, expense, equity), and warn about any account used but not declared, suggesting the nearest name. | With an accounts file of 34 of the 35 accounts, the one undeclared account is warned about with its line and the nearest declared name. |
| When undeclared accounts are caught | Add filters to the balance and register commands: date range, account pattern, tag, description text, cleared lines only. | Each filter (date range, pattern, tag, description text, cleared only) gives a register whose line count matches a test's own count over the generated data. |
| With filters working | Add depth limits, hiding of zero balances, a flat list instead of a tree, and sorting by amount. | Depth 2 shows only two levels with the same top totals, zero balances disappear when hidden, the flat list has one row per account, and sorting by amount is in order. |
| Provided the display options work | Add balances by period: one column per month or quarter for the year, with totals across and down. | The monthly table has 12 columns, each row's across total equals the yearly balance, and each column's down total matches the tree for that month. |
| After monthly columns add up | Check the basic equation each time (assets equal liabilities plus equity plus income less expenses) and report the difference if it ever fails. | The equation check prints a difference of zero on the sample and a non-zero difference on a test where one account's kind is set wrong. |
| Assuming the equation holds | Add account aliases and a rename command that rewrites an account name through every included file safely, showing what will change first. | The rename command first prints every line it will change across included files, then applies it, and the old name appears nowhere while balances are unchanged. |

### S3 — Multiple currencies (add)

**Turn-1 intent:** Some clients pay me in other currencies. Let amounts carry a currency, let an entry convert between two at a stated rate, and keep a separate balance for each currency. My home currency is the euro, and the real daily rates are in samples/ecb-rates/, so use those wherever a rate has to be looked up.

**Fixtures:** samples/ecb-rates/: the real daily euro reference rate table from 1999 on, one row per working day and one column per currency, with its gaps left in. Plus a generated journal of 300 entries in euros and two other currencies from that table, with 40 conversion entries each stating a rate, for the exact checks.

**Hidden checks:** The balance report shows a separate figure per currency for each account, every conversion entry balances at its stated rate, each currency's totals match a test's own sums, and the tool reports how many days and currencies it read from the real table, equal to a plain count of the table's rows and columns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Add a price file of dated exchange rates and a command that turns the real table in samples/ecb-rates/ into one. Then report balances valued in euros at a chosen date, noting any amount that has no rate available. | The converted price file holds one rate for every cell of the real table that carries a figure, a number that a plain count of filled cells also gives; balances valued at a chosen date equal amount divided by that day's rate in a test; and an amount in a currency with no rate is listed separately. |
| With valued balances printing | Track what each foreign holding cost me, and when I convert or spend it work out the gain or loss, oldest holding first, and post it to a gains account. | A test with two purchases of foreign money at different rates and one sale posts a gain equal to the hand-worked oldest-first figure to the gains account. |
| After gains are worked out | Add unrealised gains: the change in value of what I still hold between two dates, in a report that does not alter the journal. | The unrealised gains report between two dates matches holdings times the rate change, and the journal file's contents are unchanged afterwards. |
| Now that unrealised gains are reported | Handle each currency's own number of decimal places, round conversions by a stated rule, and send any leftover cent to a rounding account, never losing it. | A currency with no decimal places shows whole numbers, a conversion's rounding follows the stated rule, and the leftover cent lands in the rounding account so the entry still sums to zero. |
| When rounding is accounted for | Fill in rate gaps, which the real table has on every weekend and holiday: use the latest earlier rate, go through the euro when two foreign currencies have no direct rate, and say which was used. | A lookup on a Sunday prints the Friday rate and its date, a rate between two foreign currencies prints that it went through the euro and equals one real rate divided by the other, and a date before a currency first appears in the table is reported as having no rate. |
| Provided gap filling says which rate it used | Track foreign invoices from billing to payment: mark an entry as an invoice in a foreign currency, match the later payment to it, and report the gain or loss in euros between the two days using the real rates. | For a generated set of 20 invoices and payments the reported gain or loss on each equals the invoice amount valued at the two days' real rates and subtracted, worked separately in a test, and unpaid invoices are listed with their value today. |

### S4 — Speed pass on reading and rate lookups (optimise)

**Turn-1 intent:** Before more features go on top, do a speed pass on the two things every command does: reading the journal and looking up rates. Take a ten-year journal of 100,000 entries in four currencies and the whole real rate history in samples/ecb-rates/, time the balance tree, a register and the valued balance report, tell me where the time goes, then make them clearly faster. I want the times before and after, and every figure must be the same to the last digit.

**Fixtures:** samples/ecb-rates/: the whole real daily rate table from 1999 on, turned into a price file. Plus a generated journal of 100,000 entries over ten years in four currencies, with the balance tree, one register and the valued balance report from the code as it stands kept in scratch/ for comparison.

**Hidden checks:** The reply says where the time went, prints the time for reading and for each of the three reports before and after with the later figures clearly lower, and all three report files are byte-identical to the kept ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the first before and after times reported | Make rate lookups quick against the full real history: sort the rates once per currency and find the latest rate on or before a date without walking the list, including on weekends and through the euro. | Lookups for every currency on 10,000 chosen dates return the same rate and source date before and after, and the time for the valued report is printed with the later figure lower. |
| Once lookups no longer walk the list | Measure memory for the 100,000-entry journal, say what an entry, a line and an account name each cost, and bring it down, for example by storing each account name and currency once. | Peak memory while printing the balance tree is given before and after with the later figure lower, and the three report files are unchanged. |
| Should reading still be the largest share | Speed up reading itself: dates, amounts with many decimal places and account names should each be read in one pass over the line, with exactness untouched. | The read time for the 100,000-entry journal is printed before and after with the later lower, the entry count and the total of zero are the same, and the 10,000 additions of 0.1 still give exactly 1,000. |
| After reading is quick | Look at a journal split into 120 monthly files pulled in by pattern, and at reports limited to one month or one account: neither should cost as much as reading and summing everything. | Times for the split journal and for a one-month register are printed before and after with the later figures lower, and their output equals that from the single-file journal. |
| Given report files that still match the kept ones | Speed up the gains work over ten years of foreign holdings, where oldest-first matching can grow slow as holdings pile up, and keep every posted gain the same. | The gains report over the ten-year journal prints its time before and after with the later lower, and every gain line is identical. |
| Before moving on, provided no figure has shifted | Add a timing command that runs a fixed set (read, tree, register, valued report, gains) on a 20,000-entry journal and prints each time, plus a test that fails when any of those outputs changes. | The timing command prints five times and a checksum of the outputs, and the test compares that checksum with a stored value. |

### S5 — Budgets and recurring entries (add)

**Turn-1 intent:** I want to plan my spending and stop retyping what repeats. Let me write budget amounts per account per month in a file and compare them with what actually happened. And let me write a rule once with a schedule (rent, subscriptions, a retainer invoice) and have the tool create the entries.

**Fixtures:** A generated budget file with monthly amounts for 15 expense accounts over 12 months and a matching journal of 500 entries with three accounts overspent, plus a generated rules file with 6 recurring rules (rent, three subscriptions, a retainer invoice, a quarterly payment) and a one-year date range.

**Hidden checks:** The comparison lists budget and actual for each account and month with the three overspent accounts showing actual above budget, and the tool creates the expected number of recurring entries for the year (for example 12 for the monthly rent), each balanced and dated to its schedule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Print a budget report: budget, actual, difference and percent used for each account, with subtotals up the tree and overspent lines flagged. | The budget report has budget, actual, difference and percent columns, subtotals that equal the sum of child rows, and a flag on each overspent line. |
| With the budget report printing | Add rules for unspent money: for each account either carry the remainder into next month or reset it, and show the carried amounts. | An account set to carry shows last month's remainder added to this month's budget, and one set to reset shows the plain monthly amount. |
| After carry-over works | Add envelope budgeting: income is shared out to categories as it arrives, I can move money between envelopes, and an envelope can never be spent below zero without a warning. | Envelope balances after a month equal income shared out plus moves in less spending, and an entry that overdraws an envelope prints a warning naming it. |
| Now that envelopes are enforced | Support real schedules: every month on the last day, every two weeks, the first working day, quarterly, with an end date or a number of times, and print the next twelve dates for any rule. | The next-twelve-dates command for each schedule kind prints dates that match a hand-written list, and rules with an end date or count stop on time. |
| When the schedule dates are right | Handle awkward dates: the 31st in short months, the 29th of February, weekends moved to the next working day using a holidays file. | A rule on the 31st gives the last day in short months, one on 29 February gives the stated fallback in other years, and weekend or holiday dates move to the next working day. |
| Provided awkward dates are handled | Write the created entries into the journal up to a chosen date, each marked with the rule that made it, and never create the same one twice when run again. | Created entries in the journal each carry the rule's name, and a second run to the same date adds zero entries and leaves the file unchanged. |

### S6 — Import and matching of statement files (add)

**Turn-1 intent:** My bank gives me statement files as tables of date, description and amount. Read one of those, turn the rows into journal entries, and work out which rows I have already recorded.

**Fixtures:** A generated bank statement table of 120 rows (date, description, amount) and a journal that already holds entries for 70 of those rows.

**Hidden checks:** The import reports 70 rows as already recorded and 50 as new, adds 50 balanced entries, and the bank account's balance then equals the statement total.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Add import profiles per bank in a settings file: which column is which, the date format, the decimal mark, whether money out is a negative number or a separate column, and rows to skip. | Two generated statements in different layouts (column order, date format, decimal mark, separate money-out column, header rows) import to the same entries using their profiles. |
| With two different statement layouts importing | Match rows to existing entries by amount and nearby date with a tolerance, report matched, new and unsure rows, and never import the same row twice. | With dates shifted up to two days, the report splits rows into matched, new and unsure with counts summing to 120, and a second import adds nothing. |
| As soon as duplicates are avoided | Add rules that choose the other account from the description, with patterns in a file, and list the rows that matched no rule. | A rules file of 10 patterns assigns accounts to matching rows, and the rows matching no rule are listed with their row numbers. |
| Where rules assign accounts | Learn from my past entries: suggest an account for unmatched rows from similar descriptions already in the journal, with a confidence figure. | Each unmatched row gets a suggested account and a confidence between 0 and 1, and rows with descriptions copied from past entries get the past account. |
| After suggestions come with a confidence figure | Add reconciliation: given the statement's closing balance, mark matched entries as cleared and explain any difference by listing the candidates. | With the right closing balance matched entries are marked cleared, and with a balance off by one row's amount the output lists that row among the candidates. |
| Whenever a damaged statement file is given | Explain exactly which row and column is wrong, import nothing from that file, and leave the journal untouched. | A statement with a bad amount in row 57 prints row 57 and the column name, adds no entries, and the journal file is byte-for-byte unchanged. |

### S7 — Hardening round (reliability)

**Turn-1 intent:** These are my real books, so before the tool starts locking periods, go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with what it reads: go through every way a journal, an accounts file, a price file, a budget file, a rules file, an import profile and a statement can be malformed (empty, cut off halfway, a date that does not exist, an amount with two decimal marks, a currency with no amount, a file that includes itself) and make sure each gives a clear message with file and line, never a crash and never a changed journal. Use the real rate table in samples/ecb-rates/ as well, since it has gaps of its own. Tell me what you found.

**Fixtures:** samples/ecb-rates/: the real daily rate table from 1999 on with its weekends, holidays and empty cells, used to check every lookup. Plus a generated folder scratch/broken/ of at least 80 damaged files, about a dozen for each of the seven kinds of file, each made from a good file by one named kind of damage.

**Hidden checks:** Every damaged file ends with a message naming the file and line and a non-zero exit, the journal is byte-for-byte unchanged after each, and the reply lists each fault found with the test added for it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every damaged file gets a clear message | Check exactness against an independent way of doing the sums: inside the tests, add up 200 generated journals a second time in whole smallest units with plain long arithmetic, with amounts of up to twelve decimal places and thirty digits, conversions and rounding included, and compare every balance. | The reply states how many of the 200 journals agreed at first, explains each difference, and the final run shows every account balance in every currency equal between the two methods. |
| With the two ways of adding up in agreement | Check rate lookups on the real table against a separate plain reader written in the tests: for every calendar day from the table's first date to its last and every currency, the tool must return that day's figure or the latest earlier one, and turning the price file back into a table must give the same figures cell for cell. | The comparison covers every day and currency with zero differences, the round trip from table to price file and back gives equal figures in every filled cell, and the reply lists any fault found on the way, such as a currency that starts late or stops. |
| Next, with every lookup confirmed | Test interrupted writes: stop the program at many points while the formatter, the rename command, the recurring run and an import are rewriting journal files, and make sure each file left on disk is either the old one or the complete new one. | A test cutting each of the four kinds of write at 50 points always finds every file equal to its old or its complete new contents, and running the command again finishes the job with nothing created twice. |
| Should any size or edge make it fall over | Push the sizes and edges: an empty journal, one entry, a million entries, an account name 500 letters long, an account tree 200 levels deep, an entry with 5,000 lines, dates in the years 1 and 9999, a statement of 200,000 rows. | Each of the eight cases finishes or is refused with a clear message, and the reply gives the time and peak memory for the large ones. |
| Given clean results at every size tried | Check the calendar work against an independent count of days: for every schedule kind over forty years, including leap years, the 29th of February, month ends and a holidays file, compare the dates created with a plain day-by-day walk written in the tests. | Every schedule kind gives the same dates as the day-by-day walk over the forty years, and the reply lists any that differed at first with the fix. |
| Before closing goes in | Try to make import record something twice or lose a row: the same statement imported twice, in two overlapping halves, with rows in reverse order, with two rows identical in date, text and amount, and with dates at the very edge of the matching tolerance. | In each of the five cases the bank account's balance equals the statement total afterwards and the counts of matched, new and unsure rows sum to the row count, with a test for each case. |

### S8 — Assertions and period closing (add)

**Turn-1 intent:** I want the books to check themselves and then stay put. Let me write "on this date this account's balance is this much" in the journal and have the tool fail loudly when it is not true. And at the end of a period let me lock it: close a month or a year, check that everything balances, move income and expenses into equity, and refuse later edits to that period.

**Fixtures:** A generated journal of 600 entries covering January to June, all balanced, with income and expense activity in every month and 6 month-end balance assertions on the bank account, one of them deliberately wrong by 45.00.

**Hidden checks:** With the wrong assertion in place the tool exits with a failure code and names it by file and line while the other 5 pass; once it is corrected, closing January succeeds and moves that month's income and expense totals into equity, and a later attempt to add or change a January entry through the tool is refused.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | When an assertion fails show the expected amount, the actual amount, the difference, and the entries since the last assertion that passed. | The failure message prints expected, actual and a difference of 45.00, followed by the entries dated after the last passing assertion. |
| With failures showing the entries | Add a strict mode: undeclared accounts, undeclared currencies, entries dated in the future and entries out of date order all become errors. | In strict mode a journal with an undeclared account, an undeclared currency, a future date and an out-of-order entry reports four errors, and passes without strict mode. |
| After strict mode works | Add a check command for likely mistakes: probable duplicate entries, an amount with its digits swapped compared with a statement, an expense with the wrong sign. | The check command finds three planted cases (a duplicate entry, an amount with swapped digits against a statement, an expense with the wrong sign), each with its line. |
| Now that likely mistakes are found | Create the closing entry and the opening balances for the next period, and show that the reports before and after closing agree. | The closing entry and next-period opening balances are written, and the balance sheet figures printed before and after closing are equal. |
| Given closing entries that agree | Record a fingerprint of the closed period so that any later change to an entry in it is detected and named. | After one amount in the closed month is changed by hand, the verify step reports a fingerprint mismatch and names the changed entry. |
| When changes to a closed period are detected | Allow corrections the proper way: a dated adjusting entry in the open period that points back to the original, never an edit of closed history. | An adjusting entry dated in the open month carries a pointer to the original entry's reference, and the closed month's fingerprint still verifies. |

### S9 — Tidy-up of everything that writes to the books (refactor)

**Turn-1 intent:** Last I want reports, a yearly archive and a trail of every change the tool makes. The trail will be hard as things stand: by now the formatter, the rename command, the recurring run, the import, the closing entry and reopening each change journal files, and I expect each does it in its own way. Tidy that. Every change the tool makes to a file should be described first as a small record (which file, which lines, what they become, which command asked) and applied through one place that writes safely; and reading should likewise give every command the same loaded set of books, not a private walk through the files. No output and no file the tool writes may differ. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated folder scratch/before/ holding 40 saved sample jobs made with the code as it stands: for each, the starting journal files, the command run (format, rename, recurring, import, close, reopen, and every report so far) and the resulting files and printed output.

**Hidden checks:** The whole test suite passes, the same 40 jobs give byte-identical files and printed output before and after the tidy-up, and a test asks for a rename as change records without applying them and sees exactly the lines the command prints as about to change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once all 40 jobs match byte for byte | Give the side files one shared reader: accounts, prices, budgets, recurring rules, import profiles, matching rules and my own checking rules should all be read by the same piece that tracks file and line and builds the messages. | The messages for the 80 damaged files from the hardening round are byte-identical before and after, and the reply gives the line count of the readers before and after. |
| With one reader for the side files | Make every printed table go through one table writer: columns with a kind (text, amount, percent, date), alignment and widths worked out in one place, totals rows marked, so that a new report is a list of rows and nothing more. | The balance tree, monthly columns, budget report, register and health report are byte-identical before and after, and a test builds a made-up three-column report from rows alone. |
| Next, provided the printed tables are unchanged | Give the choosing of entries one home: date range, account pattern, tag, description, cleared mark, currency and period as one filter that every command accepts in the same words. | Each filter gives the same line counts as before on the generated data for balance, register and budget commands, and the help text for the filter words is the same under every command. |
| Should any sum still be done in two places | Look for sums done twice, such as valuing at a date in the balance report and in the gains report, or an account's total in the tree and in the assertions, and leave each with one home. | The reply lists each doubled sum and where it now lives, and the 40 jobs stay byte-identical. |
| After the doubled sums are gone | Arrange the tests to match: helpers that write a small journal and its side files into a fresh folder in one line, tests grouped by area, each able to run alone, and the 40 saved jobs kept as a standing check. | The same number of tests or more run as before, one command compares all 40 saved jobs and prints 40 matches, and the reply gives the test counts before and after. |
| Before reports and the archive go in | Write the notes on how the program is organised: how the books are loaded, the filter, the table writer, the change records and the safe write, with a short recipe for adding a new command that changes the journal. | The notes name every source file with one line on what it owns, and following the recipe in a test adds a made-up command that tags entries and whose changes pass through the single write route. |

### S10 — Reports, year archive and audit trail (add)

**Turn-1 intent:** Give me the reports an accountant asks for (an income statement, a balance sheet and a cash flow report for any period, in euros at the real rates in samples/ecb-rates/) and then make the books durable. At year end, archive the closed year into its own folder with every report, start the new year from opening balances, and keep a trail of every change made through the tool.

**Fixtures:** samples/ecb-rates/: the real daily rate table, used as the price file for valuing in euros. Plus a generated two-year journal of 1,500 entries with income, expenses, assets and liabilities in three currencies from that table, its first year closed and ready for archiving.

**Hidden checks:** For a chosen quarter the income statement's net figure equals the change in equity on the balance sheet, the balance sheet balances, the cash flow total equals the change in bank balances, and one foreign balance on the sheet equals its amount valued at the closing day's real rate as worked separately in a test; the archive folder holds the year's journal and one file per report, the new-year journal starts with an opening balances entry, and the trail file lists the archive step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add comparison columns: this period against the last and against the same period a year ago, with the change and percent, and by month across the year. | The comparison report has columns for this period, last period and a year ago with change and percent, and the monthly columns sum to the year. |
| With comparison columns printing | Add a report per client and per project from tags: income, direct costs and margin, with untagged amounts shown on their own line. | The client and project report shows income, direct costs and margin per tag, an untagged line, and totals equal to the plain income statement. |
| As soon as client reports print | Add invoice tracking from the journal: unpaid invoices grouped by age (under 30 days, 30 to 60, over 60) and average days to payment per client. | The unpaid invoice report puts each generated invoice in the right age group by its date, and average days to payment per client matches a hand sum. |
| Now that unpaid invoices are grouped by age | Prove the carry-forward: the balances at the start of the new year equal the archived year's closing balance sheet, account by account and currency by currency. | A compare command lists every account and currency with the archived closing balance and the new opening balance and reports zero differences. |
| Provided the carry-forward matches | Keep an audit log: each tool-made change (import, recurring entry, rename, close, reopen) with date, command and the lines touched, added to but never rewritten. | After an import, a recurring run, a rename, a close and a reopen, the audit log has five new records with date, command and lines touched, and earlier records are unchanged. |
| When the audit log grows with each change | Chain the log entries with fingerprints so that a removed or altered line is detected, and add a verify command. | The verify command passes on the untouched log and names the first bad record after one log line is edited and after one is removed. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
