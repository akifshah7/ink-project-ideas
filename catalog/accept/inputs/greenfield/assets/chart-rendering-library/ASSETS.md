# chart-rendering-library fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated 640 by 480 picture holding 5 filled rectangles, 8 straight lines and 4 circles at fixed positions in known colours. |
| 2 | A generated list of 20 value ranges, such as 0 to 97, -3.2 to 14.8 and 0.001 to 0.009, each with a 600 by 400 drawing area. Plus five generated time series with spans of 6 hours, 10 days, 8 months, 5 years and 40 years, each of 500 stamped rows. |
| 3 | samples/world-bank/: yearly indicator tables (population, income per person, life expectancy) for about 30 countries, with the empty cells real tables have. samples/noaa-temperature/: the global yearly temperature series from 1880 on. Plus a generated table of 300 rows with three series and a generated table of twelve month-named groups with values between 5 and 95, for the exact checks. |
| 4 | A generated list of 15 sample strings, such as tick numbers, two axis titles and a chart title, using letters, digits and signs. |
| 5 | samples/world-bank/ and samples/noaa-temperature/: the real tables with their own empty cells and heading lines. Plus a generated folder in scratch/ of at least 25 damaged tables, each broken in one named way, with a list of the message each should give. |
| 6 | Six generated small tables, one per panel, each 50 rows with different value ranges and label lengths. |
| 7 | A fixed set of 40 sample charts covering every chart kind and the panel layouts, rendered from generated tables with fixed contents and saved in scratch/ before the tidy-up starts. |
| 8 | samples/world-bank/ and samples/noaa-temperature/: the real tables as the data behind six chart files, covering line, scatter, bar, stacked bar, histogram and box charts. Plus one generated 200-row, three-series table to render under each theme. |
| 9 | A generated folder in scratch/ of 300 chart files with tables from 100 to 200,000 rows, each rendered at 1600 by 1200, built from a fixed seed so every run sees the same input. |
| 10 | The six sample charts rendered once as approved images, plus three altered renders with a known number of changed pixels. |
