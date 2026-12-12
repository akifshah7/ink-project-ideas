# chart-rendering-library — Chart rendering library

## Persona

Data analyst who renders charts from realistic made-up tables and reports the measured numbers and any errors that came back.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I am a data analyst and I need to turn tables of numbers into chart pictures on a machine where I cannot install anything. I want to describe a chart in a short text file and get an image file back that I can drop into a report. The hard parts are writing a correct compressed image file by hand, choosing tick marks that read well for any range of data, drawing clean lines and readable letters with no font files, and fitting titles, legends and several panels without anything overlapping. The product needs a drawing surface, scales and axes, the chart kinds I use every week, its own lettering, a layout step, themes, a chart description format with batch rendering, and a way to prove the pictures have not changed by accident.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Image writer and drawing basics** (add) | I need a blank picture I can draw on and save as a PNG file that reads back correctly. Give me filled rectangles, straight lines and circles, and a command that reads a saved file and prints its size and the colour at any pixel I name. | The saved PNG reads back as 640 by 480 and the inspect command prints the expected colour at 12 named pixels, inside and outside each shape. | A generated 640 by 480 picture holding 5 filled rectangles, 8 straight lines and 4 circles at fixed positions in known colours. | See S1 | None new |
| 2 | **Axes and scales** (add) | Now I need axes. Given the smallest and largest value in my data, pick round tick values, map data values to pixel positions, and draw the two axis lines with tick marks; print the chosen ticks and their pixel positions. | For every range the printed ticks are round numbers that cover the data, and each printed pixel position matches the straight-line mapping in a unit test. | A generated list of 20 value ranges, such as 0 to 97, -3.2 to 14.8 and 0.001 to 0.009, each with a 600 by 400 drawing area. | See S2 | None new |
| 3 | **Line and scatter charts** (add) | Let me plot lines and points. Make a sample table of a few hundred rows with three series, draw them as lines on one chart, and print how many segments were drawn for each series. | The output prints 299 segments for each of the three series, and the saved picture contains pixels in each series colour. | A generated table of 300 rows with an x column and three series: a rising trend, a wave and a noisy flat line. | See S3 | None new |
| 4 | **Bars and histograms** (add) | I need bar charts. Draw a bar for each of twelve groups from a sample table, starting at zero, and print each bar's pixel rectangle so I can check the heights against the values. | The output lists twelve pixel rectangles whose heights are proportional to the values within 1 pixel and whose bottoms all sit on the zero line. | A generated table of twelve month-named groups with one value each between 5 and 95. | See S4 | None new |
| 5 | **Text and legends with a built-in pixel font** (add) | The charts need words. Build a small set of letter shapes into the program, covering letters, digits and common signs, and draw tick labels, axis titles and a chart title; print the pixel width of a few sample strings. | The printed pixel width of each sample string equals the sum of its letter widths plus spacing, and the saved picture has text-colour pixels inside the expected title box. | A generated list of 15 sample strings, such as tick numbers, two axis titles and a chart title, using letters, digits and signs. | See S5 | None new |
| 6 | **Layout of several panels** (add) | I want several charts in one picture. Lay out a grid of panels, two by three to start, each with its own chart, with margins sized so that no labels overlap; print each panel's rectangle. | The output prints six panel rectangles in a two by three grid that do not overlap and lie inside the picture, and an overlap check over all label rectangles reports zero. | Six generated small tables, one per panel, each 50 rows with different value ranges and label lengths. | See S6 | None new |
| 7 | **Time axes** (add) | Much of my data is by date. Accept dates and times on the horizontal axis and pick ticks that fall on natural steps such as hours, days, months or years, depending on the span; print the chosen ticks for several spans. | For each span the printed ticks fall on whole hours, days, month starts or year starts as fits the span, with between 4 and 12 ticks each. | Five generated time series with spans of 6 hours, 10 days, 8 months, 5 years and 40 years, each of 500 stamped rows. | See S7 | None new |
| 8 | **Themes** (add) | I want to change the look in one place. Add named themes that set colours, line widths, text sizes, grid and background, with a light and a dark one built in, and print the settings each one uses. | The output prints the full settings for the light and dark themes, and the background pixel read from each rendered picture equals that theme's printed background colour. | One generated 200-row, three-series table to render under each theme. | See S8 | None new |
| 9 | **Chart files and batch rendering** (add) | I want to describe a chart in a text file: where the data is, the chart kind, columns, titles, theme and size. Define that format, write six sample chart files with sample data, and render them all to images with one command. | One command writes six PNG files that each read back at the size named in their chart file, and the output lists six charts rendered with zero errors. | Six generated chart files, covering line, scatter, bar, stacked bar, histogram and box charts, each with its own data table of 100 to 500 rows. | See S9 | None new |
| 10 | **Regression images and accuracy checks** (add) | I need to know the pictures stay right as the program changes. Keep a set of approved images for the sample charts, compare new renders against them, and report how many pixels differ and where. | Comparing unchanged renders reports 0 differing pixels for all six, and each altered render reports its exact planted count and position. | The six sample charts rendered once as approved images, plus three altered renders with a known number of changed pixels. | See S10 | None new |

