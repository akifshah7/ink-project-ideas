# optical-character-recognition-engine — Optical character recognition engine

## Persona

A records digitisation lead who tries each change on generated page images with known text and reports the error rates, counts and messages the commands printed.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder is a CMake project for one executable, glyphread, written in C++, with a CTest smoke test. The smoke check prints the name and the width, height and count of black pixels of a built-in 5 by 7 dot pattern of the letter A. Use only the C++ standard library, with no outside code and no network access. Rendered pages, truth files, trained models and reports go under scratch/, which is not kept in the repository and is kept under 30 MB in total.

## Product thinking

I need an engine that reads the text off page images, and because I must know exactly how well it reads, it has to make its own test pages: render known text in several typefaces, then tilt, blur, speckle and thin them the way scanning does. The hard parts are pages with uneven light and skew, telling the gap between letters from the gap between words, letters that touch or break apart so one blob is not one character, look-alikes such as the letter O and zero, and a word model that fixes misreadings without rewriting numbers and names. It needs a page renderer with truth files, cleaning and deskewing, line, word and column finding, a trained character recogniser, splitting and joining by search over cut points, dictionary and letter-sequence correction, scoring by edit distance against the known text, and batch runs with accuracy reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Page renderer with known text and positions** (add) | Let's make an optical character recognition engine in C++ named glyphread, which reads text from page images and is scored against text it knows. Since the score has to be exact, it must first make its own pages. Define typefaces inside the program as strokes, render lines of text onto grey page images saved as plain picture files, and write beside each page a truth file with every character, its box, and the line and word it belongs to. | Each page's truth file lists as many characters as the text has non-space characters, every truth box contains black pixels and no box overlaps another on its line, and the same seed renders a page with the same checksum. | Twelve rendered pages of 800 by 1000 grey pixels, about 0.8 MB each in scratch/, each with 30 to 40 lines of text drawn from a built-in list of 2,000 common words plus seeded numbers and dates. | See S1 | None new |
| 2 | **Cleaning the page: threshold, specks and tilt** (add) | Before anything can be read the page has to be made clean: decide which pixels are ink, remove specks without removing dots, and work out how far the page is tilted and turn it back. Do this for pages with even and uneven light, and measure each step against the clean render and the recorded tilt. | The tilt estimate is within 0.1 degree of the recorded tilt on all 40 pages, and after cleaning the share of pixels that differ from the clean black-and-white page is printed per page and is under 2 percent on average. | Forty pages rendered in memory with tilts from minus 5 to 5 degrees, grain, specks and fading light, with their clean versions and truth files. | See S2 | None new |
| 3 | **Finding lines, words and reading order** (add) | Now find the structure of a cleaned page: join ink pixels into blobs, gather blobs into text lines, split lines into words by their gaps, and put everything in reading order, including two-column pages. Score what is found against the truth files. | At least 99 percent of truth lines are found, the word count is right on at least 97 percent of lines, and the reading order of lines equals the truth on all 20 two-column pages. | The 40 cleaned pages from the previous step plus 20 two-column pages, all with truth files. | See S3 | None new |
| 4 | **Cleaning and labelling at batch speed** (optimise) | A real job is tens of thousands of pages, so the front end has to be quick. Measure pages per second for cleaning and structure finding over 200 pages of 1000 by 1000 rendered in memory one at a time, and tell me where the time goes between the local ink level, the tilt search, turning the page and blob labelling. Make the worst faster and report before and after with identical results. | A table prints pages per second before and after with time split by stage, the after figure is higher, and the 40 reference checksums and box lists are identical. | 200 pages of 1000 by 1000 rendered in memory one at a time and discarded after use, with the cleaned-page checksums and box lists of the first 40 saved as the reference. | See S4 | None new |
| 5 | **Recognising single characters** (add) | Now read the characters. Take each character box, bring it to a standard size, describe its shape with measured features, and train a recogniser on tens of thousands of rendered examples in all typefaces and kinds of damage. Start with a simple match to the nearest stored example so there is a yardstick, then train a proper classifier, written from scratch, and compare. | On the held-back samples the trained classifier is right at least 98 percent of the time on lightly damaged characters and 93 percent on heavily damaged ones, both above the nearest-example yardstick, and a table of the most frequent mix-ups is printed. | 60,000 character samples rendered in memory over 80 characters, 9 typeface variants, 4 sizes and seeded damage, split by seed into 50,000 for training and 10,000 held back. | See S5 | None new |
| 6 | **An honest score and awkward pages** (reliability) | Every later decision will rest on the error rates this prints, so go looking for faults yourself, starting with the scoring, then every awkward page you can think of: blank, a single character, nearly all black, a few pixels across, tilted 15 degrees, upside down, a column of digits. Fix what you find, each with a test that would have caught it, and tell me what turned up. | The scorer agrees with an independent second method on all 10,000 pairs, every awkward page gives a sensible result or a clear message with no crash, and the reply lists each fault found beside its new test. | 10,000 seeded pairs of short strings for the scorer, 60 awkward pages rendered in memory, and 200 damaged picture and model files generated in memory. | See S6 | None new |
| 7 | **One page model that every stage fills in** (refactor) | The stages hand each other loose lists of boxes and side arrays that must be kept in step by hand, each works out line geometry again for itself, and each writes its own debugging output. The next two steps need to carry alternatives, several ways of cutting a word and several candidate characters with scores, and there is nowhere to put them. Reshape the code around one page model, page, blocks, lines, words, character candidates, that each stage takes and adds to, with one saved text form. No result may change, and the notes on how the program is organised need bringing up to date. | The whole test suite passes, the text, boxes and error rates for the 60 pages are byte-identical before and after, and the notes describe the page model and which stage fills in which part. | Reference outputs saved in scratch/ before the work: recognised text, box lists and error rates for 60 pages across all typefaces and damage levels, about 3 MB. | See S7 | None new |
| 8 | **Splitting touching and joining broken letters** (add) | On heavy-ink pages letters run together and on thin-ink pages they fall apart, so one blob is not one character. For each word, propose many places it might be cut, and choose the set of cuts whose pieces the recogniser likes best taken as a whole, by a search over all cut sequences that builds the best answer from the best answers to shorter stretches, not by cutting greedily. | Character error on the heavy-ink and thin-ink pages falls by at least half against one blob per character, both figures printed, and on the 60 reference pages it rises by no more than 0.1 points. | 40 heavy-ink pages and 40 thin-ink pages rendered in memory in all three typefaces, plus the 60 reference pages to make sure clean text is not harmed. | See S8 | None new |
| 9 | **Word model and correction** (add) | The recogniser sees one character at a time; a reader knows that a word spelled r, n, o, d, e, r, n is modern. Add a word model, a dictionary and statistics of which letters follow which, and combine it with the recogniser's scores to choose the most likely reading of each word. It must not turn numbers, names and reference codes into dictionary words. | Character error on the damaged pages falls by at least 30 percent relative to the best cutting alone, and on the 20 mixed pages under 0.2 percent of words that were right before correction are wrong after it. | The 80 damaged pages and 60 reference pages, the built-in 2,000-word list, 200,000 words of generated text for letter statistics, and 20 pages where a fifth of the words are numbers, invented names and codes. | See S9 | None new |
| 10 | **Batch runs, outputs and the accuracy ledger** (add) | Put it to work on batches. Read a whole set of pages, write for each the plain text in reading order and a positions file with every word, its box and its confidence, carry on after an interruption without redoing finished pages, and produce the accuracy ledger I will use to decide what can be trusted without checking by hand. | The run writes 300 text files and 300 positions files, the ledger prints character and word error for every typeface, damage level and tilt, and its overall figure equals the error worked out from all 300 pages taken together. | A set of 300 pages rendered on demand from seeds across 3 typefaces, 5 damage levels and 4 tilts, at most 10 kept on disk at once, with outputs of about 6 MB in scratch/. | See S10 | None new |

