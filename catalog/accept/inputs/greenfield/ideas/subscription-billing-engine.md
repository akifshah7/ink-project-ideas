# subscription-billing-engine — Subscription billing engine

## Persona

Billing operations lead who tries each change on generated customers and usage files and reports the invoice lines, totals and messages the commands printed.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: The starting folder holds a package.json and src/main.ts, run directly by Node as the command subbill, with a tests folder for node --test. Its first smoke check prints the project name and the invoice for one built-in customer on a 29.00 monthly plan for one full month: one line, total 29.00. Use only the Node.js standard library with no packages installed, no outside code and no network access. Generated customers, usage files, invoices and reports go under scratch/, which is not kept in the repository.

## Product thinking

I run billing operations for a company that sells software by subscription, and I need an engine I can trust to turn plans, mid-period upgrades, metered usage, credits, tax and failed-payment retries into invoices that are exact to the cent. The hard part is that every rule touches every other one: a customer upgrades on the 31st, has a credit left over, crosses a usage tier, and a tax rate changes in the same month, and the invoice still has to add up and be explainable line by line. The product needs a price book of plans, a subscription timeline with proration, usage metering with tiers, credit notes and discounts, tax by region, a payment retry schedule with dunning states, a double-entry ledger, revenue and ageing reports, and a billing run that can be repeated safely.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Plans, subscriptions and first invoices** (add) | I'm building subbill, a subscription billing engine in TypeScript that turns plans, mid-period upgrades, metered usage, credits and tax into invoices that are exact to the cent. I need the basics first: a price book of plans with monthly and yearly prices, customers, and subscriptions that start on any date, kept in a data folder that survives between commands. Then a billing run for a given date that writes an invoice for every subscription whose period starts that day, with numbered lines and a total in whole cents. Generate some customers yourself to try it on and print the invoices. | A billing run for 1 February 2025 prints one invoice for each subscription with a period starting that day, each total equals the plan price in cents, the invoice numbers run without gaps, and the printed grand total equals the sum of plan prices worked out separately by the generator. | A generated price book of 6 plans (3 monthly from 9.00 to 199.00, 3 yearly) and 500 generated customers from a fixed seed, each with one subscription starting on a date spread across January to March 2025. | See S1 | None new |
| 2 | **Mid-period changes and proration** (add) | Customers change their minds in the middle of a period, and that is where our old spreadsheets went wrong. Handle an upgrade or downgrade on any day: credit the unused part of the old plan, charge the remaining part of the new one, by the day, and show both as separate lines with the dates they cover. The credit and charge must add up to the cent whichever day it happens. | For a 30.00 plan upgraded to 60.00 on day 11 of a 30-day period the invoice prints a credit of 20.00 for 20 unused days and a charge of 40.00 for 20 days, and across the 2,000 generated changes the credit plus the cost of the days already used always equals the original charge to the cent. | A generated set of 2,000 subscriptions on the monthly plans, each with one plan change on a seeded random day of its period, plus 6 hand-worked cases with the expected lines written out in the tests. | See S2 | None new |
| 3 | **Usage metering and tiered charges** (add) | Half our revenue is metered: calls, storage, messages. Read usage events from files, count each event once even if it is delivered twice, and charge it at the end of the period using the plan's price tiers, both the kind where each band has its own rate and the kind where the whole quantity takes the rate of the band it lands in. Show the working on the invoice so a customer can check it. | The counted usage per subscription matches the generator summary for all 1,000, the 40,000 repeats are reported as ignored, and a hand-worked case of 12,500 units on bands of 0 to 10,000 at 0.010 and above at 0.006 prints 100.00 plus 15.00, total 115.00. | A generated usage file of 2,000,000 events for 1,000 subscriptions over one month from a fixed seed, with 2 percent of events repeated under the same event key, and a generator summary giving the true count per subscription. | See S3 | None new |
| 4 | **Credits, discounts and refunds** (add) | Before anything else is hardened, the money that goes the other way. I need credit notes against an invoice, a running credit balance per customer that is used up automatically on later invoices, and discounts from coupons: a percentage or a fixed amount, for a set number of periods. Every invoice must show what was taken off and why, and never go below zero. | A customer with a 75.00 credit and invoices of 50.00 and 40.00 pays 0.00 then 15.00 with the credit lines shown, and across all 3,000 customers the credits issued equal credits used plus balances left, to the cent. | A generated set of 3,000 customers with 12 months of invoices, 400 credit notes, and 5 coupons (10 and 25 percent, 5.00 and 50.00 fixed, and 100 percent for 3 periods) applied to 900 subscriptions from a fixed seed. | See S4 | None new |
| 5 | **Month ends, rounding and bad input tested** (reliability) | Before we add more on top, I want you to go looking for faults yourself in everything so far, credits and discounts included, and fix what you find, each with a test that would have caught it. Start with the calendar: month ends, leap days, year ends, periods that cross a clock change, coupons and prepaid blocks that run out on those days, and customers whose day starts in a different time zone from ours. Work out each invoice a second, independent way, one day at a time with credits and discounts taken off afterwards, and compare to the cent. Tell me what you found. | The output lists each fault found beside the test added for it, and after the fixes all 20,000 subscriptions billed over 3 years give totals, discounts and credit used equal to the day-by-day biller's to the cent. | A generated set of 20,000 subscriptions from a fixed seed with start dates, changes, pauses and cancellations chosen to land on month ends, 29 February, 31 December and clock-change days in 6 time zones, with coupons on 4,000 of them and 1,500 credit notes dated the same way, plus a slow day-by-day biller written only for the tests. | See S5 | None new |
| 6 | **Billing 200,000 subscriptions sooner at month end** (optimise) | Month end is the crunch, so measure it. Generate 200,000 subscriptions with a month of 5 million usage events and time a full billing run, with a breakdown of where the time and memory go: reading usage, counting, pricing, writing invoices. Then make the slowest part faster and give me before and after numbers, with every invoice byte for byte the same. | The output prints the run time and peak memory before and after with a breakdown by stage, the total time after is lower, and the checksums of all 200,000 invoices are identical. | A generated data folder in scratch/ of 200,000 subscriptions, 5,000,000 usage events and 30,000 mid-period changes from a fixed seed, and a checksum of every invoice written by the run before any speed work. | See S6 | None new |
| 7 | **Tax by region** (add) | Invoices need tax, and it differs by where the customer is. Add tax regions with rates, some where prices already include tax and some where it is added on top, customers who are exempt, and rates that change on a date. Each invoice should show the taxable amount, the rate and the tax per rate, and the tax must come out the same whether I add it up by line or by invoice, or else tell me which rule you chose. | An 80.00 invoice at 20 percent added on top prints tax 16.00 and total 96.00, a 96.00 tax-inclusive invoice prints net 80.00 and tax 16.00, exempt customers print zero tax with the reason, and the tax report total equals the sum of invoice tax lines. | A generated table of 40 tax regions with rates from 0 to 27 percent, 6 of them with a rate change during 2025 and 8 with tax-inclusive prices, and 10,000 customers spread across them with 300 marked exempt. | See S7 | None new |
| 8 | **Payments, retries and dunning** (add) | Cards fail, and what we do next decides how much we collect. Model payment attempts against invoices with outcomes read from a generated script of the payment provider's answers, a retry schedule such as days 1, 3, 7 and 14, and states for the subscription as it goes from active to past due to suspended to cancelled. I want to see, for any customer, every attempt, its result, and what happens next and when. | After stepping the clock through 30 days the printed counts of paid, recovered, suspended and never-retried invoices match the proportions the generator planted exactly, and no invoice has more attempts than the schedule allows. | A generated payment script from a fixed seed covering 50,000 invoices: 88 percent succeed first time, 7 percent succeed on a later retry, 3 percent fail every time and 2 percent fail with a reason that must not be retried, such as a closed account. | See S8 | None new |
| 9 | **Invoice lines built in a clear sequence** (refactor) | The part that builds an invoice has grown awkward: proration, usage, discounts, credits and tax each got bolted on, and I gather several of them work out covered days and rounding in their own way. I want one clear sequence that every charge goes through, so that adding a new kind of charge later is a small, safe change. Nothing an invoice says may change: save a fixed set of invoices and reports first, then show the whole test suite passes and the same inputs write byte-identical files. Bring the notes on how the program is organised up to date. | The whole test suite passes, all files from the 60 scenarios are byte-identical before and after, and the notes describe one line-building sequence with each stage named. | A fixed set of 60 scenario folders saved in scratch/ before the tidy-up starts, covering every feature so far, with every invoice, credit note, notice file and report they produce kept for comparison, about 45,000 files in all. | See S9 | None new |
| 10 | **Ledger, revenue reports and month close** (add) | Finance needs to trust all of this. Post every invoice, credit note, payment, refund and write-off to a double-entry ledger where debits always equal credits, and build the reports on top: money owed to us by age, revenue earned month by month where a yearly plan is spread over its twelve months, and monthly recurring revenue with what was new, upgraded, downgraded and lost. Then let me close a month so nothing in it can change. | The trial balance prints equal debits and credits, cash in the ledger matches the generator's summary for each of the 24 months, a 1,200.00 yearly plan shows 100.00 earned per month, and the amounts owed by age add up to the receivables account. | A generated company from a fixed seed: 20,000 customers over 24 months with plan changes, usage, credits, tax, failed payments and refunds, about 480,000 invoices, and a generator summary of cash received per month. | See S10 | None new |