## Session plans

### S1 — Image writer and drawing basics (add)

**Turn-1 intent:** I need a blank picture I can draw on and save as a PNG file that reads back correctly. Give me filled rectangles, straight lines and circles, and a command that reads a saved file and prints its size and the colour at any pixel I name.

**Fixtures:** A generated 640 by 480 picture holding 5 filled rectangles, 8 straight lines and 4 circles at fixed positions in known colours.

**Hidden checks:** The saved PNG reads back as 640 by 480 and the inspect command prints the expected colour at 12 named pixels, inside and outside each shape.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add smooth-edged lines at any angle and any thickness, and report how many pixels along a diagonal line are partly shaded. | The output prints a count above zero of partly shaded pixels along a 30-degree line, and a test confirms a 1-pixel and a 5-pixel line cover different pixel totals. |
| If a saved file fails to read back | Check each block of the file against its stored check value and tell me which block is wrong and at what byte. | A test flips one byte in a saved file and the command names the damaged block and its byte offset. |
| Once lines of any angle work | Add filled polygons with any number of corners, including ones with dents, and print the count of filled pixels next to the true area. | For a dented 9-corner polygon the printed filled-pixel count is within 1 percent of the printed true area. |
| Once polygons fill correctly | Add see-through colours so one shape drawn over another blends, and print the blended colour at a pixel where two shapes overlap. | The printed colour at an overlap pixel equals the hand-worked blend of a half-see-through red over solid blue, within 1 level per channel. |
| If a 4000 by 3000 picture takes more than a few seconds to save | Speed up the saving, and print the time and file size before and after. | The output shows save time and file size before and after for a 4000 by 3000 picture, and the faster file reads back pixel for pixel the same. |
| Once large pictures save quickly | Keep anything drawn outside a chosen rectangle from showing, and show the pixel counts inside and outside the rectangle for a line that crosses its edge. | For a line crossing the edge of the chosen rectangle the output shows a non-zero pixel count inside and exactly 0 outside. |

### S2 — Axes and scales (add)

**Turn-1 intent:** Now I need axes. Given the smallest and largest value in my data, pick round tick values, map data values to pixel positions, and draw the two axis lines with tick marks; print the chosen ticks and their pixel positions.

**Fixtures:** A generated list of 20 value ranges, such as 0 to 97, -3.2 to 14.8 and 0.001 to 0.009, each with a 600 by 400 drawing area.