## Session plans

### S1 — Page renderer with known text and positions (add)

**Turn-1 intent:** Let's make an optical character recognition engine in C++ named glyphread, which reads text from page images and is scored against text it knows. Since the score has to be exact, it must first make its own pages. Define typefaces inside the program as strokes, render lines of text onto grey page images saved as plain picture files, and write beside each page a truth file with every character, its box, and the line and word it belongs to.

**Fixtures:** Twelve rendered pages of 800 by 1000 grey pixels, about 0.8 MB each in scratch/, each with 30 to 40 lines of text drawn from a built-in list of 2,000 common words plus seeded numbers and dates.

**Hidden checks:** Each page's truth file lists as many characters as the text has non-space characters, every truth box contains black pixels and no box overlaps another on its line, and the same seed renders a page with the same checksum.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After pages and truth files agree on character counts | Give me three typefaces, a plain upright one, one with small end strokes and one of fixed width, each also in bold and slanted, covering capitals, small letters, digits and 18 punctuation marks, with letters of their own widths and smooth grey edges. | A table lists all 9 variants with 80 characters each, every character's picture checksum differs from every other in its variant, and the fixed-width face reports one width for all characters. |
| With nine variants drawn | Lay pages out like real documents: margins, paragraphs, ragged or evened-out right edges, a larger heading, and two-column pages, recording the reading order in the truth file. | A two-column page's truth file gives line numbers that run down the left column before the right, evened-out lines end within 1 pixel of the right margin, and heading characters are at least 1.5 times body height. |
| To make pages look scanned | Add seeded damage, each kind with its amount recorded: tilt up to 5 degrees either way, blur, grain, scattered specks, light that fades across the page, ink that spreads or thins, and low contrast. Truth boxes must follow the tilt. | For a page tilted 3 degrees the truth box corners equal the clean corners turned by 3 degrees within 1 pixel, the measured spread of grain on a blank patch is within 5 percent of the amount asked for, and thinning lowers the black pixel count. |
| For the text itself | Make the text generator richer: sentences with capitals and punctuation, numbers, dates, invented names built from syllables, reference codes mixing letters and digits, and words broken with a hyphen at line ends. Print how often each character occurs. | Over 200 generated pages every one of the 80 characters appears at least 50 times, about a fifth of the words are numbers, names or codes, and the truth file marks each hyphenated break. |
| Where plain picture files are read back | Read and write the plain grey layout strictly: comments in the header, any spacing, a top value other than 255, and a clear message for anything malformed. | Ten awkward but legal files load with the right sizes and checksums, 10 malformed ones each give a message naming the offset, and a page written and read back is identical. |
| Now that single pages work | Add a command that makes a set of pages on a ladder of difficulty from clean to badly damaged, with a list file giving each page's seed, typeface and damage amounts, able to render to memory only so large sets need no disk. | A set of 200 pages rendered in memory prints 200 lines in its list with 5 difficulty levels of 40 pages each, and rendering page 137 alone gives the same checksum as inside the set. |