## Session plans

### S1 — Plans, subscriptions and first invoices (add)

**Turn-1 intent:** I'm building subbill, a subscription billing engine in TypeScript that turns plans, mid-period upgrades, metered usage, credits and tax into invoices that are exact to the cent. I need the basics first: a price book of plans with monthly and yearly prices, customers, and subscriptions that start on any date, kept in a data folder that survives between commands. Then a billing run for a given date that writes an invoice for every subscription whose period starts that day, with numbered lines and a total in whole cents. Generate some customers yourself to try it on and print the invoices.

**Fixtures:** A generated price book of 6 plans (3 monthly from 9.00 to 199.00, 3 yearly) and 500 generated customers from a fixed seed, each with one subscription starting on a date spread across January to March 2025.

**Hidden checks:** A billing run for 1 February 2025 prints one invoice for each subscription with a period starting that day, each total equals the plan price in cents, the invoice numbers run without gaps, and the printed grand total equals the sum of plan prices worked out separately by the generator.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Bill by anniversary: a subscription started on the 31st should bill on the last day of shorter months and return to the 31st afterwards. Show me a year of billing dates for starts on the 28th to the 31st. | For a start on 31 January 2025 the twelve printed billing dates are 28 February, 31 March, 30 April and so on back to 31 January 2026, and a start on 29 February 2024 bills on 28 February 2025. |
| With anniversary dates right | Add free trials of a set number of days and a one-off setup fee on the first invoice, and make sure nothing is billed until the trial ends. | A 14-day trial started on 10 March produces no invoice before 24 March, and the first invoice then carries two lines, the setup fee and the first period, adding up to the printed total. |
| Should a billing run be started twice for the same date | Make the run safe to repeat: a second run for the same date must not create a second invoice or skip a number, and should say how many invoices it left alone. | Running the 1 February run twice leaves the same set of invoice files byte for byte, and the second run prints zero created and the full count as already billed. |
| Now that repeated runs are harmless | Let a subscription carry several items with quantities, such as a base plan plus 25 seats plus an add-on, each as its own invoice line. | A subscription with a 49.00 base, 25 seats at 7.50 and one 15.00 add-on prints three lines of 49.00, 187.50 and 15.00 and a total of 251.50. |
| For customers who pay in another currency | Support prices in several currencies, including one with no minor unit and one with three decimal places, and never mix currencies on one invoice. | Invoices in the three generated currencies print totals with 2, 0 and 3 decimal places, and an attempt to add a plan in a second currency to an existing subscription is refused with a message naming both currencies. |
| Once several currencies work | Give me a command that prints a customer's whole history: subscriptions, invoices and the next billing date, in date order. | For a generated customer with 3 invoices the history prints the subscription start, the 3 invoices with numbers, dates and totals, and a next billing date one period after the last. |

