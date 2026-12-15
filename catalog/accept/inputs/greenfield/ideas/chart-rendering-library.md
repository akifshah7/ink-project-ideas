# chart-rendering-library — Chart rendering library

## Persona

Data analyst who renders charts from real public tables and realistic made-up ones, and reports the measured numbers and any errors that came back.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The starting folder holds a pyproject.toml, src/main.py and a tests/ folder for unittest. src/main.py is the entry point of the chartmaker command, and its first smoke check draws a 4 by 4 picture in memory and prints the project name, the picture size and the colour of one pixel. Use only the Python standard library, with no network access. samples/ already holds the real tables: country indicator series and a yearly temperature series. Generated tables and rendered pictures go in scratch/, which is not kept in the repository.

## Product thinking

I am a data analyst and I need to turn tables of numbers into chart pictures on a machine where I cannot install anything. I want to describe a chart in a short text file and get an image file back that I can drop into a report. The hard parts are writing a correct compressed image file by hand, choosing tick marks that read well for any range of data, drawing clean lines and readable letters with no font files, and fitting titles, legends and several panels without anything overlapping. The product needs a drawing surface, scales and axes, the chart kinds I use every week, its own lettering, a layout step, themes, a chart description format with batch rendering, and a way to prove the pictures have not changed by accident.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Image writer and drawing basics** (add) | This is the start of chartmaker, a chart rendering library in Python that turns a short text description of a chart into an image file, with nothing extra to install. First I need a blank picture I can draw on and save as a PNG file that reads back correctly. Give me filled rectangles, straight lines and circles, and a command that reads a saved file and prints its size and the colour at any pixel I name. | The saved PNG reads back as 640 by 480 and the inspect command prints the expected colour at 12 named pixels, inside and outside each shape. | A generated 640 by 480 picture holding 5 filled rectangles, 8 straight lines and 4 circles at fixed positions in known colours. | See S1 | None new |
| 2 | **Axes, scales and time axes** (add) | Now I need axes. Given the smallest and largest value in my data, pick round tick values, map data values to pixel positions, and draw the two axis lines with tick marks; print the chosen ticks and their pixel positions. | For every range the printed ticks are round numbers that cover the data, and each printed pixel position matches the straight-line mapping in a unit test. | A generated list of 20 value ranges, such as 0 to 97, -3.2 to 14.8 and 0.001 to 0.009, each with a 600 by 400 drawing area. Plus five generated time series with spans of 6 hours, 10 days, 8 months, 5 years and 40 years, each of 500 stamped rows. | See S2 | None new |
| 3 | **Line, scatter and bar charts** (add) | Let me plot my real tables. The samples/ folder holds country indicator series and a yearly temperature series. Read them, draw three countries' series as lines on one chart and print how many segments were drawn for each. Then draw a bar for each of twelve countries for one year, starting at zero, and print each bar's pixel rectangle so I can check the heights against the values. | On the generated tables the output prints 299 segments for each of the three series and twelve bar rectangles whose heights are proportional to the values within 1 pixel, with bottoms on the zero line. On the real tables the count of rows read from each file equals a plain line count of that file less its heading lines, and each country's printed segment count equals the number of neighbouring filled-year pairs worked out separately in a test. | samples/world-bank/: yearly indicator tables (population, income per person, life expectancy) for about 30 countries, with the empty cells real tables have. samples/noaa-temperature/: the global yearly temperature series from 1880 on. Plus a generated table of 300 rows with three series and a generated table of twelve month-named groups with values between 5 and 95, for the exact checks. | See S3 | None new |
| 4 | **Text and legends with a built-in pixel font** (add) | The charts need words. Build a small set of letter shapes into the program, covering letters, digits and common signs, and draw tick labels, axis titles and a chart title; print the pixel width of a few sample strings. | The printed pixel width of each sample string equals the sum of its letter widths plus spacing, and the saved picture has text-colour pixels inside the expected title box. | A generated list of 15 sample strings, such as tick numbers, two axis titles and a chart title, using letters, digits and signs. | See S4 | None new |
| 5 | **Hardening round on table reading, shapes and saving** (reliability) | Before I build more on top, go looking for faults in what exists so far yourself. Feed the table reader every kind of awkward file you can think of: empty cells, text where a number belongs, lines cut off halfway, a file with a heading and nothing else, odd line endings, very long rows. The real tables in samples/ are a good start, since they have gaps of their own. Each case should give a clear message naming the file and row, never a crash and never a quietly wrong chart. Fix what you find, add a test for each fault that would have caught it, and tell me what you found. | The output lists each fault found next to the test added for it; every damaged table gives a message naming the file and row with no crash; and the real tables still load with row counts equal to a plain line count of each file less its heading lines. | samples/world-bank/ and samples/noaa-temperature/: the real tables with their own empty cells and heading lines. Plus a generated folder in scratch/ of at least 25 damaged tables, each broken in one named way, with a list of the message each should give. | See S5 | None new |
| 6 | **Layout of several panels** (add) | I want several charts in one picture. Lay out a grid of panels, two by three to start, each with its own chart, with margins sized so that no labels overlap; print each panel's rectangle. | The output prints six panel rectangles in a two by three grid that do not overlap and lie inside the picture, and an overlap check over all label rectangles reports zero. | Six generated small tables, one per panel, each 50 rows with different value ranges and label lengths. | See S6 | None new |
| 7 | **Tidy-up of how chart kinds are drawn** (refactor) | Each chart kind has grown its own copy of the same steps: reading columns, building scales, drawing axes and labels, placing the legend. Colours, line widths and text sizes are written straight into the drawing code in many places. Tidy this so every chart kind goes through one shared set of steps and every colour, width and size comes from one settings table, because next I want themes and a chart description format, and both would be painful as things stand. Nothing may change in what comes out: render a fixed set of sample charts first and keep them, then show the whole test suite passes and the same samples come out byte for byte identical afterwards. Bring the notes on how the program is organised up to date. | The whole test suite passes, the 40 samples rendered after the tidy-up are byte-identical to those saved before, the output shows no colour or width value left inside the chart-drawing code, and the notes on how the program is organised describe the shared steps. | A fixed set of 40 sample charts covering every chart kind and the panel layouts, rendered from generated tables with fixed contents and saved in scratch/ before the tidy-up starts. | See S7 | None new |
| 8 | **Themes and chart files with batch rendering** (add) | I want to change the look in one place and describe a chart in a text file. Add named themes that set colours, line widths, text sizes, grid and background, with a light and a dark one built in, and print the settings each one uses. Then define a chart file format: where the data is, the chart kind, columns, titles, theme and size. Write six sample chart files over the real tables in samples/ and render them all to images with one command. | One command writes six PNG files that each read back at the size named in their chart file, and the output lists six charts rendered with zero errors. The background pixel read from a light and a dark render of the generated table equals that theme's printed background colour. | samples/world-bank/ and samples/noaa-temperature/: the real tables as the data behind six chart files, covering line, scatter, bar, stacked bar, histogram and box charts. Plus one generated 200-row, three-series table to render under each theme. | See S8 | None new |
| 9 | **Speed pass on rendering and saving** (optimise) | Batch rendering is the part I will lean on most, so find out where the time goes before changing anything. Make a folder of 300 chart files over generated tables, some with 200,000 rows, at 1600 by 1200, and time the whole run and its parts: reading tables, drawing, squeezing the image data and writing the file. Tell me which parts cost the most, speed up the worst ones, and report before and after times with every picture still pixel for pixel the same. | The output shows a time breakdown by part before and after, the total run time is lower after, and all 300 pictures read back pixel for pixel identical to the ones rendered before the changes. | A generated folder in scratch/ of 300 chart files with tables from 100 to 200,000 rows, each rendered at 1600 by 1200, built from a fixed seed so every run sees the same input. | See S9 | None new |
| 10 | **Regression images and accuracy checks** (add) | I need to know the pictures stay right as the program changes. Keep a set of approved images for the sample charts, compare new renders against them, and report how many pixels differ and where. | Comparing unchanged renders reports 0 differing pixels for all six, and each altered render reports its exact planted count and position. | The six sample charts rendered once as approved images, plus three altered renders with a known number of changed pixels. | See S10 | None new |

