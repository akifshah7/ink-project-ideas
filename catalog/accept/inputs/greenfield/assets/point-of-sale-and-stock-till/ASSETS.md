# point-of-sale-and-stock-till fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated price list of 3,000 products in 12 departments and a generated trading script of 20,000 sales for one till, 1 to 15 lines each, with an answer sheet written by the generator giving the total of every receipt and the day's takings. |
| 2 | A generated price list of 3,000 products spread over four tax classes (standard 20 percent, reduced 5 percent, zero and exempt), and a trading script of 30,000 sales for one till, with the generator's sheet of tax per rate for every receipt and for the day. |
| 3 | A generated day of 25,000 sales followed by 1,500 returns (some partial, some for several lines), 200 voided sales and 300 corrected lines, with the generator's sheet of net takings and tax after all corrections. |
| 4 | A generated journal of 100,000 receipts with returns and voids; a damage tool that cuts, flips, repeats and reorders records from a seed; 60 generated malformed price lists and trading scripts; and a separate small checking program path that adds up takings and tax straight from the receipt text files without using the journal reader. |
| 5 | A generated year of 3,000,000 receipts with 9,000,000 lines across three tills, including 150,000 returns and 20,000 voids, over a price list of 20,000 products with 5,000 dated price changes and four tax classes, and stored checksums of all receipts and of the day, department and tax reports taken before any change. |
| 6 | A generated set of 80 promotions of six kinds with start and end dates, some overlapping on the same products, and a script of 40,000 baskets built so that the generator knows the best legal discount for each; 300 small baskets whose discount is worked out by trying every way of assigning items to offers; and for timing, 400 live promotions over the price list of 20,000 products with 100,000 baskets. |
| 7 | A generated day for three tills with 30,000 sales paid by a mix of cash, card, split payments, vouchers and credit notes, 12 cash lifts, 6 paid-out expenses, and closing counts by denomination with planted differences of plus 5.00 on till 1 and minus 0.37 on till 3. |
| 8 | A generated quarter of 90 trading days over 5,000 products with 600,000 sale lines, 2,000 delivery notes, 900 write-offs and three full stock counts with planted shrinkage of known amounts on 150 products. |
| 9 | Sixty saved journals from the earlier sessions covering every record kind, with the stored text of every receipt and of the day, tax, promotion, drawer and stock reports for each, and a seeded script of 200,000 mixed events whose journal bytes were checksummed before the tidy-up. |
| 10 | A generated week of seven trading days for three tills with 150,000 receipts, shared vouchers and credit notes used on different tills, cross-till returns, stock counts, and five planted faults with known answers: a missing receipt on till 2, a voucher used twice while a till was cut off, a drawer short by 3.20, a card total off by one sale of 18.99 and a product with 4 units of shrinkage. |