### S2 — Mid-period changes and proration (add)

**Turn-1 intent:** Customers change their minds in the middle of a period, and that is where our old spreadsheets went wrong. Handle an upgrade or downgrade on any day: credit the unused part of the old plan, charge the remaining part of the new one, by the day, and show both as separate lines with the dates they cover. The credit and charge must add up to the cent whichever day it happens.

**Fixtures:** A generated set of 2,000 subscriptions on the monthly plans, each with one plan change on a seeded random day of its period, plus 6 hand-worked cases with the expected lines written out in the tests.

**Hidden checks:** For a 30.00 plan upgraded to 60.00 on day 11 of a 30-day period the invoice prints a credit of 20.00 for 20 unused days and a charge of 40.00 for 20 days, and across the 2,000 generated changes the credit plus the cost of the days already used always equals the original charge to the cent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Handle more than one change in the same period, such as an upgrade on the 5th and a seat increase on the 20th, without crediting any day twice. | A subscription with three changes in one period prints lines whose covered days neither overlap nor leave a gap, and their sum equals a day-by-day total computed separately in the test. |
| Where a proration does not divide evenly | State one rounding rule for split amounts, give the spare cent to a named line, and prove the parts always add back up to the whole. | For 10.00 split over 3, 7 and 31 days the printed parts add to exactly 10.00 in every case, and a test over 10,000 seeded splits finds no total that is off by a cent. |
| With rounding settled | Add cancellation: either at the end of the paid period with no refund, or immediately with a credit for unused days, chosen per plan. | Cancelling a 31-day period on day 10 at period end produces no credit and no further invoices, while immediate cancellation produces a credit for 21 days and the subscription shows as ended that day. |
| Next, for customers who take a break | Let a subscription be paused and resumed, pushing the billing date forward by the paused days and charging nothing while paused. | A subscription paused for 12 days mid-period has its next billing date 12 days later than before, and the total billed over the year equals 12 periods of the plan price. |
| Whenever a change is entered with a date in the past | Allow backdated changes: work out what the already-issued invoices should have been and issue an adjustment, never editing an invoice that has gone out. | A downgrade backdated by 45 days leaves the two issued invoices byte-identical and adds one adjustment invoice whose amount equals the difference worked out by billing again from scratch in a copy. |
| Having handled backdating | Let me schedule a change for a future date, such as a downgrade at the next renewal, and list all pending changes. | A downgrade scheduled for renewal appears in the pending list with its date, the current period is billed at the old price, and the next invoice shows the new price with no proration lines. |

