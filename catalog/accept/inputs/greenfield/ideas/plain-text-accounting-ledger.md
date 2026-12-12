# plain-text-accounting-ledger — Plain-text accounting ledger

## Persona

Freelancer who tries each change on a realistic year of bookkeeping and reports what happened.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I am a freelancer and I keep my books in plain text files, so I need a command-line tool that reads them and gives me balances, budgets and reports I can trust. The hard parts are exactness and time: amounts must never pick up rounding errors, foreign-currency invoices change value between the day I bill and the day I am paid, bank statements never quite match what I typed, and a closed year must not change afterwards. I need a journal format with clear error messages, an accounts tree, several currencies with gains and losses, budgets, recurring entries, statement import with matching, balance assertions, period closing, a set of reports, and a yearly archive with an audit trail.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Journal file format** (add) | I write my books as dated entries in a text file: a date, a description, and two or more lines each naming an account and an amount, which must add up to zero. Read that file, and make a sample year of about 800 entries for a freelancer so we have something to test with. | The read command reports 800 entries and the total of all amounts is exactly zero, with first and last dates inside the sample year. | A generated journal of 800 dated entries over one year for a freelancer, across 30 accounts, each entry with two to four lines that sum to zero. | See S1 | None new |
| 2 | **Balances and accounts tree** (add) | Account names have levels, like expenses, then office, then software. Show me balances as a tree with subtotals, and a register of every line in one account with a running balance. | The tree printout shows each parent's subtotal equal to the sum of its children and a grand total of zero, and the register for one account ends at the same balance the tree shows for it. | A generated journal of 400 entries across 35 accounts in three levels under five top-level names. | See S2 | None new |
| 3 | **Multiple currencies** (add) | Some clients pay me in other currencies. Let amounts carry a currency, let an entry convert between two at a stated rate, and keep a separate balance for each currency. | The balance report shows a separate figure per currency for each account, every conversion entry balances at its stated rate, and each currency's totals match a test's own sums. | A generated journal of 300 entries in three currencies, with 40 conversion entries each stating a rate. | See S3 | None new |
| 4 | **Budgets** (add) | I want to plan my spending. Let me write budget amounts per account per month in a file and compare them with what actually happened. | The comparison lists budget and actual for each account and month, and the three overspent accounts show actual above budget. | A generated budget file with monthly amounts for 15 expense accounts over 12 months, and a matching journal of 500 entries with three accounts overspent. | See S4 | None new |
| 5 | **Recurring entries** (add) | A lot of my bookkeeping repeats: rent, subscriptions, a retainer invoice. Let me write a rule once with a schedule and have the tool create the entries. | The tool creates the expected number of entries for the year (for example 12 for the monthly rent), each balanced and dated to its schedule. | A generated rules file with 6 recurring rules (rent, three subscriptions, a retainer invoice, a quarterly payment) and a one-year date range. | See S5 | None new |
| 6 | **Import and matching of statement files** (add) | My bank gives me statement files as tables of date, description and amount. Read one of those, turn the rows into journal entries, and work out which rows I have already recorded. | The import reports 70 rows as already recorded and 50 as new, adds 50 balanced entries, and the bank account's balance then equals the statement total. | A generated bank statement table of 120 rows (date, description, amount) and a journal that already holds entries for 70 of those rows. | See S6 | None new |
| 7 | **Assertions and error checking** (add) | I want the books to check themselves. Let me write "on this date this account's balance is this much" in the journal and have the tool fail loudly when it is not true. | The tool exits with a failure code and names the wrong assertion by file and line, while the other 11 pass. | A generated journal of 300 entries with 12 month-end balance assertions on the bank account, one of them deliberately wrong by 45.00. | See S7 | None new |
| 8 | **Period closing** (add) | At the end of a period I want to lock it. Close a month or a year: check that everything balances, move income and expenses into equity, and refuse later edits to that period. | Closing January succeeds and moves that month's income and expense totals into equity, and a later attempt to add or change a January entry through the tool is refused. | A generated journal of 600 entries covering January to June, all balanced, with income and expense activity in every month. | See S8 | None new |
| 9 | **Reports** (add) | Give me the reports an accountant asks for: an income statement, a balance sheet and a cash flow report for any period, in my home currency. | For a chosen quarter the income statement's net figure equals the change in equity on the balance sheet, the balance sheet balances, and the cash flow total equals the change in bank balances. | A generated two-year journal of 1,500 entries with income, expenses, assets and liabilities, three currencies and a price file. | See S9 | None new |
| 10 | **Year archive and audit trail** (add) | Finish by making the books durable. At year end, archive the closed year into its own folder with every report, start the new year from opening balances, and keep a trail of every change made through the tool. | The archive folder holds the year's journal and one file per report, a new-year journal starts with an opening balances entry, and the trail file lists the archive step. | A generated closed year of 900 entries in two currencies with a price file, ready for archiving at year end. | See S10 | None new |