### S2 — Cleaning the page: threshold, specks and tilt (add)

**Turn-1 intent:** Before anything can be read the page has to be made clean: decide which pixels are ink, remove specks without removing dots, and work out how far the page is tilted and turn it back. Do this for pages with even and uneven light, and measure each step against the clean render and the recorded tilt.

**Fixtures:** Forty pages rendered in memory with tilts from minus 5 to 5 degrees, grain, specks and fading light, with their clean versions and truth files.

**Hidden checks:** The tilt estimate is within 0.1 degree of the recorded tilt on all 40 pages, and after cleaning the share of pixels that differ from the clean black-and-white page is printed per page and is under 2 percent on average.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After tilt is recovered to a tenth of a degree | Choose one ink level for the whole page from its histogram, by finding the split that best separates the pixels into a dark group and a light group. | For a made-up picture with half its pixels around 60 and half around 190 the split lands within 5 of 125, and on evenly lit pages the ink pixels match the clean page to within 1 percent. |
| Where light fades across the page | Use a level that varies from place to place, worked out from the mean and spread of the pixels in a window round each one. | On the 10 pages with fading light the single level leaves more than 5 percent of pixels wrong while the local level leaves under 1.5 percent, both printed per page. |
| For the tilt estimate | Offer two ways and compare them: turn the page through candidate angles, coarse then fine, and score how sharply the rows of ink stand out; and let the bottom points of characters vote for the straight lines they could lie on. | Both ways are within 0.1 degree on the 40 pages, their mean error and time per page are printed, and on a page with only 3 lines of text the reply says which holds up better. |
| With specks all over some pages | Remove specks by the size and loneliness of each blob, without eating the dots of i and j, full stops, commas or colons. | On the speckled pages at least 95 percent of planted specks are removed and at least 99 percent of the dots and stops listed in the truth file survive. |
| Since turning a picture blurs it | Compare turning the grey page back before deciding on ink with turning the black-and-white page after, and keep whichever preserves stroke thickness best. | Mean stroke thickness after cleaning is printed for both orders against the clean page, and the kept order is within 0.3 pixel of the clean value. |
| Should a page come with black borders or reversed colours | Detect and trim dark bands along the edges left by scanning, and detect a page that is light text on dark and reverse it. | Ten pages with planted borders of 10 to 60 pixels are trimmed to within 2 pixels of the true edge, and 10 reversed pages are all detected with no clean page falsely reversed. |