## Session plans

### S1 — Image writer and drawing basics (add)

**Turn-1 intent:** This is the start of chartmaker, a chart rendering library in Python that turns a short text description of a chart into an image file, with nothing extra to install. First I need a blank picture I can draw on and save as a PNG file that reads back correctly. Give me filled rectangles, straight lines and circles, and a command that reads a saved file and prints its size and the colour at any pixel I name.

**Fixtures:** A generated 640 by 480 picture holding 5 filled rectangles, 8 straight lines and 4 circles at fixed positions in known colours.

**Hidden checks:** The saved PNG reads back as 640 by 480 and the inspect command prints the expected colour at 12 named pixels, inside and outside each shape.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add smooth-edged lines at any angle and any thickness, and report how many pixels along a diagonal line are partly shaded. | The output prints a count above zero of partly shaded pixels along a 30-degree line, and a test confirms a 1-pixel and a 5-pixel line cover different pixel totals. |
| Whenever a saved file fails to read back | Check each block of the file against its stored check value and tell me which block is wrong and at what byte. | A test flips one byte in a saved file and the command names the damaged block and its byte offset. |
| With lines at any angle working | Add filled polygons with any number of corners, including ones with dents, and print the count of filled pixels next to the true area. | For a dented 9-corner polygon the printed filled-pixel count is within 1 percent of the printed true area. |
| Now that polygons fill correctly | Add see-through colours so one shape drawn over another blends, and print the blended colour at a pixel where two shapes overlap. | The printed colour at an overlap pixel equals the hand-worked blend of a half-see-through red over solid blue, within 1 level per channel. |
| Should a 4000 by 3000 picture take more than a few seconds to save | Speed up the saving, and print the time and file size before and after. | The output shows save time and file size before and after for a 4000 by 3000 picture, and the faster file reads back pixel for pixel the same. |
| As soon as large pictures save quickly | Keep anything drawn outside a chosen rectangle from showing, and show the pixel counts inside and outside the rectangle for a line that crosses its edge. | For a line crossing the edge of the chosen rectangle the output shows a non-zero pixel count inside and exactly 0 outside. |