## Session plans

### S1 — Journal file format (add)

**Turn-1 intent:** I write my books as dated entries in a text file: a date, a description, and two or more lines each naming an account and an amount, which must add up to zero. Read that file, and make a sample year of about 800 entries for a freelancer so we have something to test with.

**Fixtures:** A generated journal of 800 dated entries over one year for a freelancer, across 30 accounts, each entry with two to four lines that sum to zero.

**Hidden checks:** The read command reports 800 entries and the total of all amounts is exactly zero, with first and last dates inside the sample year.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report every mistake with file and line: an entry that does not balance, a bad date, an amount that cannot be read, an entry with only one line. Keep reading so I see them all. | A copy of the journal with 8 planted faults (two of each kind) prints 8 messages, each with file name and the right line number, in one run. |
| If mistakes are reported with lines | Keep amounts exact, with no rounding drift, for any number of decimal places, and let one line per entry leave its amount blank to be filled in. | An entry with amounts to eight decimal places sums to exactly zero, 10,000 additions of 0.1 give exactly 1,000, and a blank line amount is filled with the balancing figure. |
| Once blank amounts are filled in | Add comments, tags on entries and lines, a cleared or pending mark, and an optional reference number. | A dump of parsed entries shows comments, entry and line tags, the cleared or pending mark and the reference number for a test entry that carries all of them. |
| If tags and marks are read | Let a journal include other files, by pattern too (one file per month), and explain a missing file or two files that include each other. | A main file including twelve monthly files by pattern reads 800 entries, and a missing file and a two-file loop each get a message naming the files. |
| Once includes work | Add a formatter that rewrites a journal with aligned amounts and consistent dates without changing its meaning, and prove the meaning is unchanged. | The formatted file has amounts in one column and one date style, and the balances of every account are equal before and after formatting. |
| If a 100,000-entry journal reads slowly | Speed up reading and report the time before and after. | A generated 100,000-entry journal prints read times before and after, the later lower, with the same entry count and totals. |

### S2 — Balances and accounts tree (add)

**Turn-1 intent:** Account names have levels, like expenses, then office, then software. Show me balances as a tree with subtotals, and a register of every line in one account with a running balance.

**Fixtures:** A generated journal of 400 entries across 35 accounts in three levels under five top-level names.