### S3 — Finding lines, words and reading order (add)

**Turn-1 intent:** Now find the structure of a cleaned page: join ink pixels into blobs, gather blobs into text lines, split lines into words by their gaps, and put everything in reading order, including two-column pages. Score what is found against the truth files.

**Fixtures:** The 40 cleaned pages from the previous step plus 20 two-column pages, all with truth files.

**Hidden checks:** At least 99 percent of truth lines are found, the word count is right on at least 97 percent of lines, and the reading order of lines equals the truth on all 20 two-column pages.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After lines and words are scored against truth | Label the blobs in two sweeps, merging labels that turn out to touch, and record each blob's box, area and centre. | A made-up page of 500 separate dots reports 500 blobs, a spiral drawn as one stroke reports 1, and blob areas add up to the page's black pixel count. |
| With blobs in hand | Fit each line properly: a straight baseline through the bottoms of the letters that sit on it, ignoring tails that hang below, and the height of the small letters. | The fitted baseline is within 1 pixel of the truth baseline along the whole line on 98 percent of lines, and the small-letter height is within 1 pixel of the truth. |
| Where letter gaps and word gaps are close in size | Decide per line which gaps are word gaps by splitting the gap sizes into two groups, and handle evened-out lines whose word gaps are stretched and the fixed-width face whose letter gaps are wide. | Word counts per line equal the truth on at least 97 percent of lines for each of the three typefaces separately, with the three figures printed. |
| For pages in columns | Cut the page along its widest white gaps, across and down in turn, until only single blocks remain, and order the blocks as a reader would, with a heading across both columns read first. | On the 20 two-column pages every block boundary falls in the truth gutter and the heading is first in the order on each page. |
| Near the top and bottom of a line | Attach small marks to the right line: dots above i and j, quote marks, commas and tails that sit closer to the neighbouring line than to their own. | At least 99 percent of the small marks listed in the truth files are attached to their truth line, and no line loses a comma to the line below. |
| To score boxes and not only counts | Match found word boxes to truth boxes by how much they overlap and report the share found and the share of found boxes that are real, and write an overlay picture with the boxes drawn in. | For a page scored against its own truth both shares are 100 percent, on the 60 pages both are printed and above 97 percent, and the overlay differs from the page only in box outline pixels. |

### S4 — Cleaning and labelling at batch speed (optimise)

**Turn-1 intent:** A real job is tens of thousands of pages, so the front end has to be quick. Measure pages per second for cleaning and structure finding over 200 pages of 1000 by 1000 rendered in memory one at a time, and tell me where the time goes between the local ink level, the tilt search, turning the page and blob labelling. Make the worst faster and report before and after with identical results.