### S2 — Axes, scales and time axes (add)

**Turn-1 intent:** Now I need axes. Given the smallest and largest value in my data, pick round tick values, map data values to pixel positions, and draw the two axis lines with tick marks; print the chosen ticks and their pixel positions.

**Fixtures:** A generated list of 20 value ranges, such as 0 to 97, -3.2 to 14.8 and 0.001 to 0.009, each with a 600 by 400 drawing area. Plus five generated time series with spans of 6 hours, 10 days, 8 months, 5 years and 40 years, each of 500 stamped rows.

**Hidden checks:** For every range the printed ticks are round numbers that cover the data, and each printed pixel position matches the straight-line mapping in a unit test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Add a scale that goes up in powers of ten, with smaller marks in between, and refuse zero or negative values with a clear message. | For a range of 3 to 40,000 the printed main ticks are 1, 10, 100, 1000, 10000 and 100000 with 8 small marks between each pair, and a zero input returns a clear error message. |
| Where ticks come out as awkward numbers like 0.30000000000000004 | Fix the tick choice and number text so labels are short and exact, and show them for ten different ranges. | The printed labels for ten ranges contain no label longer than 8 characters and none with a long run of repeated digits. |
| With the power-of-ten scale working | Let me set the axis limits myself, flip an axis, and ask for a rough number of ticks. | A test sets limits of 5 to 55, flips the axis and asks for about 4 ticks, and the output shows 3 to 6 ticks with pixel positions running the other way. |
| For data that is all one value or covers a tiny range, such as 1000000.001 to 1000000.002 | Still give a sensible axis, and explain in the output what was done. | For all-equal data and for 1000000.001 to 1000000.002 the output lists at least 3 distinct ticks and a line saying how the range was widened or offset. |
| Next, with odd ranges handled | Much of my data is by date. Accept dates and times on the horizontal axis and pick ticks that fall on natural steps such as hours, days, months or years, depending on the span; print the chosen ticks and their labels for the five spans, showing the year or day only where it changes. | For each span the printed ticks fall on whole hours, days, month starts or year starts as fits the span, with between 4 and 12 ticks each, and the year or day text appears only on the first tick and where it changes. |
| In case month or year ticks drift because months differ in length | Place them on true calendar boundaries, including leap years, with a check across 30 years. | A check across 30 years confirms every month tick is on day 1 and every year tick on 1 January, including a 29 February in each leap year where asked. |