**Hidden checks:** For every range the printed ticks are round numbers that cover the data, and each printed pixel position matches the straight-line mapping in a unit test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a scale that goes up in powers of ten, with smaller marks in between, and refuse zero or negative values with a clear message. | For a range of 3 to 40,000 the printed main ticks are 1, 10, 100, 1000, 10000 and 100000 with 8 small marks between each pair, and a zero input returns a clear error message. |
| If ticks come out as awkward numbers like 0.30000000000000004 | Fix the tick choice and number text so labels are short and exact, and show them for ten different ranges. | The printed labels for ten ranges contain no label longer than 8 characters and none with a long run of repeated digits. |
| Once the power-of-ten scale works | Let me set the axis limits myself, flip an axis, and ask for a rough number of ticks. | A test sets limits of 5 to 55, flips the axis and asks for about 4 ticks, and the output shows 3 to 6 ticks with pixel positions running the other way. |
| Once limits can be set by hand | Add grid lines behind the data area and a second vertical axis on the right with its own range. | Reading the saved picture back finds grid-colour pixels on every tick row, and the printed right-axis ticks cover its own separate range. |
| If all values are the same or the range is tiny, such as 1000000.001 to 1000000.002 | Still give a sensible axis, and explain in the output what was done. | For all-equal data and for 1000000.001 to 1000000.002 the output lists at least 3 distinct ticks and a line saying how the range was widened or offset. |
| Once odd ranges are handled | Add a scale for named groups with even spacing, and print where each of 40 group names lands. | The output lists 40 group names with pixel positions whose neighbouring gaps differ by no more than 1 pixel. |

### S3 — Line and scatter charts (add)

**Turn-1 intent:** Let me plot lines and points. Make a sample table of a few hundred rows with three series, draw them as lines on one chart, and print how many segments were drawn for each series.

**Fixtures:** A generated table of 300 rows with an x column and three series: a rising trend, a wave and a noisy flat line.

**Hidden checks:** The output prints 299 segments for each of the three series, and the saved picture contains pixels in each series colour.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add point markers in five shapes with a chosen size and outline, and a scatter chart with 2000 points. | The picture holds pixels for all five marker shapes at the chosen size, and the output reports 2000 points drawn for the scatter chart. |
| If lines run outside the data area | Cut them at the edge of the data area exactly, and show the pixel count outside it is zero. | The output reports 0 series-colour pixels outside the data area rectangle, confirmed by reading the picture back. |
| Once markers work | Handle gaps in the data: a missing value should break the line instead of joining across, and the output should say how many breaks there were. | With 7 missing values planted in one series the output reports 7 breaks, and no series pixels appear in the columns of the gaps. |
| Once gaps are handled | Add dashed and dotted line styles, stepped lines, and a shaded band between two series. | Reading pixels along a dashed line shows the on and off run lengths that were set, and the count of band-colour pixels between two series is within 2 percent of the computed area. |
| If a series of 200000 points is slow to draw | Thin the points in a way that keeps every peak and dip, and print the time and the count before and after. | The output prints time and point count before and after thinning 200,000 points, and a test confirms every local peak and dip value is still in the kept set. |
| Once large series draw quickly | Add error bars on points and a scatter chart where a fourth column sets the marker size, with the size range printed. | The output prints the smallest and largest marker size used, and a test finds each error bar's pixel length matches its value within 1 pixel. |

### S4 — Bars and histograms (add)

**Turn-1 intent:** I need bar charts. Draw a bar for each of twelve groups from a sample table, starting at zero, and print each bar's pixel rectangle so I can check the heights against the values.

**Fixtures:** A generated table of twelve month-named groups with one value each between 5 and 95.