**Fixtures:** 200 pages of 1000 by 1000 rendered in memory one at a time and discarded after use, with the cleaned-page checksums and box lists of the first 40 saved as the reference.

**Hidden checks:** A table prints pages per second before and after with time split by stage, the after figure is higher, and the 40 reference checksums and box lists are identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first timings | The local ink level adds up a whole window for every pixel. Use running tables of sums, and of sums of squares, so each window costs the same however large it is, with the answer unchanged. | Time for the local level on a 1000 by 1000 page is printed before and after, lower after, and the black-and-white result is identical on all 200 pages. |
| If the tilt search is now the largest share | Stop turning the whole page for every candidate angle. Work from a small set of points such as the bottoms of blobs. | Tilt search time per page is printed before and after, lower after, and the angle chosen is the same to a hundredth of a degree on all 200 pages. |
| For blob labelling | Label runs of black pixels along each row and not single pixels. | Labelling time per page is printed before and after, lower after, and blob counts, boxes and areas are identical. |
| With time down, memory | Pack black-and-white pages one bit to a pixel, reuse working buffers from page to page, and report peak memory. | Peak memory per page is printed before and after, lower after, and it does not grow between page 10 and page 200. |
| Since pages are independent | Process pages on several threads from the standard library, with results that do not depend on the thread count or the order pages finish. | Runs on 1, 2, 4 and 8 threads give identical checksums and box lists in the same order, and pages per second rise from 1 thread to 4. |

### S5 — Recognising single characters (add)

**Turn-1 intent:** Now read the characters. Take each character box, bring it to a standard size, describe its shape with measured features, and train a recogniser on tens of thousands of rendered examples in all typefaces and kinds of damage. Start with a simple match to the nearest stored example so there is a yardstick, then train a proper classifier, written from scratch, and compare.

**Fixtures:** 60,000 character samples rendered in memory over 80 characters, 9 typeface variants, 4 sizes and seeded damage, split by seed into 50,000 for training and 10,000 held back.

**Hidden checks:** On the held-back samples the trained classifier is right at least 98 percent of the time on lightly damaged characters and 93 percent on heavily damaged ones, both above the nearest-example yardstick, and a table of the most frequent mix-ups is printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the trained classifier beats the yardstick | Compare shape descriptions: raw pixels on a small grid, ink density in zones, and the direction of the outline at each edge pixel counted in 8 directions over a 4 by 4 grid of zones. | A table prints held-back accuracy for each description alone and combined, and the outline directions do better than raw pixels on the heavily damaged samples. |
| With the features chosen | Make the classifier a small network with one hidden layer, trained in small batches by following the slope of the error downhill from seeded starting weights, and check the slopes it computes against slopes measured by nudging each weight. | Computed and measured slopes agree to within 0.00001 on a small test network, the training error printed per pass falls, and a model saved to a file and loaded again gives identical answers on the 10,000 samples. |
| For look-alikes that shape alone cannot separate | Use where a character sits and how big it is relative to its line: zero against capital O, one against small l and capital I, comma against apostrophe, capital against small c, o, s, v, w, x and z. | Mix-ups among the listed pairs on characters cut from 40 pages fall by at least half once position and relative size are added, with counts printed before and after. |
| When the classifier says how sure it is | Make that figure mean something: among answers given with 90 percent confidence about 90 percent should be right. Tune it on a held-back set and print a table by confidence band. | The table shows stated confidence and actual accuracy per band over the 10,000 samples, and the average gap between them is under 5 points. |
| To score whole pages and not single characters | Line up the recognised text with the truth text by the cheapest sequence of insertions, deletions and substitutions, and report the character error rate and word error rate. | Two short words that differ by one substitution, a second substitution and one insertion score 3, a page scored against its own truth scores 0, and the clean pages come out under 2 percent character error. |
| Given a typeface never seen in training | Hold one typeface variant out of training entirely, measure on it, then add it and measure again. | Accuracy on the held-out slanted end-stroke face is printed for both trainings, and the reply says how large the gap is and which characters suffer most. |
| Unless training is repeatable it cannot be trusted | Make training give the same model every time for the same seed, and guard the split so no held-back sample is ever trained on. | Two trainings with one seed write byte-identical model files, and a test fails if any held-back sample's seed appears in the training set. |