### S3 — Line, scatter and bar charts (add)

**Turn-1 intent:** Let me plot my real tables. The samples/ folder holds country indicator series and a yearly temperature series. Read them, draw three countries' series as lines on one chart and print how many segments were drawn for each. Then draw a bar for each of twelve countries for one year, starting at zero, and print each bar's pixel rectangle so I can check the heights against the values.

**Fixtures:** samples/world-bank/: yearly indicator tables (population, income per person, life expectancy) for about 30 countries, with the empty cells real tables have. samples/noaa-temperature/: the global yearly temperature series from 1880 on. Plus a generated table of 300 rows with three series and a generated table of twelve month-named groups with values between 5 and 95, for the exact checks.

**Hidden checks:** On the generated tables the output prints 299 segments for each of the three series and twelve bar rectangles whose heights are proportional to the values within 1 pixel, with bottoms on the zero line. On the real tables the count of rows read from each file equals a plain line count of that file less its heading lines, and each country's printed segment count equals the number of neighbouring filled-year pairs worked out separately in a test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add point markers in five shapes with a chosen size and outline, and a scatter chart with 2000 points. | The picture holds pixels for all five marker shapes at the chosen size, and the output reports 2000 points drawn for the scatter chart. |
| Because the real tables have empty years, once markers work | Handle gaps in the data: a missing value should break the line instead of joining across, and the output should say how many breaks there were. | With 7 missing values planted in one series the output reports 7 breaks, and no series pixels appear in the columns of the gaps. |
| With gaps handled | Add side-by-side bars for several series in each group and stacked bars, and print the stack totals. | With 3 series per group the output lists 36 side-by-side rectangles that do not overlap, and the printed stack totals equal the row sums of the table. |
| Where negative values, such as below-average temperatures, draw in the wrong direction | Make bars hang below the zero line for negative values and keep the zero line visible. | For a table with 4 negative values those bars' rectangles lie below the zero-line pixel row, and that row still holds axis-colour pixels. |
| As soon as grouped and stacked bars work | Add a histogram: sort 5000 sample values into bins, pick the bin width by a stated rule, and print the bin edges and counts. | The printed bin counts for 5000 generated values sum to 5000, the bin width matches the stated rule, and the edges are evenly spaced. |
| Following a correct histogram | Add sideways bars and a box-and-whisker chart with the five summary numbers printed for each group. | The printed minimum, lower quarter, median, upper quarter and maximum for each of 6 groups match values worked out separately in a test, and sideways bar widths track the values within 1 pixel. |

### S4 — Text and legends with a built-in pixel font (add)

**Turn-1 intent:** The charts need words. Build a small set of letter shapes into the program, covering letters, digits and common signs, and draw tick labels, axis titles and a chart title; print the pixel width of a few sample strings.