### S3 — Usage metering and tiered charges (add)

**Turn-1 intent:** Half our revenue is metered: calls, storage, messages. Read usage events from files, count each event once even if it is delivered twice, and charge it at the end of the period using the plan's price tiers, both the kind where each band has its own rate and the kind where the whole quantity takes the rate of the band it lands in. Show the working on the invoice so a customer can check it.

**Fixtures:** A generated usage file of 2,000,000 events for 1,000 subscriptions over one month from a fixed seed, with 2 percent of events repeated under the same event key, and a generator summary giving the true count per subscription.

**Hidden checks:** The counted usage per subscription matches the generator summary for all 1,000, the 40,000 repeats are reported as ignored, and a hand-worked case of 12,500 units on bands of 0 to 10,000 at 0.010 and above at 0.006 prints 100.00 plus 15.00, total 115.00.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add an included allowance per plan, so the first so many units are free and only the excess is charged, shown as its own line. | With 5,000 units included, 12,500 used prints a zero-priced line for 5,000 and a charged line for 7,500, and usage of 4,999 prints no charge. |
| For rates smaller than a cent | Unit prices like 0.00042 must not lose money to rounding. Keep the sum exact and round once per line, and say so in the notes. | 1,000,003 units at 0.00042 prints 420.00 after rounding 420.00126, and a test shows rounding per event would have given a different total. |
| When events arrive after the invoice has gone out | Accept late usage up to a set number of days, bill it on the next invoice as a dated late-usage line, and reject anything older with a count. | 300 events dated in the closed period and delivered 3 days late appear on the next invoice as one late-usage line, and events 40 days late are counted as rejected and billed nowhere. |
| With late usage handled | Meter by peak rather than sum where the plan says so, such as the highest storage held on any day or the number of distinct active users in the month. | For a generated month of daily storage readings the billed quantity equals the largest reading, and distinct active users for a subscription with 9,000 events prints the 137 the generator planted. |
| Should a plan change happen mid-period on a metered subscription | Split the usage at the change date and price each part by the plan in force at the time, with the allowance prorated by days. | With an upgrade on day 16 of 30, usage before and after is priced on separate lines by each plan's bands, and the two quantities add up to the month's counted total. |
| Now that splits work | Add spending caps and alerts: a list of subscriptions that have passed 80 percent of a monthly cap, and a hard stop option that bills no more than the cap. | With a 500.00 cap the alert list names the 23 generated subscriptions past 400.00, and those set to hard stop are invoiced exactly 500.00 with the unbilled quantity printed. |

### S4 — Credits, discounts and refunds (add)

**Turn-1 intent:** Before anything else is hardened, the money that goes the other way. I need credit notes against an invoice, a running credit balance per customer that is used up automatically on later invoices, and discounts from coupons: a percentage or a fixed amount, for a set number of periods. Every invoice must show what was taken off and why, and never go below zero.

**Fixtures:** A generated set of 3,000 customers with 12 months of invoices, 400 credit notes, and 5 coupons (10 and 25 percent, 5.00 and 50.00 fixed, and 100 percent for 3 periods) applied to 900 subscriptions from a fixed seed.