**Hidden checks:** The output lists twelve pixel rectangles whose heights are proportional to the values within 1 pixel and whose bottoms all sit on the zero line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add side-by-side bars for several series in each group and stacked bars, and print the stack totals. | With 3 series per group the output lists 36 side-by-side rectangles that do not overlap, and the printed stack totals equal the row sums of the table. |
| If negative values draw in the wrong direction | Make bars hang below the zero line for negative values and keep the zero line visible. | For a table with 4 negative values those bars' rectangles lie below the zero-line pixel row, and that row still holds axis-colour pixels. |
| Once grouped and stacked bars work | Add a histogram: sort 5000 sample values into bins, pick the bin width by a stated rule, and print the bin edges and counts. | The printed bin counts for 5000 generated values sum to 5000, the bin width matches the stated rule, and the edges are evenly spaced. |
| Once the histogram works | Let me give my own bin edges, including uneven ones, and choose between counts and share of the total. | With uneven edges given by hand the printed counts match a direct count in a test, and the share-of-total output sums to 1.0. |
| If values fall exactly on a bin edge | State the rule for which bin gets them, apply it everywhere, and add a check with values on every edge. | A test with one value on every bin edge shows each landing in the bin the stated rule names, with the last edge included as stated. |
| Once the edge rule is settled | Add sideways bars and a box-and-whisker chart with the five summary numbers printed for each group. | The printed minimum, lower quarter, median, upper quarter and maximum for each of 6 groups match values worked out separately in a test, and sideways bar widths track the values within 1 pixel. |

### S5 — Text and legends with a built-in pixel font (add)

**Turn-1 intent:** The charts need words. Build a small set of letter shapes into the program, covering letters, digits and common signs, and draw tick labels, axis titles and a chart title; print the pixel width of a few sample strings.

**Fixtures:** A generated list of 15 sample strings, such as tick numbers, two axis titles and a chart title, using letters, digits and signs.

**Hidden checks:** The printed pixel width of each sample string equals the sum of its letter widths plus spacing, and the saved picture has text-colour pixels inside the expected title box.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add text at two or three sizes and text turned on its side for the vertical axis title. | The printed widths at sizes 1, 2 and 3 are exact multiples of the base width, and the sideways title's pixel box is taller than it is wide. |
| If a character has no shape | Draw a clear stand-in box and list the missing characters in the output instead of failing. | A string with 3 unsupported characters renders without error, and the output lists exactly those 3 characters as missing. |
| Once sideways text works | Add a legend with a colour sample and name for each series, placed in a corner I choose or outside the data area. | The printed legend rectangle sits in the chosen corner or fully outside the data area, and each of 4 colour samples is found at its printed position. |
| Once the legend appears | Stop tick labels from running into each other: skip, shorten or tilt them, and report which was done. | For 30 long tick labels the output names the action taken, skip, shorten or tilt, and a test finds no two label rectangles overlapping. |
| If long titles run off the picture | Wrap them onto more lines or cut them with a mark, and report the final line count. | A 200-character title yields a printed line count above 1, and every line's pixel width is no more than the picture width. |
| Once long text is handled | Add notes with arrows that point at a data value, and value labels on top of bars that stay inside the picture. | Each note's arrow tip is within 2 pixels of the data point's pixel position, and every value label's rectangle lies inside the picture. |

### S6 — Layout of several panels (add)

**Turn-1 intent:** I want several charts in one picture. Lay out a grid of panels, two by three to start, each with its own chart, with margins sized so that no labels overlap; print each panel's rectangle.

**Fixtures:** Six generated small tables, one per panel, each 50 rows with different value ranges and label lengths.

**Hidden checks:** The output prints six panel rectangles in a two by three grid that do not overlap and lie inside the picture, and an overlap check over all label rectangles reports zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let a panel span several rows or columns, and let rows and columns have different relative sizes. | A panel spanning 2 columns has a printed width equal to two panels plus the gap, and with row sizes of 2 to 1 the printed heights follow that ratio within 1 pixel. |
| If labels from one panel overlap the next | Measure the text first and widen the gaps, and add a check that reports any overlapping rectangles. | With a 40-character axis title planted in one panel the overlap check reports 0 overlapping rectangles and the printed gap is wider than before. |
| Once spanning panels work | Let panels in a row or column share one axis, so the range matches and the labels show only on the outer edge. | Panels sharing an axis print identical tick lists, and tick label rectangles are reported only for the outer-edge panels. |
| Once shared axes work | Add one title for the whole picture and one legend shared by all panels. | The output prints one title rectangle above all panels and one legend rectangle, and neither overlaps any panel rectangle. |
| If a 6 by 8 grid at a small picture size becomes unreadable | Report which panels fall below a smallest usable size and suggest the picture size needed. | For a 6 by 8 grid at 400 by 300 the output lists the panels under the smallest usable size and a suggested picture size, and rendering at that size lists none. |
| Once small panels are reported | Add a small inset chart placed inside a larger one at a position given as a share of the panel. | The printed inset rectangle sits at the asked share of its parent panel within 1 pixel and lies fully inside it. |