**Fixtures:** A generated list of 15 sample strings, such as tick numbers, two axis titles and a chart title, using letters, digits and signs.

**Hidden checks:** The printed pixel width of each sample string equals the sum of its letter widths plus spacing, and the saved picture has text-colour pixels inside the expected title box.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Add text at two or three sizes and text turned on its side for the vertical axis title. | The printed widths at sizes 1, 2 and 3 are exact multiples of the base width, and the sideways title's pixel box is taller than it is wide. |
| When a character has no shape | Draw a clear stand-in box and list the missing characters in the output instead of failing. | A string with 3 unsupported characters renders without error, and the output lists exactly those 3 characters as missing. |
| With sideways text working | Add a legend with a colour sample and name for each series, placed in a corner I choose or outside the data area. | The printed legend rectangle sits in the chosen corner or fully outside the data area, and each of 4 colour samples is found at its printed position. |
| Now that the legend appears | Stop tick labels from running into each other: skip, shorten or tilt them, and report which was done. | For 30 long tick labels the output names the action taken, skip, shorten or tilt, and a test finds no two label rectangles overlapping. |
| Wherever long titles run off the picture | Wrap them onto more lines or cut them with a mark, and report the final line count. | A 200-character title yields a printed line count above 1, and every line's pixel width is no more than the picture width. |
| Having dealt with long text | Add notes with arrows that point at a data value, and value labels on top of bars that stay inside the picture. | Each note's arrow tip is within 2 pixels of the data point's pixel position, and every value label's rectangle lies inside the picture. |

### S5 — Hardening round on table reading, shapes and saving (reliability)

**Turn-1 intent:** Before I build more on top, go looking for faults in what exists so far yourself. Feed the table reader every kind of awkward file you can think of: empty cells, text where a number belongs, lines cut off halfway, a file with a heading and nothing else, odd line endings, very long rows. The real tables in samples/ are a good start, since they have gaps of their own. Each case should give a clear message naming the file and row, never a crash and never a quietly wrong chart. Fix what you find, add a test for each fault that would have caught it, and tell me what you found.

**Fixtures:** samples/world-bank/ and samples/noaa-temperature/: the real tables with their own empty cells and heading lines. Plus a generated folder in scratch/ of at least 25 damaged tables, each broken in one named way, with a list of the message each should give.

**Hidden checks:** The output lists each fault found next to the test added for it; every damaged table gives a message naming the file and row with no crash; and the real tables still load with row counts equal to a plain line count of each file less its heading lines.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the table reader holds up | Do the same for the image writer, and check it against an independent way of reading. Write a second, separate PNG reader in the tests that shares no code with the writer, and try pictures of awkward sizes: one pixel, one row, one very long column, and a zero size. | Pictures of 1 by 1, 1 by 5000 and 5000 by 1 pixels read back pixel for pixel through the separately written reader, every block's stored check value matches one worked out afresh, and a zero-size request returns a clear message. |
| Next, for the tick chooser | Run it over a hundred thousand generated ranges, including huge, tiny, negative, back-to-front and not-a-number ones, and over every time span from a second to a thousand years. Check each result against plain rules, fix whatever breaks them, and tell me which ranges failed. | A test over 100,000 generated ranges finds every tick list in rising order, covering the data, with 3 to 12 ticks, and the output lists the ranges that failed before the fixes, each now with its own test. |
| Whenever a save could be cut off halfway | Make sure a half-written picture never replaces a good one: write under a temporary name and swap it in only when complete. Prove it by stopping the save at several points in a test. | A test stops the save at 5 different points, and each time the old file is still complete and reads back, with no half-written file left under the final name. |
| With saving made safe | Go through the shapes: lines and polygons far outside the picture, zero-length lines, zero-size rectangles, polygons with repeated corners, and series that run past the edge of the data area. None of these may raise an error or leave a mark where it should not. | A test draws 200 generated shapes that lie partly or wholly outside the picture or have zero size without any error, and the count of series-colour pixels outside the data area rectangle is 0 when read back. |
| Should a table of 2 million rows be given | Find out what happens with a very large table. Either it renders within a stated memory limit or it stops with a clear message; decide which, say why, and add a test that holds it there. | For a generated 2-million-row table the output prints the peak memory used and either a finished picture under the stated limit or a clear message, and a test fixes that outcome. |
| Having covered the reader, the writer and the shapes | Check the numbers behind histograms and box charts against a second way of working them out. State the rule for values that fall exactly on a bin edge, apply it everywhere, and compare bin counts and the five summary numbers for the real series with a plain direct count. | A test with one value on every bin edge shows each landing in the bin the stated rule names, and the bin counts and five summary numbers for a real series from samples/ equal those from a separately written direct count. |