**Hidden checks:** A customer with a 75.00 credit and invoices of 50.00 and 40.00 pays 0.00 then 15.00 with the credit lines shown, and across all 3,000 customers the credits issued equal credits used plus balances left, to the cent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the totals agree | Define the order discounts apply in when a subscription has more than one, and whether they apply to usage and setup fees, as settings on the coupon. | With 10 percent then 5.00 off on 80.00 the invoice prints 67.00, the reverse setting prints 67.50, and a coupon marked plan-only leaves the usage line untouched. |
| Where a percentage discount spreads over several lines | Share the discount across lines so each line's discount is in whole cents and the shares add up to the invoice discount exactly. | A 15 percent discount over lines of 33.33, 33.33 and 33.34 prints shares that add to 15.00, and a test over 20,000 seeded invoices finds no cent lost or gained. |
| With discounts shared out | Add refunds of a paid invoice, whole or part, as a credit note that either returns money or goes to the credit balance, and stop anyone refunding more than was paid. | Refunding 30.00 then 80.00 of a 100.00 invoice is refused at the second step with the remaining 70.00 named, and the customer's history shows the first credit note linked to the invoice. |
| Next, for prepaid customers | Let a customer buy a block of prepaid credit that usage draws down, with an expiry date, and bill only once the block runs out. | A 1,000.00 block with 1,180.00 of usage over three months bills 0.00, 0.00 and 180.00, and unused credit past its expiry date is reported as lapsed, not carried on. |
| Should a coupon run out partway through a batch of sign-ups | Decide and apply one rule for coupons with an end date or a use limit, and print how many times each coupon has been used. | A coupon limited to 100 uses is applied to exactly 100 of 140 generated sign-ups in date order, and the coupon report prints 100 used and 40 refused. |
| Once coupons are counted | Add a minimum invoice amount and a carry-forward rule: tiny invoices under the minimum are not issued but rolled into the next one. | With a 1.00 minimum, invoices of 0.40 and 0.35 are held and the third invoice shows both as carried lines, and the year's billed total is unchanged. |

### S5 — Month ends, rounding and bad input tested (reliability)

**Turn-1 intent:** Before we add more on top, I want you to go looking for faults yourself in everything so far, credits and discounts included, and fix what you find, each with a test that would have caught it. Start with the calendar: month ends, leap days, year ends, periods that cross a clock change, coupons and prepaid blocks that run out on those days, and customers whose day starts in a different time zone from ours. Work out each invoice a second, independent way, one day at a time with credits and discounts taken off afterwards, and compare to the cent. Tell me what you found.

**Fixtures:** A generated set of 20,000 subscriptions from a fixed seed with start dates, changes, pauses and cancellations chosen to land on month ends, 29 February, 31 December and clock-change days in 6 time zones, with coupons on 4,000 of them and 1,500 credit notes dated the same way, plus a slow day-by-day biller written only for the tests.

**Hidden checks:** The output lists each fault found beside the test added for it, and after the fixes all 20,000 subscriptions billed over 3 years give totals, discounts and credit used equal to the day-by-day biller's to the cent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the calendar holds up | Turn to the input files. Go through every way a plan file, customer file, usage file, coupon file or credit note file can be malformed, such as missing fields, negative quantities, a discount over 100 percent, a credit note against an invoice that does not exist, dates that do not exist, amounts with too many decimals and a file cut off mid-line, and make each give a clear message with the line number instead of a crash or a silently wrong invoice. | A generated folder of 120 broken files, each damaged in one named way, gives 120 messages naming the file, line and fault, no invoice is written from any of them, and the clean files still bill the same totals. |
| Whenever a save could be interrupted | Make sure a billing run stopped halfway never leaves half an invoice, a skipped number or a credit balance used up twice: prove it by stopping the run at many points in a test and running it again. | A test stops the run at 25 different points, and after each second run the invoice files, numbering and every customer's credit balance are identical to an uninterrupted run. |
| Next, for very large numbers | Check the arithmetic at the extremes: quantities in the billions, prices of a fraction of a cent, invoices in the hundreds of millions, a percentage discount shared over hundreds of lines, and make sure no amount is ever held as a floating-point number on its way to an invoice. | A test bills 9,000,000,000 units at 0.00007 and prints exactly 630,000.00, a 15 percent discount over 700 lines has shares adding up to the invoice discount exactly, totals above the safe whole-number limit are still exact, and a search of the money code finds no floating-point amounts. |
| Where usage events are awkward | Feed the meter events out of order, events exactly on the period boundary, the same key with different quantities, and timestamps in other time zones, and decide and document which period each belongs to. | A seeded file of 50,000 such events is assigned so that every event lands in exactly one period, conflicting repeats are listed by key, and the per-period counts match an independent sort-and-count in the test. |
| In case two changes carry the same timestamp | Make the result independent of the order the files happen to list things in: shuffle the customers, changes and events and bill again. | Billing 5,000 subscriptions from 10 shuffled copies of the same input writes byte-identical invoices every time. |
| Having covered files, dates and sizes | Add a self-check command that audits a data folder: every invoice total equals its lines, every billed day of every subscription is covered exactly once, every customer's credits issued equal credits used plus the balance left, and invoice numbers have no gaps or repeats. | The self-check passes on the generated data, and four planted faults, a changed line amount, a doubled day, a credit used twice and a missing number, are each caught and named. |