**Hidden checks:** The tree printout shows each parent's subtotal equal to the sum of its children and a grand total of zero, and the register for one account ends at the same balance the tree shows for it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add an accounts file that declares each account with its kind (asset, liability, income, expense, equity), and warn about any account used but not declared, suggesting the nearest name. | With an accounts file of 34 of the 35 accounts, the one undeclared account is warned about with its line and the nearest declared name. |
| If undeclared accounts are caught | Add filters to the balance and register commands: date range, account pattern, tag, description text, cleared lines only. | Each filter (date range, pattern, tag, description text, cleared only) gives a register whose line count matches a test's own count over the generated data. |
| Once filters work | Add depth limits, hiding of zero balances, a flat list instead of a tree, and sorting by amount. | Depth 2 shows only two levels with the same top totals, zero balances disappear when hidden, the flat list has one row per account, and sorting by amount is in order. |
| If the display options work | Add balances by period: one column per month or quarter for the year, with totals across and down. | The monthly table has 12 columns, each row's across total equals the yearly balance, and each column's down total matches the tree for that month. |
| Once monthly columns add up | Check the basic equation each time (assets equal liabilities plus equity plus income less expenses) and report the difference if it ever fails. | The equation check prints a difference of zero on the sample and a non-zero difference on a test where one account's kind is set wrong. |
| If the equation holds | Add account aliases and a rename command that rewrites an account name through every included file safely, showing what will change first. | The rename command first prints every line it will change across included files, then applies it, and the old name appears nowhere while balances are unchanged. |

### S3 — Multiple currencies (add)

**Turn-1 intent:** Some clients pay me in other currencies. Let amounts carry a currency, let an entry convert between two at a stated rate, and keep a separate balance for each currency.

**Fixtures:** A generated journal of 300 entries in three currencies, with 40 conversion entries each stating a rate.

**Hidden checks:** The balance report shows a separate figure per currency for each account, every conversion entry balances at its stated rate, and each currency's totals match a test's own sums.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a price file of dated exchange rates and report balances valued in my home currency at a chosen date, noting any amount that has no rate available. | With a price file of 60 dated rates, balances valued at a chosen date equal amount times rate in a test, and an amount in a currency with no rate is listed separately. |
| If valued balances print | Track what each foreign holding cost me, and when I convert or spend it work out the gain or loss, oldest holding first, and post it to a gains account. | A test with two purchases of foreign money at different rates and one sale posts a gain equal to the hand-worked oldest-first figure to the gains account. |
| Once gains are worked out | Add unrealised gains: the change in value of what I still hold between two dates, in a report that does not alter the journal. | The unrealised gains report between two dates matches holdings times the rate change, and the journal file's contents are unchanged afterwards. |
| If unrealised gains are reported | Handle each currency's own number of decimal places, round conversions by a stated rule, and send any leftover cent to a rounding account, never losing it. | A currency with no decimal places shows whole numbers, a conversion's rounding follows the stated rule, and the leftover cent lands in the rounding account so the entry still sums to zero. |
| Once rounding is accounted for | Fill in rate gaps: use the latest earlier rate, go through a third currency when there is no direct rate, and say which was used. | A lookup on a date with no rate prints the earlier rate used and its date, and one with no direct pair prints the third currency it went through. |
| If rate lookups slow down reports with 50,000 prices | Speed them up and report the time before and after. | A valued report against a generated file of 50,000 prices prints times before and after, the later lower, with identical figures. |

### S4 — Budgets (add)

**Turn-1 intent:** I want to plan my spending. Let me write budget amounts per account per month in a file and compare them with what actually happened.

**Fixtures:** A generated budget file with monthly amounts for 15 expense accounts over 12 months, and a matching journal of 500 entries with three accounts overspent.

**Hidden checks:** The comparison lists budget and actual for each account and month, and the three overspent accounts show actual above budget.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print a budget report: budget, actual, difference and percent used for each account, with subtotals up the tree and overspent lines flagged. | The budget report has budget, actual, difference and percent columns, subtotals that equal the sum of child rows, and a flag on each overspent line. |
| If the budget report prints | Add rules for unspent money: for each account either carry the remainder into next month or reset it, and show the carried amounts. | An account set to carry shows last month's remainder added to this month's budget, and one set to reset shows the plain monthly amount. |
| Once carry-over works | Add envelope budgeting: income is shared out to categories as it arrives, I can move money between envelopes, and an envelope can never be spent below zero without a warning. | Envelope balances after a month equal income shared out plus moves in less spending, and an entry that overdraws an envelope prints a warning naming it. |
| If envelopes are enforced | Add budgets for periods other than a month (quarterly tax, yearly insurance) spread evenly or by weights across the months. | A quarterly budget of 900 spreads as 300 per month evenly, and by weights 1, 1, 2 as 225, 225 and 450, with the parts summing to the whole. |
| Once uneven budgets spread | Add a forecast: at the current rate of spending, where each account will end the month and the year, and when an envelope runs dry. | The forecast prints a month-end and year-end figure per account equal to the daily rate times days in a test, and a run-dry date for one envelope. |
| If the forecast prints | Check budget files and explain mistakes: an unknown account, an overlap between a parent budget and its children, a month listed twice. | A budget file with an unknown account, a parent and child both budgeted and a month listed twice reports all three with line numbers. |