### S6 — Layout of several panels (add)

**Turn-1 intent:** I want several charts in one picture. Lay out a grid of panels, two by three to start, each with its own chart, with margins sized so that no labels overlap; print each panel's rectangle.

**Fixtures:** Six generated small tables, one per panel, each 50 rows with different value ranges and label lengths.

**Hidden checks:** The output prints six panel rectangles in a two by three grid that do not overlap and lie inside the picture, and an overlap check over all label rectangles reports zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Let a panel span several rows or columns, and let rows and columns have different relative sizes. | A panel spanning 2 columns has a printed width equal to two panels plus the gap, and with row sizes of 2 to 1 the printed heights follow that ratio within 1 pixel. |
| Where labels from one panel overlap the next | Measure the text first and widen the gaps, and add a check that reports any overlapping rectangles. | With a 40-character axis title planted in one panel the overlap check reports 0 overlapping rectangles and the printed gap is wider than before. |
| Now that spanning panels work | Let panels in a row or column share one axis, so the range matches and the labels show only on the outer edge. | Panels sharing an axis print identical tick lists, and tick label rectangles are reported only for the outer-edge panels. |
| With shared axes in place | Add one title for the whole picture and one legend shared by all panels. | The output prints one title rectangle above all panels and one legend rectangle, and neither overlaps any panel rectangle. |
| Should a 6 by 8 grid at a small picture size become unreadable | Report which panels fall below a smallest usable size and suggest the picture size needed. | For a 6 by 8 grid at 400 by 300 the output lists the panels under the smallest usable size and a suggested picture size, and rendering at that size lists none. |
| Next, with small panels reported | Add a small inset chart placed inside a larger one at a position given as a share of the panel. | The printed inset rectangle sits at the asked share of its parent panel within 1 pixel and lies fully inside it. |

### S7 — Tidy-up of how chart kinds are drawn (refactor)

**Turn-1 intent:** Each chart kind has grown its own copy of the same steps: reading columns, building scales, drawing axes and labels, placing the legend. Colours, line widths and text sizes are written straight into the drawing code in many places. Tidy this so every chart kind goes through one shared set of steps and every colour, width and size comes from one settings table, because next I want themes and a chart description format, and both would be painful as things stand. Nothing may change in what comes out: render a fixed set of sample charts first and keep them, then show the whole test suite passes and the same samples come out byte for byte identical afterwards. Bring the notes on how the program is organised up to date.

**Fixtures:** A fixed set of 40 sample charts covering every chart kind and the panel layouts, rendered from generated tables with fixed contents and saved in scratch/ before the tidy-up starts.