### S6 — Billing 200,000 subscriptions sooner at month end (optimise)

**Turn-1 intent:** Month end is the crunch, so measure it. Generate 200,000 subscriptions with a month of 5 million usage events and time a full billing run, with a breakdown of where the time and memory go: reading usage, counting, pricing, writing invoices. Then make the slowest part faster and give me before and after numbers, with every invoice byte for byte the same.

**Fixtures:** A generated data folder in scratch/ of 200,000 subscriptions, 5,000,000 usage events and 30,000 mid-period changes from a fixed seed, and a checksum of every invoice written by the run before any speed work.

**Hidden checks:** The output prints the run time and peak memory before and after with a breakdown by stage, the total time after is lower, and the checksums of all 200,000 invoices are identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the slowest stage is faster | Look at memory next: the run should not need to hold all the usage in memory at once. Read and count it as a stream and print the peak before and after. | Peak memory for the 5,000,000-event run is printed before and after, the figure after is under half, and the counted quantities per subscription are unchanged. |
| Next, for the daily case | Most days only a few thousand subscriptions are due. Make a daily run find them without reading every subscription, and time it. | A run for a day with 6,500 of 200,000 due prints the time before and after and the number of records read, which falls from 200,000 to near 6,500. |
| With daily runs quick | Time writing the invoices themselves and the data folder updates, and cut the number of small file writes without weakening the guarantee that a run can be repeated safely. | The write stage time is printed before and after, it is lower after, and the stop-and-run-again test from the fault hunt still passes at all 25 stop points. |
| Should the run use only one processor core | Split the work across worker threads by customer so the result does not depend on how many workers there are, and print times for 1, 2, 4 and 8. | Times for 1, 2, 4 and 8 workers are printed, 4 is at least twice as fast as 1, and the invoice checksums match for every worker count. |
| Where looking up one customer's history scans everything | Add whatever lookup makes the history and self-check commands quick on the big folder, and keep it correct when the folder changes. | The history command on the 200,000-subscription folder prints in under a tenth of its earlier time, and after 1,000 new invoices the lookup still finds every one. |
| Provided the checksums still match | Add a timing command that prints these stage figures for any data folder and saves them, with a test that fails if a later change makes the run more than a quarter slower on a 20,000-subscription folder. | The timing command prints the stage breakdown for a named folder and writes a figures file, and the guard test reads it and passes. |

### S7 — Tax by region (add)

**Turn-1 intent:** Invoices need tax, and it differs by where the customer is. Add tax regions with rates, some where prices already include tax and some where it is added on top, customers who are exempt, and rates that change on a date. Each invoice should show the taxable amount, the rate and the tax per rate, and the tax must come out the same whether I add it up by line or by invoice, or else tell me which rule you chose.

**Fixtures:** A generated table of 40 tax regions with rates from 0 to 27 percent, 6 of them with a rate change during 2025 and 8 with tax-inclusive prices, and 10,000 customers spread across them with 300 marked exempt.