### S6 — An honest score and awkward pages (reliability)

**Turn-1 intent:** Every later decision will rest on the error rates this prints, so go looking for faults yourself, starting with the scoring, then every awkward page you can think of: blank, a single character, nearly all black, a few pixels across, tilted 15 degrees, upside down, a column of digits. Fix what you find, each with a test that would have caught it, and tell me what turned up.

**Fixtures:** 10,000 seeded pairs of short strings for the scorer, 60 awkward pages rendered in memory, and 200 damaged picture and model files generated in memory.

**Hidden checks:** The scorer agrees with an independent second method on all 10,000 pairs, every awkward page gives a sensible result or a clear message with no crash, and the reply lists each fault found beside its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the scorer under test | Write a second scorer separately and, for strings up to 6 characters, a third that simply tries every way of lining them up. Check the properties any distance must have. | All three agree on the short pairs, the distance from a string to itself is 0, it is the same in both directions, and over 10,000 seeded triples it never beats going through a third string. |
| For pages with almost nothing on them | Make sure a blank or grainy page yields empty text and not characters conjured from specks, and that a page with one word yields that word. | Twenty grainy blank pages give at most 2 characters each, a one-word page reads correctly, and a page that is nearly all black gives a message and no text. |
| Against malformed files | Feed in picture files that are cut short or lie about their size, and model files with the wrong layer sizes, missing weights or values that are not numbers. | All 200 damaged files give a message naming what is wrong, a build with the compiler's memory checking on reports nothing, and no model with a bad value is ever used. |
| At the edges of the geometry | Try blobs touching the page edge, a heading taller than three body lines, lines so close their tails touch the line below, and pages turned by a quarter, half or three quarters. Work out which way up a page is by reading a sample each way. | Forty pages turned to each of the four directions are all set upright, touching lines are still counted correctly on at least 95 percent of 20 tight pages, and edge blobs cause no out-of-range access. |
| Across runs and thread counts | Look for anything that makes results differ from run to run: sums added in a different order, ties broken by memory address, unordered containers walked in whatever order they give. | Reading the same 40 pages 10 times on 1 and on 8 threads gives byte-identical text and box output each time, and each cause of difference found is listed. |

### S7 — One page model that every stage fills in (refactor)

**Turn-1 intent:** The stages hand each other loose lists of boxes and side arrays that must be kept in step by hand, each works out line geometry again for itself, and each writes its own debugging output. The next two steps need to carry alternatives, several ways of cutting a word and several candidate characters with scores, and there is nowhere to put them. Reshape the code around one page model, page, blocks, lines, words, character candidates, that each stage takes and adds to, with one saved text form. No result may change, and the notes on how the program is organised need bringing up to date.

**Fixtures:** Reference outputs saved in scratch/ before the work: recognised text, box lists and error rates for 60 pages across all typefaces and damage levels, about 3 MB.

**Hidden checks:** The whole test suite passes, the text, boxes and error rates for the 60 pages are byte-identical before and after, and the notes describe the page model and which stage fills in which part.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 60 pages come out identical | Pictures are passed as bare pointers with separate sizes, in three slightly different forms. Give the program one picture type for grey and for black-and-white with clear ownership and cheap views of a region. | No function takes a bare pixel pointer with separate sizes any more, the memory-checking build passes, and the 60 reference outputs are unchanged. |
| With one picture type | Thresholds and tuning numbers are buried in the code. Gather them into one settings file whose defaults are today's values, printed at the head of every report. | With no settings file the 60 outputs are identical, and changing the speck size limit in the file shows in the report header and in the count of blobs removed. |
| Now the recogniser's place in it | Put the features and classifier behind a small interface so the layout code can be tested with a stand-in recogniser that returns scripted answers. | A test drives line and word finding with the stand-in and passes without any trained model, and the real recogniser through the same interface gives unchanged output. |
| So that slow stages show up | Have every stage report its time and counts in one uniform way, with a trace option that saves the page model after each stage. | The trace for one page holds one saved model per stage, each a superset of the one before, and stage times add up to within 2 percent of the total. |