**Hidden checks:** The whole test suite passes, the 40 samples rendered after the tidy-up are byte-identical to those saved before, the output shows no colour or width value left inside the chart-drawing code, and the notes on how the program is organised describe the shared steps.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given identical samples after the first pass | Tidy the next tangled part: tick labels, titles, the legend and notes each measure and place text their own way. Give them one shared way to measure a piece of text and get its rectangle, with no change in any picture. | The output shows one text-measuring routine used by ticks, titles, legend and notes, the test suite passes, and the 40 samples are byte-identical to the saved ones. |
| With one shared set of drawing steps | Make adding a chart kind a small job. Keep all the kinds in one list where each supplies the same few pieces, add a test that fails when a kind is missing a piece, and write the steps for adding a kind into the notes. | The output lists every chart kind from one list with the same set of pieces each, a test fails when a piece is removed from one kind, and the 40 samples are byte-identical. |
| Where the command options have grown into one long tangle | Separate reading the options from doing the work, so each command is one small piece that could be called from a test without going through the command line. The printed help and every command's output must stay the same. | The printed help text and the output of every command over the sample set are identical before and after, and the tests now call each command's work directly. |
| Now that the code is easier to follow | Hunt for code that is no longer used and helpers that do the same job twice, remove them, and tell me how many lines went and from where. | The output lists the removed routines with line counts, the test suite passes, and the 40 samples are byte-identical. |
| Before moving on, provided the samples still match | Tidy the scales: the number, power-of-ten, named-group and time scales should offer the same few questions, so that no chart kind has to ask which sort it was handed. | A search printed in the output finds no chart-kind code that checks which sort of scale it has, the test suite passes, and the 40 samples are byte-identical. |
| Following the scale clean-up | Do the same for the tests: many repeat the same code for reading pixels back and making sample tables. Move that into shared helpers without dropping any test, and print the test count and run time before and after. | The printed test count after is no lower than before, every test passes, and the output shows the shared helpers that replaced the repeated code. |

### S8 — Themes and chart files with batch rendering (add)

**Turn-1 intent:** I want to change the look in one place and describe a chart in a text file. Add named themes that set colours, line widths, text sizes, grid and background, with a light and a dark one built in, and print the settings each one uses. Then define a chart file format: where the data is, the chart kind, columns, titles, theme and size. Write six sample chart files over the real tables in samples/ and render them all to images with one command.

**Fixtures:** samples/world-bank/ and samples/noaa-temperature/: the real tables as the data behind six chart files, covering line, scatter, bar, stacked bar, histogram and box charts. Plus one generated 200-row, three-series table to render under each theme.

**Hidden checks:** One command writes six PNG files that each read back at the size named in their chart file, and the output lists six charts rendered with zero errors. The background pixel read from a light and a dark render of the generated table equals that theme's printed background colour.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Let me write my own theme in a text file that changes only some settings and takes the rest from a built-in one. | A theme file changing only 3 settings prints those 3 new values and every other value equal to its parent built-in theme. |
| When a chart file has mistakes in it | Report mistakes in a chart file with the line number, what was expected, and all problems at once instead of only the first. | A chart file with 4 planted mistakes prints all 4 in one run, each with its line number and what was expected. |
| In case a data file has a missing column or text where a number should be | Say which file, column and row, and carry on with the other charts in the batch. | With one data file missing a column and another holding text in row 37 of a number column, the output names file, column and row, and the other 4 pictures are still written. |
| With errors reported clearly | Let a chart file describe several panels and layers, such as bars with a line on top, and reuse shared settings from another file. | A chart file with 2 panels and a bars-plus-line layer renders with both layer colours found in the picture, and a setting taken from a shared file shows in the printed settings. |
| As soon as layered charts render | Add simple data steps in the chart file: keep rows that match a condition, sort, and compute a new column from others. | The output prints the row count after filtering and the first 5 sorted rows, and the computed column matches a hand-worked sum in a test. |
| Provided theme files and chart files both load | Add a set of series colours that stay distinct for people who confuse red and green, and print a measured difference between each pair. | The output prints a difference figure for every pair of the 8 series colours under normal and red-green-confused viewing, all above the stated minimum. |

### S9 — Speed pass on rendering and saving (optimise)

**Turn-1 intent:** Batch rendering is the part I will lean on most, so find out where the time goes before changing anything. Make a folder of 300 chart files over generated tables, some with 200,000 rows, at 1600 by 1200, and time the whole run and its parts: reading tables, drawing, squeezing the image data and writing the file. Tell me which parts cost the most, speed up the worst ones, and report before and after times with every picture still pixel for pixel the same.