**Hidden checks:** An 80.00 invoice at 20 percent added on top prints tax 16.00 and total 96.00, a 96.00 tax-inclusive invoice prints net 80.00 and tax 16.00, exempt customers print zero tax with the reason, and the tax report total equals the sum of invoice tax lines.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Handle a rate change in the middle of a billing period: each line is taxed at the rate in force for the days it covers, split if it has to be. | A 31-day line of 62.00 crossing a change from 10 to 12 percent on day 17 prints two tax bases of 32.00 and 30.00 and tax of 3.20 and 3.60. |
| Where line-level and invoice-level rounding disagree | Pick one rounding rule per region as a setting, since regions differ, and show both results on a case where they differ by a cent. | For three lines of 0.50 at 5 percent the per-line rule prints tax of 0.09 and the per-invoice rule 0.08 under half-up rounding, as worked by hand in the test, and each region uses its own setting. |
| With rounding per region | Tax different kinds of line differently: some regions tax software at a lower rate than services, and setup fees may be taxed differently from usage. | An invoice with a plan line, a usage line and a setup fee in a region with two rates prints two tax summary rows whose bases add up to the net total. |
| Now that product classes work | Apply discounts and credits before tax, and make credit notes reverse exactly the tax that the original invoice charged, even if the rate has changed since. | A credit note issued after a rate rise against an older invoice reverses tax at the old rate, and invoice tax minus credit note tax equals the tax on what the customer ended up paying. |
| For business customers in other regions | Support the case where no tax is charged but the invoice must carry the customer's tax number and a stated reason, and validate the number's shape per region. | A business customer with a well-formed tax number is invoiced at zero with the reason line, a malformed number is rejected with the expected shape named, and both cases appear in the tax report under their own heading. |
| Once those cases print properly | Write a tax return summary per region and month: taxable sales, tax collected, credits, and the net to pay, as a text table and a comma-separated file. | The summary for the generated year has one row per region and month, its totals equal the sums over invoices and credit notes, and the two file forms carry the same figures. |

### S8 — Payments, retries and dunning (add)

**Turn-1 intent:** Cards fail, and what we do next decides how much we collect. Model payment attempts against invoices with outcomes read from a generated script of the payment provider's answers, a retry schedule such as days 1, 3, 7 and 14, and states for the subscription as it goes from active to past due to suspended to cancelled. I want to see, for any customer, every attempt, its result, and what happens next and when.

**Fixtures:** A generated payment script from a fixed seed covering 50,000 invoices: 88 percent succeed first time, 7 percent succeed on a later retry, 3 percent fail every time and 2 percent fail with a reason that must not be retried, such as a closed account.

**Hidden checks:** After stepping the clock through 30 days the printed counts of paid, recovered, suspended and never-retried invoices match the proportions the generator planted exactly, and no invoice has more attempts than the schedule allows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the counts match | Make the retry schedule a setting per plan, and add notices: a list of which customers should get which reminder on which day, written to a file. | With schedules of 1, 3, 7 and 1, 2, 4, 8, 16 the notice file for day 7 lists exactly the customers due a third attempt under the first schedule, with invoice numbers and amounts. |
| Should the same payment answer arrive twice | Make recording a payment safe to repeat, so a repeated success never marks an invoice paid twice or creates a credit by accident. | Replaying the whole payment script a second time changes no invoice, no balance and no ledger line, and the output prints the number of repeats ignored. |
| With repeats harmless | Handle part payments, overpayments and one payment covering several invoices, oldest first, with any excess going to the credit balance. | A payment of 250.00 against invoices of 100.00, 100.00 and 100.00 leaves them paid, paid and half paid, and a payment of 320.00 leaves a 20.00 credit balance. |
| When a suspended customer pays up | Restore the subscription on payment, decide whether the suspended days are billed, and keep the billing anniversary as it was. | A subscription suspended for 9 days and then paid shows as active again with the same anniversary day, and the next invoice follows the chosen rule for the 9 days, as stated in the output. |
| Next, for disputes | Add chargebacks: a paid invoice is reopened, a dispute fee is added, and the subscription follows its own dispute path until won or lost. | A dispute on a paid 60.00 invoice reopens it with a 15.00 fee line on a new invoice, a win restores paid status, and a loss writes the amount off under a named reason. |
| Having the full path in place | Report collection performance: recovery rate by attempt number, average days to pay, and the amount still at risk by dunning state. | The report for the generated script prints recovery by attempt that adds up to the planted 7 percent, and the at-risk amounts by state add up to the unpaid total. |

### S9 — Invoice lines built in a clear sequence (refactor)

**Turn-1 intent:** The part that builds an invoice has grown awkward: proration, usage, discounts, credits and tax each got bolted on, and I gather several of them work out covered days and rounding in their own way. I want one clear sequence that every charge goes through, so that adding a new kind of charge later is a small, safe change. Nothing an invoice says may change: save a fixed set of invoices and reports first, then show the whole test suite passes and the same inputs write byte-identical files. Bring the notes on how the program is organised up to date.

**Fixtures:** A fixed set of 60 scenario folders saved in scratch/ before the tidy-up starts, covering every feature so far, with every invoice, credit note, notice file and report they produce kept for comparison, about 45,000 files in all.