### S7 — Time axes (add)

**Turn-1 intent:** Much of my data is by date. Accept dates and times on the horizontal axis and pick ticks that fall on natural steps such as hours, days, months or years, depending on the span; print the chosen ticks for several spans.

**Fixtures:** Five generated time series with spans of 6 hours, 10 days, 8 months, 5 years and 40 years, each of 500 stamped rows.

**Hidden checks:** For each span the printed ticks fall on whole hours, days, month starts or year starts as fits the span, with between 4 and 12 ticks each.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Format labels to suit the step, and show the year or day only where it changes. | The printed labels use a form fitting the step, and the year or day text appears only on the first tick and where it changes. |
| If month or year ticks drift because months differ in length | Place them on true calendar boundaries, including leap years, with a check across 30 years. | A check across 30 years confirms every month tick is on day 1 and every year tick on 1 January, including a 29 February in each leap year where asked. |
| Once calendar ticks are right | Read dates in several written forms from the data file and report the row number of any that cannot be read. | A data file with dates in 4 written forms and 5 planted bad rows loads the good rows and prints the row numbers of the 5 bad ones. |
| Once date reading is strict | Add gathering into daily, weekly or monthly totals or averages before plotting, with the row counts printed. | The printed row counts for daily, weekly and monthly gathering sum to the input row count, and the totals match a separate sum in a test. |
| If data has gaps at weekends | Add an option to squeeze out days with no data so the line does not show long flat stretches, and mark where the breaks are. | With weekends missing from 60 days of data the output lists the break positions, and the squeezed axis has no pixel gap wider than one day step. |
| Once gaps can be squeezed out | Add shaded date ranges and vertical marker lines for named events, with labels that do not overlap. | The output prints pixel ranges for 3 shaded date spans and 5 event lines, and no two event label rectangles overlap. |

### S8 — Themes (add)

**Turn-1 intent:** I want to change the look in one place. Add named themes that set colours, line widths, text sizes, grid and background, with a light and a dark one built in, and print the settings each one uses.

**Fixtures:** One generated 200-row, three-series table to render under each theme.

**Hidden checks:** The output prints the full settings for the light and dark themes, and the background pixel read from each rendered picture equals that theme's printed background colour.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me write my own theme in a text file that changes only some settings and takes the rest from a built-in one. | A theme file changing only 3 settings prints those 3 new values and every other value equal to its parent built-in theme. |
| If a theme file has an unknown setting or a bad colour | Name the line and the problem, and suggest the nearest valid setting name. | A theme file with one misspelt setting and one bad colour prints both line numbers, both problems and the nearest valid setting name. |
| Once theme files load | Add a set of series colours that stay distinct for people who confuse red and green, and print a measured difference between each pair. | The output prints a difference figure for every pair of the 8 series colours under normal and red-green-confused viewing, all above the stated minimum. |
| Once the colour set is checked | Add colour ramps for values, both one-directional and two-directional around a midpoint, and a heat-map chart that uses them with a colour key. | A 20 by 20 generated heat map has cell pixels matching the ramp colour for each value, and the two-directional ramp gives its neutral colour exactly at the midpoint value. |
| If text is hard to tell from the background in some theme | Measure the contrast of every text and background pair and warn about any below a stated level. | The output prints a contrast figure for each text and background pair in every theme and warns on a planted grey-on-grey pair below the stated level. |
| Once contrast is reported | Add a print theme that uses only greys and tells series apart by dash style and marker shape. | Every pixel in a print-theme picture has equal red, green and blue values, and the output lists a different dash and marker pairing for each of 6 series. |