### S8 — Splitting touching and joining broken letters (add)

**Turn-1 intent:** On heavy-ink pages letters run together and on thin-ink pages they fall apart, so one blob is not one character. For each word, propose many places it might be cut, and choose the set of cuts whose pieces the recogniser likes best taken as a whole, by a search over all cut sequences that builds the best answer from the best answers to shorter stretches, not by cutting greedily.

**Fixtures:** 40 heavy-ink pages and 40 thin-ink pages rendered in memory in all three typefaces, plus the 60 reference pages to make sure clean text is not harmed.

**Hidden checks:** Character error on the heavy-ink and thin-ink pages falls by at least half against one blob per character, both figures printed, and on the 60 reference pages it rises by no more than 0.1 points.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After error halves on damaged pages | Propose cut places generously: dips in the column-by-column ink count, places where the stroke is thinnest, and every gap between blobs. | At least 99 percent of true character boundaries in the truth files lie within 1 pixel of a proposed cut, and the mean number of proposals per character is printed. |
| With enough cut places proposed | Check the search itself. A piece may span 1 to 4 neighbouring segments and the score is the sum of the recogniser's scores; compare the search against trying every combination on short words. | On 2,000 words with at most 10 proposed cuts the search returns the same best score as trying everything, and pieces tested per word are printed for both. |
| For character widths | Add what is known about width: in the fixed-width face estimate the pitch and prefer cuts on that grid, elsewhere use the usual width of each character relative to line height learned from training. | Character error on fixed-width heavy-ink pages is lower with pitch than without, and joined pairs read as one wide letter fall by a printed count. |
| Where a character is in two parts by design or by damage | Let pieces join across gaps and up and down: the dot and stem of i and j, colon, semicolon, equals sign, percent, and letters broken by thin ink. | On thin-ink pages at least 97 percent of the two-part characters in the truth files are read as one character, and broken letters read as two fall by at least half. |
| So that bad cuts score badly | Teach the classifier a not-a-character answer by training on half letters, joined pairs and specks cut from rendered pages. | On 5,000 held-back junk samples at least 90 percent get the not-a-character answer, accuracy on real characters drops by under 0.3 points, and segmentation errors on the 80 damaged pages fall again. |
| Given that the word model comes next | Keep the best 5 cuttings of each word with every piece's top candidates and scores in the page model. | On the 80 damaged pages the truth word is the first choice for a printed share of words and is among the 5 kept for at least 98 percent. |

### S9 — Word model and correction (add)

**Turn-1 intent:** The recogniser sees one character at a time; a reader knows that a word spelled r, n, o, d, e, r, n is modern. Add a word model, a dictionary and statistics of which letters follow which, and combine it with the recogniser's scores to choose the most likely reading of each word. It must not turn numbers, names and reference codes into dictionary words.

**Fixtures:** The 80 damaged pages and 60 reference pages, the built-in 2,000-word list, 200,000 words of generated text for letter statistics, and 20 pages where a fifth of the words are numbers, invented names and codes.