**Hidden checks:** The whole test suite passes, all files from the 60 scenarios are byte-identical before and after, and the notes describe one line-building sequence with each stage named.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first pass leaves the files identical | Money, quantities and rates are passed around in several shapes. Give them one small set of types with the rounding rules in one place, so a wrong mix is caught before the program runs. | The check command reports no type errors, every rounding call goes through one module as the output lists, and the 60 scenarios are byte-identical. |
| With one money type | Dates have the same problem: period arithmetic, day counting and time zones are repeated in billing, usage and tax. Bring them into one calendar module. | The output shows one calendar module used by all three areas, the 20,000-subscription day-by-day comparison still agrees to the cent, and the scenarios are unchanged. |
| Where the data folder is read and written from many places | Put all reading and writing of the data folder behind one storage layer with the safe-save rule inside it, so no command touches files directly. | A search prints no file access outside the storage layer, the stop-and-run-again test passes at all stop points, and the scenario files are byte-identical. |
| Now that storage is in one place | The subscription states for trials, pauses, dunning and disputes are spread over several conditionals. Describe them as one table of states and allowed moves, and reject any move not in the table. | The output prints the table of states and moves, a test tries every move not in it and each is refused by name, and the scenarios are unchanged. |
| Before adding anything new | Prove the tidy-up paid off by adding a small new kind of charge, a one-off manual line with its own tax class, touching as few files as possible, and tell me how many. | A manual 120.00 line appears on the next invoice with correct tax and discount handling, the output names the files changed, and the 60 saved scenarios that do not use it are still byte-identical. |
| Following the proof | Tidy the tests the same way: many build the same customers and plans by hand. Move that into shared builders without dropping a test, and print the test count before and after. | The test count after is no lower than before, all pass, and the output names the shared builders and the number of repeated lines removed. |

### S10 — Ledger, revenue reports and month close (add)

**Turn-1 intent:** Finance needs to trust all of this. Post every invoice, credit note, payment, refund and write-off to a double-entry ledger where debits always equal credits, and build the reports on top: money owed to us by age, revenue earned month by month where a yearly plan is spread over its twelve months, and monthly recurring revenue with what was new, upgraded, downgraded and lost. Then let me close a month so nothing in it can change.

**Fixtures:** A generated company from a fixed seed: 20,000 customers over 24 months with plan changes, usage, credits, tax, failed payments and refunds, about 480,000 invoices, and a generator summary of cash received per month.

**Hidden checks:** The trial balance prints equal debits and credits, cash in the ledger matches the generator's summary for each of the 24 months, a 1,200.00 yearly plan shows 100.00 earned per month, and the amounts owed by age add up to the receivables account.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the ledger balances | Break monthly recurring revenue movement down into new, expansion, contraction, churn and reactivation, and make each month's opening figure plus its movements equal its closing figure. | For every one of the 24 months the printed opening plus movements equals closing exactly, and the churned customer count matches the cancellations the generator planted. |
| With movements adding up | Recognise revenue by the day for periods that do not line up with calendar months, and for usage in the month it was used even when billed the month after. | A 310.00 period from 16 January to 15 February prints 160.00 earned in January and 150.00 in February, and the total earned over 24 months plus the unearned balance equals the total invoiced net of tax. |
| Once revenue is spread correctly | Add the month close: after closing, any backdated change, credit or late usage must post to the open month with a reference to the old one, and the closed month's reports must never change. | After closing March, a change backdated into March posts in April, the March reports are byte-identical before and after, and an attempt to post into March directly is refused. |
| Next, for the auditors | Let me trace any figure back: from a ledger line to its invoice line to the plan, usage events, discount and tax rule behind it, printed as one explanation. | The trace for a chosen ledger line prints the invoice number, line, covered days, quantity, rate, discount share and tax rate, and the amounts in the trace multiply out to the line amount. |
| Should the reports over 480,000 invoices be slow | Measure the report commands on the generated company and make any that take more than a few seconds faster, with the same figures. | The output prints each report's time before and after on the 24-month company, each is under the stated limit after, and the report files are byte-identical. |
| Lastly, against the bank | Reconcile against a generated bank statement: match deposits to payments, list anything unmatched on either side, and cope with deposits that bundle a day's payments less fees. | With 5 payments removed and 4 stray deposits planted in a statement of 60,000 lines, the reconciliation lists exactly those 9 and matches the rest, including bundled deposits less fees. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/DIVERSE_50.md)