### S5 — Recurring entries (add)

**Turn-1 intent:** A lot of my bookkeeping repeats: rent, subscriptions, a retainer invoice. Let me write a rule once with a schedule and have the tool create the entries.

**Fixtures:** A generated rules file with 6 recurring rules (rent, three subscriptions, a retainer invoice, a quarterly payment) and a one-year date range.

**Hidden checks:** The tool creates the expected number of entries for the year (for example 12 for the monthly rent), each balanced and dated to its schedule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support real schedules: every month on the last day, every two weeks, the first working day, quarterly, with an end date or a number of times, and print the next twelve dates for any rule. | The next-twelve-dates command for each schedule kind prints dates that match a hand-written list, and rules with an end date or count stop on time. |
| If the dates are right | Handle awkward dates: the 31st in short months, the 29th of February, weekends moved to the next working day using a holidays file. | A rule on the 31st gives the last day in short months, one on 29 February gives the stated fallback in other years, and weekend or holiday dates move to the next working day. |
| Once awkward dates are handled | Write the created entries into the journal up to a chosen date, each marked with the rule that made it, and never create the same one twice when run again. | Created entries in the journal each carry the rule's name, and a second run to the same date adds zero entries and leaves the file unchanged. |
| If running twice makes nothing new | Let amounts vary: a rule with a formula such as a percentage of the month's income for tax savings, or a yearly rise. | A rule saving 25 percent of the month's income creates an amount equal to that share in a test, and a rule with a yearly rise shows the higher amount from the second year. |
| Once formula amounts work | Detect drift: when I edit a created entry by hand, keep my edit and list which entries now differ from their rule. | After one created entry's amount is edited by hand, a re-run keeps the edit and the drift list names exactly that entry with both amounts. |
| If drift is listed | Add a look-ahead report of the next 90 days of expected entries with the projected bank balance each day and a warning when it would go negative. | The 90-day report has one row per day with expected entries and a projected bank balance, and a warning on the first day the balance is below zero. |

### S6 — Import and matching of statement files (add)

**Turn-1 intent:** My bank gives me statement files as tables of date, description and amount. Read one of those, turn the rows into journal entries, and work out which rows I have already recorded.

**Fixtures:** A generated bank statement table of 120 rows (date, description, amount) and a journal that already holds entries for 70 of those rows.

**Hidden checks:** The import reports 70 rows as already recorded and 50 as new, adds 50 balanced entries, and the bank account's balance then equals the statement total.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add import profiles per bank in a settings file: which column is which, the date format, the decimal mark, whether money out is a negative number or a separate column, and rows to skip. | Two generated statements in different layouts (column order, date format, decimal mark, separate money-out column, header rows) import to the same entries using their profiles. |
| If two different statement layouts import | Match rows to existing entries by amount and nearby date with a tolerance, report matched, new and unsure rows, and never import the same row twice. | With dates shifted up to two days, the report splits rows into matched, new and unsure with counts summing to 120, and a second import adds nothing. |
| Once duplicates are avoided | Add rules that choose the other account from the description, with patterns in a file, and list the rows that matched no rule. | A rules file of 10 patterns assigns accounts to matching rows, and the rows matching no rule are listed with their row numbers. |
| If rules assign accounts | Learn from my past entries: suggest an account for unmatched rows from similar descriptions already in the journal, with a confidence figure. | Each unmatched row gets a suggested account and a confidence between 0 and 1, and rows with descriptions copied from past entries get the past account. |
| Once suggestions come with confidence | Add reconciliation: given the statement's closing balance, mark matched entries as cleared and explain any difference by listing the candidates. | With the right closing balance matched entries are marked cleared, and with a balance off by one row's amount the output lists that row among the candidates. |
| If a damaged statement file is given | Explain exactly which row and column is wrong, import nothing from that file, and leave the journal untouched. | A statement with a bad amount in row 57 prints row 57 and the column name, adds no entries, and the journal file is byte-for-byte unchanged. |

