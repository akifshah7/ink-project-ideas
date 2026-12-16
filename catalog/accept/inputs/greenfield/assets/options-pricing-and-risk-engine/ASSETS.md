# options-pricing-and-risk-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated file of 10,000 European options (spots 20 to 500, strikes from 50 to 200 percent of spot, expiries from 1 day to 10 years, volatilities 5 to 150 percent, rates -1 to 10 percent, yields 0 to 6 percent) and four hand-worked cases kept in the tests. |
| 2 | 2,000 generated American puts and calls with and without cash dividends (up to four dividends each), and the 10,000 European options for comparing the tree against the closed formula. |
| 3 | The 10,000 European and 2,000 American options from before; 1,000 generated barrier options (up-and-out, down-and-out and their knock-in twins, monitored continuously) with closed values for the European ones built into the tests; grids up to 800 price points by 800 time steps. |
| 4 | A generated book of 100,000 options held in memory (70 percent European, 20 percent American, 10 percent barrier) across 40 underlyings; the saved prices of 5,000 of them as the reference; timings taken in memory with only a 2 MB price file written. |
| 5 | 500 generated path-dependent trades (arithmetic and geometric averaging, fixed and floating lookbacks, discretely monitored barriers, baskets of 2 to 10 stocks with a correlation matrix), with closed values for the geometric average and for European options as checks; up to 1,000,000 paths per trade generated in memory. |
| 6 | Generated quote sets for 40 underlyings, each 12 expiries by 21 strikes with bid and ask, produced from a known smooth surface plus noise inside the spread, with 2 percent of quotes deliberately crossed or stale; a quote file of about 10,000 rows with several record kinds (spot, forward, rate, dividend, option quote). |
| 7 | 50,000 generated options priced by every applicable method; 20,000 extreme cases (volatility from 0.1 to 500 percent, expiries from one hour to 50 years, strikes at a thousandth to a thousand times spot, rates from -5 to 50 percent, barriers a hair from spot); 150 malformed trade, quote and surface files. |
| 8 | A generated trade file of 50,000 positions over 40 underlyings in six books (about 4 MB) with several record kinds (book header, European, American, barrier, averaging and basket trades, cancellations and amendments); a market snapshot; 500 generated joint scenarios of daily moves in spots, volatility levels and rates with built-in correlations. |
| 9 | 80 saved runs covering every product by every method, calibration of five surfaces, and the portfolio reports, with their output files saved before the work begins, each under 1 MB. |
| 10 | Ten generated business days of market snapshots and trade files for the 50,000-position portfolio (daily changes of about 500 trades, each day's files about 4 MB, older days removed as the run moves on so scratch stays small); a limits file per book; a stress file of 12 named historical-style shocks. |