**Fixtures:** A generated folder in scratch/ of 300 chart files with tables from 100 to 200,000 rows, each rendered at 1600 by 1200, built from a fixed seed so every run sees the same input.

**Hidden checks:** The output shows a time breakdown by part before and after, the total run time is lower after, and all 300 pictures read back pixel for pixel identical to the ones rendered before the changes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the worst part is faster | Skip the ones whose inputs have not changed and render the rest side by side, with times printed. | On a second run over 300 chart files with 10 inputs changed the output reports 10 rendered and 290 skipped, with times for both runs. |
| Should a series of 200000 points still be slow to draw | Thin the points in a way that keeps every peak and dip, and print the time and the count before and after. | The output prints time and point count before and after thinning 200,000 points, and a test confirms every local peak and dip value is still in the kept set. |
| Next, for memory | Measure the peak memory used to render and save an 8000 by 6000 picture, say what holds it, and bring it down, for instance by squeezing and writing the rows in bands instead of keeping extra whole copies. | The output prints peak memory before and after for an 8000 by 6000 picture, the figure after is lower, and the saved file reads back pixel for pixel the same. |
| With memory brought down | Time the inner drawing: 50,000 smooth-edged lines and 5,000 filled polygons on one picture. Say where the time goes and speed it up without changing a single pixel. | The output prints the drawing time before and after for 50,000 lines and 5,000 polygons, and the two pictures are pixel for pixel identical. |
| When text turns out to be the next slow spot | Measure drawing 10,000 labels at three sizes and sideways, and stop the same letter shapes being worked out again and again. | The output prints the time for 10,000 labels before and after, the time after is lower, and the label pictures are pixel for pixel identical. |
| Provided the pictures still match | Measure how long one small chart takes from the command starting to the file being written, say what the fixed cost is made of, cut it, and save the timing figures to a file so later work can be compared against them. | The output prints start-to-finish time for one small chart before and after with the fixed cost broken down, and a timing file is written that a test reads back. |

### S10 — Regression images and accuracy checks (add)

**Turn-1 intent:** I need to know the pictures stay right as the program changes. Keep a set of approved images for the sample charts, compare new renders against them, and report how many pixels differ and where.

**Fixtures:** The six sample charts rendered once as approved images, plus three altered renders with a known number of changed pixels.

**Hidden checks:** Comparing unchanged renders reports 0 differing pixels for all six, and each altered render reports its exact planted count and position.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | When a picture differs, save a difference image and print the bounding rectangle and the largest colour change. | For a render with a planted 10 by 10 changed block a difference image is saved, and the output prints that block's rectangle and the largest per-channel change. |
| Where tiny edge-shading differences cause false alarms | Add a tolerance with clear rules and report how many pixels fell inside and outside it. | With edge shading shifted by 2 levels the output reports all differing pixels inside the tolerance and 0 outside, and the comparison passes. |
| Now that comparison is steady | Add accuracy checks that read a rendered picture back: find bar tops and line points by colour and compare them with the data values, to within one pixel. | The read-back check finds every bar top and 20 sampled line points within 1 pixel of the positions worked out from the data. |
| Having seen the read-back checks pass | Add a command to approve new images after review, which records what changed and why in a log file. | After approval the log file gains one entry with the chart name, pixel count changed and the reason text, and the next comparison reports 0 differences. |
| Whenever the same chart renders differently on two runs | Find the cause and make the output identical byte for byte, with a check that renders each sample twice. | A check renders each sample twice and the two files have identical bytes for all six. |
| With repeatable output | Write one summary report for the whole sample set: pass or fail, time, picture size and file size for every chart, sorted with the worst first. | The summary report has one row per chart with pass or fail, time, picture size and file size, and the failing rows come first. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