### S7 — Assertions and error checking (add)

**Turn-1 intent:** I want the books to check themselves. Let me write "on this date this account's balance is this much" in the journal and have the tool fail loudly when it is not true.

**Fixtures:** A generated journal of 300 entries with 12 month-end balance assertions on the bank account, one of them deliberately wrong by 45.00.

**Hidden checks:** The tool exits with a failure code and names the wrong assertion by file and line, while the other 11 pass.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | When an assertion fails show the expected amount, the actual amount, the difference, and the entries since the last assertion that passed. | The failure message prints expected, actual and a difference of 45.00, followed by the entries dated after the last passing assertion. |
| If failures show the entries | Add a strict mode: undeclared accounts, undeclared currencies, entries dated in the future and entries out of date order all become errors. | In strict mode a journal with an undeclared account, an undeclared currency, a future date and an out-of-order entry reports four errors, and passes without strict mode. |
| Once strict mode works | Add a check command for likely mistakes: probable duplicate entries, an amount with its digits swapped compared with a statement, an expense with the wrong sign. | The check command finds three planted cases (a duplicate entry, an amount with swapped digits against a statement, an expense with the wrong sign), each with its line. |
| If likely mistakes are found | Add rules I can write myself, such as "every entry in expenses, travel must carry a client tag" or "nothing over a set amount without a reference number". | A rules file with two rules flags a travel expense without a client tag and a large entry without a reference number, and passes entries that meet the rules. |
| Once my own rules are enforced | Add assertions about several currencies at once and about a parent account including all its children. | An assertion listing two currencies and one on a parent account pass when right and fail with each currency's or child's figures when wrong. |
| If all the checks run | Print one health report: counts by kind of problem, each with file and line, and a result code that scripts can test. | The health report prints a count per problem kind with file and line for each, and the result code is zero on a clean journal and non-zero on the faulty one. |

### S8 — Period closing (add)

**Turn-1 intent:** At the end of a period I want to lock it. Close a month or a year: check that everything balances, move income and expenses into equity, and refuse later edits to that period.

**Fixtures:** A generated journal of 600 entries covering January to June, all balanced, with income and expense activity in every month.

**Hidden checks:** Closing January succeeds and moves that month's income and expense totals into equity, and a later attempt to add or change a January entry through the tool is refused.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Create the closing entry and the opening balances for the next period, and show that the reports before and after closing agree. | The closing entry and next-period opening balances are written, and the balance sheet figures printed before and after closing are equal. |
| If closing entries agree | Record a fingerprint of the closed period so that any later change to an entry in it is detected and named. | After one amount in the closed month is changed by hand, the verify step reports a fingerprint mismatch and names the changed entry. |
| Once changes to a closed period are detected | Allow corrections the proper way: a dated adjusting entry in the open period that points back to the original, never an edit of closed history. | An adjusting entry dated in the open month carries a pointer to the original entry's reference, and the closed month's fingerprint still verifies. |
| If adjusting entries point back | Add a checklist before closing: failed assertions, uncleared lines, unmatched statement rows, recurring entries not yet created. Refuse to close until I settle or waive each one. | With one failed assertion, two uncleared lines, one unmatched row and one missing recurring entry, the close is refused listing all four, and succeeds after each is settled or waived. |
| Once the checklist blocks a close | Add reopening with a reason recorded, which cancels the fingerprint and requires the period to be closed again. | Reopening records the reason and date in a file, the old fingerprint is marked cancelled, and edits are refused again only after a fresh close. |
| If reopening is recorded | Handle closing with foreign currency balances: revalue at the closing rate and post the difference by the rule I choose. | Closing with a foreign balance posts a revaluation entry equal to the holding times the rate change, to the account named by the chosen rule. |