**Hidden checks:** Character error on the damaged pages falls by at least 30 percent relative to the best cutting alone, and on the 20 mixed pages under 0.2 percent of words that were right before correction are wrong after it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After correction helps without harming | Store the dictionary as a tree of letters and find every word within one or two edits of a misread word by walking the tree while carrying a row of edit distances. | For 1,000 misread words the tree search returns the same set as scanning the whole list, and the time per lookup is printed for both. |
| With near words found quickly | Build the letter statistics: counts of three-letter sequences, falling back to pairs and single letters when a sequence was never seen, so nothing gets zero probability. | On held-back text the average surprise per letter is lower for three-letter sequences than for pairs and for single letters, all three printed, and an unseen sequence still gets a non-zero probability. |
| To combine recogniser and word model | Search the kept cuttings and candidates for the best total of recogniser score and weighted word-model score, keeping only the most promising partial readings at each step, and tune the weight on pages held back for that purpose. | A curve of character error against weight on the tuning pages is printed with its lowest point marked, and the chosen weight gives the stated fall on the test pages, which were not used for tuning. |
| For the misreadings the recogniser makes most | Learn from its own mix-up table which swaps are cheap, including two for one such as r and n for m, or c and l for d, and use those costs when matching to the dictionary. | Of 500 planted misreadings of those kinds at least 90 percent are corrected, against a printed lower share with all swaps costed equally. |
| Where a token is not an ordinary word | Leave numbers, dates, codes and unknown names alone unless the recogniser itself was unsure, and inside numbers resolve zero against O and one against l by the neighbours. | On the 20 mixed pages the count of right words made wrong is printed and under 0.2 percent, and digit errors inside numbers fall. |
| At line ends and around capitals | Rejoin words hyphenated across lines before looking them up, keep the original capital pattern when correcting, and keep punctuation attached. | Every hyphenated break marked in the truth files is rejoined into one word in the output, and corrected words keep their leading capital or all-capital form in a test of 200 cases. |
| Between two dictionary words that both fit | Use the neighbouring words: counts of word pairs from the generated text decide between readings such as form and from. | On 300 planted cases where two dictionary words differ by one swap, the share read correctly rises with pair counts, both shares printed. |

### S10 — Batch runs, outputs and the accuracy ledger (add)

**Turn-1 intent:** Put it to work on batches. Read a whole set of pages, write for each the plain text in reading order and a positions file with every word, its box and its confidence, carry on after an interruption without redoing finished pages, and produce the accuracy ledger I will use to decide what can be trusted without checking by hand.

**Fixtures:** A set of 300 pages rendered on demand from seeds across 3 typefaces, 5 damage levels and 4 tilts, at most 10 kept on disk at once, with outputs of about 6 MB in scratch/.

**Hidden checks:** The run writes 300 text files and 300 positions files, the ledger prints character and word error for every typeface, damage level and tilt, and its overall figure equals the error worked out from all 300 pages taken together.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the ledger covers all 300 pages | Break the errors down by cause using the truth files: lines or words missed in layout, wrong cuts, wrong characters on right cuts, and right readings spoiled by correction. | The four causes add up to the total error count, and the ledger names the damage level at which each cause first exceeds 1 percent. |
| So that a stopped run can carry on | Record progress as each page finishes so a run killed partway resumes without redoing or skipping pages. | A test kills the run after page 137, restarts it, and the final ledger and all 300 outputs are byte-identical to an uninterrupted run. |
| For deciding what a person must check | Flag the least certain words for review and measure how good the flag is: what share of real errors fall inside the flagged words. | With 5 percent of words flagged at least 60 percent of wrongly read words are among them, and a table gives the share caught for 1, 2, 5 and 10 percent flagged. |
| With positions saved for every word | Add a search command that finds a word or phrase across the set and returns page, line and box. | For 50 seeded search words the hits equal the truth occurrences less those misread, at least 95 percent of returned boxes overlap the truth box by 80 percent or more, and the positions file reads back identically. |
| When a batch is all in one unfamiliar typeface | Let the engine adapt: after a first pass, refit the classifier on the batch's own most confident characters and read again. | On 40 pages in the typeface held out of training, character error after adapting is lower than before by a printed amount, and on pages in known typefaces it does not rise. |
| Last, speed for the whole path | Report pages per second end to end with time per stage for the 300-page run, and remove the largest avoidable cost in the recogniser or the word search. | The stage table adds up to the total, pages per second are printed before and after the change with the after figure higher, and the ledger is unchanged. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/new-220/catalog/MORE_50.md)