### S9 — Chart files and batch rendering (add)

**Turn-1 intent:** I want to describe a chart in a text file: where the data is, the chart kind, columns, titles, theme and size. Define that format, write six sample chart files with sample data, and render them all to images with one command.

**Fixtures:** Six generated chart files, covering line, scatter, bar, stacked bar, histogram and box charts, each with its own data table of 100 to 500 rows.

**Hidden checks:** One command writes six PNG files that each read back at the size named in their chart file, and the output lists six charts rendered with zero errors.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report mistakes in a chart file with the line number, what was expected, and all problems at once instead of only the first. | A chart file with 4 planted mistakes prints all 4 in one run, each with its line number and what was expected. |
| If a data file has a missing column or text where a number should be | Say which file, column and row, and carry on with the other charts in the batch. | With one data file missing a column and another holding text in row 37 of a number column, the output names file, column and row, and the other 4 pictures are still written. |
| Once errors are clear | Let a chart file describe several panels and layers, such as bars with a line on top, and reuse shared settings from another file. | A chart file with 2 panels and a bars-plus-line layer renders with both layer colours found in the picture, and a setting taken from a shared file shows in the printed settings. |
| Once layered charts render | Add simple data steps in the chart file: keep rows that match a condition, sort, and compute a new column from others. | The output prints the row count after filtering and the first 5 sorted rows, and the computed column matches a hand-worked sum in a test. |
| If a folder of 300 chart files is slow to render | Skip the ones whose inputs have not changed and render the rest side by side, with times printed. | On a second run over 300 chart files with 10 inputs changed the output reports 10 rendered and 290 skipped, with times for both runs. |
| Once the batch is fast | Add a second output as a vector drawing text file, and check that it lists the same shapes as the pixel picture. | The vector text file's counts of rectangles, lines and text items equal the shape counts printed for the pixel render of the same chart. |

### S10 — Regression images and accuracy checks (add)

**Turn-1 intent:** I need to know the pictures stay right as the program changes. Keep a set of approved images for the sample charts, compare new renders against them, and report how many pixels differ and where.

**Fixtures:** The six sample charts rendered once as approved images, plus three altered renders with a known number of changed pixels.

**Hidden checks:** Comparing unchanged renders reports 0 differing pixels for all six, and each altered render reports its exact planted count and position.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | When a picture differs, save a difference image and print the bounding rectangle and the largest colour change. | For a render with a planted 10 by 10 changed block a difference image is saved, and the output prints that block's rectangle and the largest per-channel change. |
| If tiny edge-shading differences cause false alarms | Add a tolerance with clear rules and report how many pixels fell inside and outside it. | With edge shading shifted by 2 levels the output reports all differing pixels inside the tolerance and 0 outside, and the comparison passes. |
| Once comparison is steady | Add accuracy checks that read a rendered picture back: find bar tops and line points by colour and compare them with the data values, to within one pixel. | The read-back check finds every bar top and 20 sampled line points within 1 pixel of the positions worked out from the data. |
| Once the read-back checks pass | Add a command to approve new images after review, which records what changed and why in a log file. | After approval the log file gains one entry with the chart name, pixel count changed and the reason text, and the next comparison reports 0 differences. |
| If the same chart renders differently on two runs | Find the cause and make the output identical byte for byte, with a check that renders each sample twice. | A check renders each sample twice and the two files have identical bytes for all six. |
| Once output is repeatable | Write one summary report for the whole sample set: pass or fail, time, picture size and file size for every chart, sorted with the worst first. | The summary report has one row per chart with pass or fail, time, picture size and file size, and the failing rows come first. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