### S9 — Reports (add)

**Turn-1 intent:** Give me the reports an accountant asks for: an income statement, a balance sheet and a cash flow report for any period, in my home currency.

**Fixtures:** A generated two-year journal of 1,500 entries with income, expenses, assets and liabilities, three currencies and a price file.

**Hidden checks:** For a chosen quarter the income statement's net figure equals the change in equity on the balance sheet, the balance sheet balances, and the cash flow total equals the change in bank balances.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add comparison columns: this period against the last and against the same period a year ago, with the change and percent, and by month across the year. | The comparison report has columns for this period, last period and a year ago with change and percent, and the monthly columns sum to the year. |
| If comparison columns print | Add a report per client and per project from tags: income, direct costs and margin, with untagged amounts shown on their own line. | The client and project report shows income, direct costs and margin per tag, an untagged line, and totals equal to the plain income statement. |
| Once client reports print | Add invoice tracking from the journal: unpaid invoices grouped by age (under 30 days, 30 to 60, over 60) and average days to payment per client. | The unpaid invoice report puts each generated invoice in the right age group by its date, and average days to payment per client matches a hand sum. |
| If unpaid invoices are grouped by age | Add a tax summary: income and deductible expenses by category from a mapping file, sales tax collected and paid by quarter, with the entries behind each figure on request. | The tax summary groups figures by the mapping file's categories, shows sales tax by quarter, and the on-request entry list for one figure sums to it. |
| Once the tax summary prints | Write any report to a table file and to aligned text with correct widths for long account names and large numbers. | The same report written as a table file and as aligned text holds equal numbers, and every text line has the same width with a 60-character account name. |
| If the full report set for a 100,000-entry journal takes more than a few seconds | Speed it up and report the time before and after. | The full report set on a 100,000-entry journal prints times before and after, the later lower, with identical report files. |

### S10 — Year archive and audit trail (add)

**Turn-1 intent:** Finish by making the books durable. At year end, archive the closed year into its own folder with every report, start the new year from opening balances, and keep a trail of every change made through the tool.

**Fixtures:** A generated closed year of 900 entries in two currencies with a price file, ready for archiving at year end.

**Hidden checks:** The archive folder holds the year's journal and one file per report, a new-year journal starts with an opening balances entry, and the trail file lists the archive step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Prove the carry-forward: the balances at the start of the new year equal the archived year's closing balance sheet, account by account and currency by currency. | A compare command lists every account and currency with the archived closing balance and the new opening balance and reports zero differences. |
| If the carry-forward matches | Keep an audit log: each tool-made change (import, recurring entry, rename, close, reopen) with date, command and the lines touched, added to but never rewritten. | After an import, a recurring run, a rename, a close and a reopen, the audit log has five new records with date, command and lines touched, and earlier records are unchanged. |
| Once the audit log grows | Chain the log entries with fingerprints so that a removed or altered line is detected, and add a verify command. | The verify command passes on the untouched log and names the first bad record after one log line is edited and after one is removed. |
| If tampering is detected | Add reports across archived years: five-year income and expense trends and an account's history through the years without merging the files by hand. | A five-year trend report over five generated archive folders prints income and expenses per year matching each year's own statement, plus one account's yearly history. |
| Once multi-year reports print | Add a what-changed command between two copies of a journal: entries added, removed and altered, and the effect on each account balance. | The what-changed command on two copies differing by 3 added, 2 removed and 4 altered entries lists exactly those and the balance effect per account. |
| If what-changed works | Build a full sample of three years of freelance books with imports, currencies and closes, run every check and report on it, and summarise the results and timings. | The three-year sample is built by one command, every check passes, and a summary file lists each report with its timing. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
