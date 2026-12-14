# subscription-billing-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated price book of 6 plans (3 monthly from 9.00 to 199.00, 3 yearly) and 500 generated customers from a fixed seed, each with one subscription starting on a date spread across January to March 2025. |
| 2 | A generated set of 2,000 subscriptions on the monthly plans, each with one plan change on a seeded random day of its period, plus 6 hand-worked cases with the expected lines written out in the tests. |
| 3 | A generated usage file of 2,000,000 events for 1,000 subscriptions over one month from a fixed seed, with 2 percent of events repeated under the same event key, and a generator summary giving the true count per subscription. |
| 4 | A generated set of 3,000 customers with 12 months of invoices, 400 credit notes, and 5 coupons (10 and 25 percent, 5.00 and 50.00 fixed, and 100 percent for 3 periods) applied to 900 subscriptions from a fixed seed. |
| 5 | A generated set of 20,000 subscriptions from a fixed seed with start dates, changes, pauses and cancellations chosen to land on month ends, 29 February, 31 December and clock-change days in 6 time zones, with coupons on 4,000 of them and 1,500 credit notes dated the same way, plus a slow day-by-day biller written only for the tests. |
| 6 | A generated data folder in scratch/ of 200,000 subscriptions, 5,000,000 usage events and 30,000 mid-period changes from a fixed seed, and a checksum of every invoice written by the run before any speed work. |
| 7 | A generated table of 40 tax regions with rates from 0 to 27 percent, 6 of them with a rate change during 2025 and 8 with tax-inclusive prices, and 10,000 customers spread across them with 300 marked exempt. |
| 8 | A generated payment script from a fixed seed covering 50,000 invoices: 88 percent succeed first time, 7 percent succeed on a later retry, 3 percent fail every time and 2 percent fail with a reason that must not be retried, such as a closed account. |
| 9 | A fixed set of 60 scenario folders saved in scratch/ before the tidy-up starts, covering every feature so far, with every invoice, credit note, notice file and report they produce kept for comparison, about 45,000 files in all. |
| 10 | A generated company from a fixed seed: 20,000 customers over 24 months with plan changes, usage, credits, tax, failed payments and refunds, about 480,000 invoices, and a generator summary of cash received per month. |
