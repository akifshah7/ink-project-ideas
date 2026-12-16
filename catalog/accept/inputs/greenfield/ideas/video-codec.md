# video-codec — Video codec

## Persona

A video tools developer who tries each change on generated clips with known motion and reports the bit counts, decibel figures, frame checksums and error messages the commands printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary project, vidcodec, with src/main.rs. Its first smoke check prints the name and the frame count, size and checksum of a built-in clip of 4 grey frames at 32 by 32 in which a square moves 2 pixels a frame. Use only the Rust standard library, with no outside crates and no network access. Generated clips, coded streams, damaged copies and reports go under scratch/, which is not kept in the repository and is kept under 30 MB in total.

## Product thinking

I want an encoder and decoder for image sequences that I can judge by numbers: how many bits a clip takes and how close the decoded frames are to the originals. The hard parts are that the encoder's idea of each decoded frame must match the decoder's to the last bit or errors pile up frame after frame, that finding where each block moved has to be both good and fast, that a bit budget must be met without the decoder's buffer running dry or over, and that a damaged stream should lose a patch for a moment and not the whole picture. It needs seeded test clips with known motion, a block transform with quantisation and variable-length codes, motion search to fractions of a pixel, frames coded alone, from the past and from both sides, an edge-smoothing filter inside the loop, rate control, colour, seeking, slices with concealment and refresh, and reports of size, quality and speed.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Test clips, raw sequence files and frame measures** (add) | My aim is a video codec called vidcodec, built in Rust: an encoder and decoder for image sequences with motion search, transform coding, several frame types and rate control, judged by measured quality and size. First I need material and a yardstick. Define a simple raw file for a sequence of grey frames, generate seeded clips whose motion is known exactly, and measure how far one clip is from another frame by frame. | Each clip written and read back gives the same checksum for every frame, the summary prints 8 clips of 60 frames at 176 by 144, and a clip measured against itself prints zero error on all 60 frames. | Eight seeded clips of 60 grey frames at 176 by 144, about 1.5 MB each in scratch/: a still scene, a steady slide of 3 pixels right and 1 up per frame, small objects crossing a textured background, a slow zoom, a fade, a hard cut at frame 30, film-like noise, and an object uncovering what is behind it. | See S1 | None new |
| 2 | **Frames coded alone: transform, quantiser and codes** (add) | Start the codec with frames coded on their own. Cut each frame into blocks, turn each block into frequencies with a whole-number transform, divide by a step size set by one quality number, and write what is left with short codes for common values, inside a stream of your own with a sequence header and a header per frame. The decoder must give back exactly the frames the encoder believes it will. | For every clip and setting the decoder's frame checksums equal those of the encoder's own rebuilt frames, bits per frame fall and decibels fall as the step grows, and the still clip's 60 frames all come out the same size. | The eight clips, each encoded at 8 quality numbers from fine to coarse. | See S2 | None new |
| 3 | **Motion search and frames predicted from the past** (add) | Most of a frame is the previous frame moved a little. For each 16 by 16 block find where it best matches in the previous decoded frame within 16 pixels either way, write that movement and only the leftover difference. Score the movements found against the truth files, and show that many frames in a row stay exact between encoder and decoder. | On the sliding clip at least 95 percent of blocks away from the border find the true movement, predicted frames take under a third of the bits of stand-alone frames at decibels within 0.5, and all 60 decoder checksums equal the encoder's. | The eight clips with their truth files, coded as one stand-alone frame followed by 59 predicted frames. | See S3 | None new |
| 4 | **Search and transform throughput** (optimise) | Encoding has become slow now that every block searches. Measure frames per second for encoding and decoding a clip of 120 frames at 352 by 288, generated in memory, and tell me where the time goes between whole-pixel search, fractional search, transform and bit writing. Make the worst parts faster and report before and after, with every coded stream byte-identical. | A table prints encode and decode frames per second before and after with time split by stage, the after figures are higher, and the eight reference streams are byte-identical. | A 352 by 288 clip of 120 frames with sliding texture and crossing objects, generated in memory and never written, plus the saved streams of the eight small clips as the reference. | See S4 | None new |
| 5 | **Two-way frames and coding order** (add) | Add frames predicted from both a past and a future frame. That means frames are coded in a different order from the order they are shown, and the decoder has to put them back. Use a repeating pattern such as one stand-alone frame, then predicted frames with two two-way frames between each pair, and show what it saves. | The decoder outputs all 60 frames once each in shown order with checksums equal to the encoder's, and with two two-way frames total bits at equal mean decibels are lower than with none on at least 6 of the 8 clips, both figures printed. | The eight clips coded with 0, 1, 2 and 3 two-way frames between reference frames, at 3 quality settings. | See S5 | None new |
| 6 | **Drift, exactness and hostile streams** (reliability) | Everything depends on the encoder and decoder agreeing bit for bit, and on the decoder surviving whatever it is fed. Go looking for faults yourself: hundreds of short seeded clips of every awkward size and content through every combination of frame types and settings, and streams that are cut, flipped or made up. Fix what you find, each with a test that would have caught it, and tell me what turned up. | For all 400 clips every decoded frame checksum equals the encoder's, all 1,500 damaged streams end in a message or flagged frames with no panic and no hang, and the reply lists each fault found beside its test. | 400 seeded clips of 8 to 20 frames, sizes from 16 by 16 to 99 by 67, generated in memory, and 1,500 damaged streams made from them in memory. | See S6 | None new |
| 7 | **Rate control against a decoder buffer** (add) | Until now I pick a quality number and take whatever size comes out. I need the opposite: name a bit rate and have the encoder choose step sizes frame by frame so the stream flows at that rate through a model of the decoder's buffer without ever emptying or overfilling it. Show the rate achieved, the buffer level over time and the quality that results. | For each clip and target the achieved rate is within 3 percent of the target, the printed buffer trace stays between empty and full on every frame, and mean and lowest decibels are reported. | The eight clips at 25 frames a second with targets of 100, 200 and 400 thousand bits per second and a buffer worth one second of stream. | See S7 | None new |
| 8 | **Shared prediction and one description of a block** (refactor) | The encoder has grown by piling on. Choosing a mode, searching, coding the leftover and writing bits are tangled in one long loop, with near copies for stand-alone, past-predicted and two-way frames, and the decoder carries its own copy of the prediction code that has to match by hand. Colour and damage handling come next and would mean touching all of it. Tidy it so prediction lives in one place used by both sides, and there is one description of a coded block that the mode choice fills in, the writer writes and the reader reads. No stream may change, and the notes on how the program is organised need bringing up to date. | The whole test suite passes, all 96 streams are byte-identical before and after, decoded checksums match, and the notes describe the shared prediction code and the block description. | Reference streams saved in scratch/ before the work: the eight clips at 3 settings in 4 frame patterns, 96 streams of about 6 MB in total, with their frame checksums. | See S8 | None new |
| 9 | **Colour clips, picture folders and older streams** (support) | So far it has been grey frames in my own raw layout. I now need colour, carried as a brightness plane and two colour planes at half resolution each way, and a second kind of input, a folder of numbered plain picture files. Streams written before today must still decode to the same frames, and the grey results must not shift. | The 16 older streams decode to their saved checksums, grey clips encoded now are the same size and decode to the same frames as before, the colour clips print decibels for all three planes, and the picture folder gives the same stream as the same frames in the raw layout. | Colour versions of 4 clips at 176 by 144 and 60 frames, about 2.3 MB each, one of them also as a folder of 60 numbered plain colour pictures, and 16 grey streams saved before this work with their checksums. | See S9 | None new |
| 10 | **A stream that survives damage** (add) | Streams get damaged, and with prediction one bad bit can smear over every frame that follows. Make the stream robust: cut each frame into slices that can each be read without the others, detect damage, hide what was lost by borrowing from the previous frame, and let the picture heal. Then damage streams in seeded ways and report how quality holds up. | None of the 2,000 damaged streams causes a panic or a hang, every one yields 60 frames, mean decibels against the clean decode are printed for each loss rate, and after any loss the frames from the next stand-alone frame on match the clean decode exactly. | The eight clips coded with slices, and 2,000 damaged copies made in memory: seeded losses of 1, 3 and 10 percent of slices, bursts, and scattered bit flips. | See S10 | None new |

## Session plans

### S1 — Test clips, raw sequence files and frame measures (add)

**Turn-1 intent:** My aim is a video codec called vidcodec, built in Rust: an encoder and decoder for image sequences with motion search, transform coding, several frame types and rate control, judged by measured quality and size. First I need material and a yardstick. Define a simple raw file for a sequence of grey frames, generate seeded clips whose motion is known exactly, and measure how far one clip is from another frame by frame.

**Fixtures:** Eight seeded clips of 60 grey frames at 176 by 144, about 1.5 MB each in scratch/: a still scene, a steady slide of 3 pixels right and 1 up per frame, small objects crossing a textured background, a slow zoom, a fade, a hard cut at frame 30, film-like noise, and an object uncovering what is behind it.

**Hidden checks:** Each clip written and read back gives the same checksum for every frame, the summary prints 8 clips of 60 frames at 176 by 144, and a clip measured against itself prints zero error on all 60 frames.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the eight clips read back cleanly | Write, beside each clip, a truth file that records for every frame the slide of the background and the position, size and velocity of each object, and the frame number of any cut. Later steps will be scored against it. | The truth file for the sliding clip lists a movement of 3 right and 1 up on 59 frames, the cut clip names frame 30, and shifting frame 10 of the slide by the recorded amount matches frame 11 exactly away from the borders. |
| With motion truth recorded | Add the measures: mean squared error and peak signal-to-noise in decibels per frame, the mean, lowest and spread over the clip, and bits per frame once there are coded files. | A copy of a clip with 2 added to every pixel prints exactly 4 and 42.11 decibels on every frame, and the lowest-frame figure equals the mean when all frames are alike. |
| To see what prediction could gain before coding anything | For each clip print the energy of the difference between neighbouring frames as they stand, and again after shifting by the true motion. | For the sliding clip the difference energy after the true shift is under 1 percent of the plain difference, for the still clip both are zero, and for the noise clip the two are within 10 percent of each other. |
| Should a raw file be cut short or mislabelled | Make reading robust and frame by frame: a last frame that is incomplete, a header whose frame count disagrees with the file length, zero frames, sizes of zero. Say what is wrong and where. | Eight damaged raw files each give a message naming the frame or header field, a file with an incomplete last frame yields the 59 whole frames with a warning, and reading never holds more than one frame in memory. |
| For checking single frames by number | Export any frame as a plain grey picture file, and write a difference picture between the same frame of two clips with the error made brighter. | The exported frame's pixel checksum equals the checksum printed for that frame in the clip, and the difference picture of a clip against itself is all zero. |

### S2 — Frames coded alone: transform, quantiser and codes (add)

**Turn-1 intent:** Start the codec with frames coded on their own. Cut each frame into blocks, turn each block into frequencies with a whole-number transform, divide by a step size set by one quality number, and write what is left with short codes for common values, inside a stream of your own with a sequence header and a header per frame. The decoder must give back exactly the frames the encoder believes it will.

**Fixtures:** The eight clips, each encoded at 8 quality numbers from fine to coarse.

**Hidden checks:** For every clip and setting the decoder's frame checksums equal those of the encoder's own rebuilt frames, bits per frame fall and decibels fall as the step grows, and the still clip's 60 frames all come out the same size.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After encoder and decoder agree on every frame | Pin the transform down. Compare the whole-number transform and its inverse with a slow floating-point reference, and make the step size double for every 6 points of the quality number. | Over 100,000 random blocks the rebuilt values differ from the reference by at most 1 level, and the printed step for quality numbers 6 apart is exactly doubled. |
| With the arithmetic fixed | Write the bit layer properly: codes in which small numbers get short codes, for unsigned and signed values, and start marks before each header that can never be imitated by the data in between. | A test writes and reads back every value from minus 70,000 to 70,000, and a scan of all coded clips finds the start-mark pattern only at real headers. |
| Since a block often resembles the blocks beside it | Before transforming, guess each block from the already decoded pixels along its left and top edges, flat, sideways, downwards or as a slope, pick the cheapest guess, and code only the remainder. | Bits per frame at the same decibels drop by at least 10 percent on the textured clips, the chosen guess per block is recorded in the stream, and encoder and decoder still agree on every checksum. |
| For the coding of the frequencies themselves | Read each block from low to high frequency and code each run of zeros together with the value that ends it, with one code for the end of the block, and group blocks into 16 by 16 units that carry a flag for which blocks have anything in them. | A flat grey frame costs under 2 bits per 16 by 16 unit, the per-frame bit count splits into headers, guesses and frequencies that add up to the frame size, and all checksums still agree. |
| Next, a table of what each setting buys | Sweep the 8 quality numbers over the 8 clips and write bits per frame against decibels as a table and as a comma-separated file. | The table has 64 rows, decibels fall monotonically with coarser steps for every clip, and the noise clip needs the most bits at every setting. |
| To look inside a stream without decoding pictures | Add an inspector that lists the sequence header, then per frame its type, size in bytes, quality number and counts of each kind of block. | The inspector's frame sizes add up to the file size less the sequence header, and its block counts per frame equal 99 units for a 176 by 144 frame. |

### S3 — Motion search and frames predicted from the past (add)

**Turn-1 intent:** Most of a frame is the previous frame moved a little. For each 16 by 16 block find where it best matches in the previous decoded frame within 16 pixels either way, write that movement and only the leftover difference. Score the movements found against the truth files, and show that many frames in a row stay exact between encoder and decoder.

**Fixtures:** The eight clips with their truth files, coded as one stand-alone frame followed by 59 predicted frames.

**Hidden checks:** On the sliding clip at least 95 percent of blocks away from the border find the true movement, predicted frames take under a third of the bits of stand-alone frames at decibels within 0.5, and all 60 decoder checksums equal the encoder's.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the true movement is found on the slide | Keep the try-every-position search as the yardstick and add a quick one: start from the movement the neighbouring blocks suggest, test a small pattern of positions around the best so far, shrink the pattern, and stop when nothing improves. | Across the clips the quick search's match error is within 2 percent of the exhaustive one on average, it tests under a tenth as many positions, and both counts are printed. |
| For movement that is not a whole number of pixels | Search half and quarter pixel positions, building the in-between pixels with a filter over several neighbours for halves and averages for quarters, identically in encoder and decoder. | On a clip sliding half a pixel a frame the leftover bits fall by at least 40 percent against whole-pixel search, and decoder checksums still match over 60 frames. |
| With fractional positions in | Code each movement as its difference from the middle value of the neighbouring blocks' movements, and add a skip code for a block that moves as predicted and has nothing left over. | In the still clip at least 90 percent of blocks are skipped and a predicted frame costs under 150 bytes, and on the slide the bits spent on movements fall by more than half. |
| Where an object's edge cuts through a block | Allow a 16 by 16 block to split into four 8 by 8 blocks with their own movements, choosing by a single cost that adds the error to the bits spent times a weight. | On the crossing-objects clip bits fall at equal decibels, and at least 80 percent of the split blocks lie within 16 pixels of an object edge given in the truth file. |
| When nothing in the previous frame fits | Let a block in a predicted frame be coded on its own, for newly uncovered background and after a cut. | In the cut clip more than 90 percent of the blocks of frame 30 are coded on their own, and that frame's decibels are within 1 of the frames around it. |
| At the frame borders and for awkward sizes | Let movements point outside the frame by treating the reference as extended with its edge pixels, and handle frame sizes that are not multiples of 16. | A 177 by 145 clip decodes to the right size with matching checksums, and border blocks on the slide find the true movement at the same rate as inner blocks. |
| Having scored one clip by eye in the numbers | Print a motion report for every clip: mean distance between found and true movement, share of blocks exactly right, and bits spent on movements against leftovers. | The report has 8 rows, the still clip shows zero mean distance, and the noise clip shows the largest share of bits in leftovers. |

### S4 — Search and transform throughput (optimise)

**Turn-1 intent:** Encoding has become slow now that every block searches. Measure frames per second for encoding and decoding a clip of 120 frames at 352 by 288, generated in memory, and tell me where the time goes between whole-pixel search, fractional search, transform and bit writing. Make the worst parts faster and report before and after, with every coded stream byte-identical.

**Fixtures:** A 352 by 288 clip of 120 frames with sliding texture and crossing objects, generated in memory and never written, plus the saved streams of the eight small clips as the reference.

**Hidden checks:** A table prints encode and decode frames per second before and after with time split by stage, the after figures are higher, and the eight reference streams are byte-identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first timings are in | Speed up block matching without changing any answer: give up on a candidate as soon as its partial error already exceeds the best, and order candidates so good ones come early. | Positions fully compared per block are printed before and after, lower after, and the movements chosen for every block of the 120-frame clip are identical. |
| If fractional search is the next largest share | Build the half-pixel planes once per reference frame and reuse them for every block, and say what that costs in memory. | Fractional search time per frame is printed before and after, lower after, the extra memory per reference frame is printed, and streams are unchanged. |
| For blocks that will quantise to nothing | Spot a block whose leftover is too small to survive quantising before transforming it, using a bound that is provably safe so no block is wrongly dropped. | The share of blocks caught early is printed, the transform's share of time falls, and the streams are byte-identical on all clips at 3 settings. |
| With the single-thread path tightened | Use several threads from the standard library, working on rows of blocks that only depend on finished rows above, so the result does not depend on the thread count. | Runs with 1, 2, 4 and 8 threads write byte-identical streams, and frames per second rise from 1 thread to 4. |
| Now the decoder | Measure decoding on its own and remove per-frame allocation: reuse frame buffers and working arrays. | Decode frames per second are printed before and after, higher after, a counting allocator in the tests shows zero allocations per frame after the first few, and checksums match. |

### S5 — Two-way frames and coding order (add)

**Turn-1 intent:** Add frames predicted from both a past and a future frame. That means frames are coded in a different order from the order they are shown, and the decoder has to put them back. Use a repeating pattern such as one stand-alone frame, then predicted frames with two two-way frames between each pair, and show what it saves.

**Fixtures:** The eight clips coded with 0, 1, 2 and 3 two-way frames between reference frames, at 3 quality settings.

**Hidden checks:** The decoder outputs all 60 frames once each in shown order with checksums equal to the encoder's, and with two two-way frames total bits at equal mean decibels are lower than with none on at least 6 of the 8 clips, both figures printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After frames come out in the right order | Give each block of a two-way frame a choice: predict from the past frame, from the future one, from the average of both, or directly, with movements worked out by scaling the movement of the same block in the later reference by the time between frames so no movement is written. | On the sliding clip at least 80 percent of blocks in two-way frames use the direct choice or are skipped, and their mean size is under a quarter of a past-predicted frame. |
| With four choices per block | Handle order and delay properly: each frame carries the number it is shown at, the decoder holds back only as many frames as it must, and the last frames are flushed at the end. | For each pattern the decoder outputs 60 frames in order, the printed delay equals the number of two-way frames in the pattern, and a clip whose length does not fit the pattern still ends correctly. |
| Where background is uncovered behind a moving object | Check that newly revealed areas are predicted from the future frame, where they are visible, and not smeared from the past. | In the uncovering clip at least 70 percent of blocks inside the revealed region, taken from the truth file, choose the future frame, and decibels there are within 1 of the rest of the frame. |
| Across a hard cut | Do not let the pattern straddle a cut. Detect it, start a new stand-alone frame there, and keep two-way frames from predicting across it. | In the cut clip frame 30 is coded as a stand-alone frame, the inspector shows no block before the cut referring to a frame after it, and the sliding clip triggers no false cut. |
| So that a viewer can jump into the middle | Put stand-alone frames at a regular interval, close each group so it does not lean on the one before, and write an index of them at the end of the file. Seeking to a frame should decode only from the nearest earlier stand-alone frame. | Seeking to 20 seeded frame numbers gives the same checksums as decoding from the start, and the count of frames decoded per seek is at most the interval plus the pattern length. |
| At coarse settings, where block edges show | Smooth across block edges inside the coding loop, so the smoothed frame is what later frames are predicted from, with strength depending on the step size and on whether the blocks on each side moved differently. | At the 3 coarsest settings decibels rise at equal bits on at least 6 clips, and encoder and decoder checksums still match on every frame. |

### S6 — Drift, exactness and hostile streams (reliability)

**Turn-1 intent:** Everything depends on the encoder and decoder agreeing bit for bit, and on the decoder surviving whatever it is fed. Go looking for faults yourself: hundreds of short seeded clips of every awkward size and content through every combination of frame types and settings, and streams that are cut, flipped or made up. Fix what you find, each with a test that would have caught it, and tell me what turned up.

**Fixtures:** 400 seeded clips of 8 to 20 frames, sizes from 16 by 16 to 99 by 67, generated in memory, and 1,500 damaged streams made from them in memory.

**Hidden checks:** For all 400 clips every decoded frame checksum equals the encoder's, all 1,500 damaged streams end in a message or flagged frames with no panic and no hang, and the reply lists each fault found beside its test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the seeded clips agreeing | Write a second decoder from the stream notes alone, plain and slow, sharing no code with the first, and compare the two. | Both decoders give identical checksums on every frame of the 400 clips and the 8 test clips, and each disagreement found on the way is listed with its cause. |
| For streams whose headers lie | Check everything a header claims before acting on it: sizes whose product overflows, movements pointing far outside the frame, a frame that refers to one never sent, a two-way frame arriving before its future reference, more values in a block than a block holds. | Fourteen kinds of lie each give a named message, the largest allocation requested over the 1,500 damaged streams is printed and bounded, and no input makes the decoder index out of range. |
| At the extremes of pixel values and settings | Try all-black, all-white, a full-contrast checkerboard and random extremes at the finest and coarsest steps, looking for sums that overflow or values that should have been clamped. | Tests for each extreme pass in a build with overflow checks on, rebuilt pixels stay within 0 to 255, and each overflow found is listed with the widths that were changed. |
| Over very long runs | Code 3,000 tiny frames in memory and watch for counters that wrap, frame numbers that run out of bits, and memory that keeps growing. | All 3,000 frames decode in order with matching checksums, and the allocated total printed after frame 100 and after frame 3,000 is the same. |
| In case an encode is interrupted or misused | Make sure a stream cut off while being written cannot pass for a whole one, a cut-off file decodes the frames it has and says how many are missing, and the command refuses an output path that is its input. | A stream cut at 50 seeded points decodes every complete frame before the cut and reports the shortfall, the missing index is rebuilt by scanning, and the misuse cases print a message with a non-zero exit code. |

### S7 — Rate control against a decoder buffer (add)

**Turn-1 intent:** Until now I pick a quality number and take whatever size comes out. I need the opposite: name a bit rate and have the encoder choose step sizes frame by frame so the stream flows at that rate through a model of the decoder's buffer without ever emptying or overfilling it. Show the rate achieved, the buffer level over time and the quality that results.

**Fixtures:** The eight clips at 25 frames a second with targets of 100, 200 and 400 thousand bits per second and a buffer worth one second of stream.

**Hidden checks:** For each clip and target the achieved rate is within 3 percent of the target, the printed buffer trace stays between empty and full on every frame, and mean and lowest decibels are reported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the three targets are met | Predict how many bits a frame will take before coding it, from how busy its leftover is and the step size, and keep the prediction tuned separately for each frame type as frames go by. | After the first 10 frames the mean error of the prediction is under 15 percent on each clip, and predicted and actual bits per frame are printed side by side. |
| With bits predictable | Share the budget between frame types sensibly: stand-alone frames get the most, two-way frames the least, with ratios I can set, since nothing is predicted from a two-way frame. | At equal total bits the mean decibels with the default ratios are higher than with equal shares on at least 6 clips, and both are printed. |
| When a cut arrives with the buffer nearly full | Make room: notice the jump in how busy the frame is, start a new group there, and borrow from the frames before and after so the buffer holds. | On the cut clip at all 3 targets the buffer stays within bounds through frame 30, the cut is detected at frame 30, and the frame after it is within 2 decibels of the clip mean. |
| For files where total size matters, not steady flow | Add a two-pass mode: a first pass records how hard each frame is, and the second spreads a total size over the clip to keep quality even. | The file is within 1 percent of the requested size, the spread of per-frame decibels is lower than in one pass at the same size, and the lowest-frame figure is higher. |
| Inside a frame | Vary the step from block to block by how busy each block is, finer on flat areas where errors show and coarser on busy ones, keeping the frame's bits where they were. | Frame bits stay within 1 percent of the uniform setting, decibels over the flat blocks rise by a printed amount, and the per-block steps appear in the inspector. |
| Should the target be absurdly low | Never write a stream that breaks the buffer. When even the coarsest step is too much, send frames as repeats of the last one and say how many. | At 20 thousand bits per second the buffer trace still stays in bounds on every clip, the count of repeated frames is printed, and the stream decodes to 60 frames. |
| To compare settings fairly | Add a constant-quality mode and a comparison that takes two sets of size and quality points and reports the average bit saving of one over the other at equal quality. | Comparing all three frame types against stand-alone frames only prints a saving above 50 percent on the still and sliding clips, and comparing a setting with itself prints zero. |

### S8 — Shared prediction and one description of a block (refactor)

**Turn-1 intent:** The encoder has grown by piling on. Choosing a mode, searching, coding the leftover and writing bits are tangled in one long loop, with near copies for stand-alone, past-predicted and two-way frames, and the decoder carries its own copy of the prediction code that has to match by hand. Colour and damage handling come next and would mean touching all of it. Tidy it so prediction lives in one place used by both sides, and there is one description of a coded block that the mode choice fills in, the writer writes and the reader reads. No stream may change, and the notes on how the program is organised need bringing up to date.

**Fixtures:** Reference streams saved in scratch/ before the work: the eight clips at 3 settings in 4 frame patterns, 96 streams of about 6 MB in total, with their frame checksums.

**Hidden checks:** The whole test suite passes, all 96 streams are byte-identical before and after, decoded checksums match, and the notes describe the shared prediction code and the block description.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the streams match byte for byte | Reference frames are kept, padded, reordered and released in several places. Give them one owner that both encoder and decoder use. | The 96 streams and their checksums are unchanged, the long-run test still shows flat memory, and the notes say when a frame is released. |
| With frames in one place | The stream layout is written out three times, in the writer, the reader and the inspector. Describe each header once and have all three work from that description. | Adding a made-up field to one header in a test changes writer, reader and inspector together, and the 96 reference streams are still byte-identical without it. |
| Next, the settings | Options have spread through the code as loose arguments. Gather them into one settings value with named presets, and make the command line a thin layer over it. | Forty saved invocations give the same streams and exit codes as before, and the inspector prints the preset name and every setting that differs from it. |
| To make the codec usable as a library | Offer a small interface: frames pushed in and packets pulled out to encode, packets in and frames out to decode, with the command built on nothing else. | A test using only that interface encodes and decodes the sliding clip to the same stream and checksums as the command. |

### S9 — Colour clips, picture folders and older streams (support)

**Turn-1 intent:** So far it has been grey frames in my own raw layout. I now need colour, carried as a brightness plane and two colour planes at half resolution each way, and a second kind of input, a folder of numbered plain picture files. Streams written before today must still decode to the same frames, and the grey results must not shift.

**Fixtures:** Colour versions of 4 clips at 176 by 144 and 60 frames, about 2.3 MB each, one of them also as a folder of 60 numbered plain colour pictures, and 16 grey streams saved before this work with their checksums.

**Hidden checks:** The 16 older streams decode to their saved checksums, grey clips encoded now are the same size and decode to the same frames as before, the colour clips print decibels for all three planes, and the picture folder gives the same stream as the same frames in the raw layout.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After older streams and grey clips are shown unchanged | Move the colour planes with the brightness movements, halved, with the finer in-between positions that requires, and code their leftovers with their own guesses. | On a clip with a coloured object crossing the frame, colour-plane decibels in the moving region are within 1 of the still region, and decoder checksums match on all three planes. |
| For pictures that arrive as red, green and blue | Convert to brightness and colour planes on the way in and back on the way out, with a proper filter for halving and for doubling the colour planes. | The loss from conversion alone, with no coding, is printed and is above 38 decibels on the 4 clips, and a grey picture converts to colour planes that are exactly neutral. |
| With colour flowing through | Give the colour planes their own step offset and count their bits in rate control. | The three bit-rate targets are still met within 3 percent on the colour clips with the buffer in bounds, and the split of bits between brightness and colour is printed. |
| Since streams now exist in several versions | Read the version in the sequence header and decode each older version as it was defined; refuse a version newer than the program knows with a message. Keep tiny saved streams of each version with the tests. | Saved 8-frame streams of each earlier version, under 20 KB together, decode to their recorded checksums, and a stream marked with a future version is refused by name. |
| Where width or height is odd | Carry odd sizes in colour: the colour planes round up, and the header records the true size to crop to. | Colour clips at 177 by 145 and 31 by 17 decode to exactly those sizes with matching checksums on all planes. |
| Finally the way out | Decode to either the raw layout or a folder of numbered pictures, and let the measuring command compare any two inputs of either kind. | A stream decoded to both outputs measures as identical between them, and measuring a folder against its own raw clip prints zero error on every frame. |

### S10 — A stream that survives damage (add)

**Turn-1 intent:** Streams get damaged, and with prediction one bad bit can smear over every frame that follows. Make the stream robust: cut each frame into slices that can each be read without the others, detect damage, hide what was lost by borrowing from the previous frame, and let the picture heal. Then damage streams in seeded ways and report how quality holds up.

**Fixtures:** The eight clips coded with slices, and 2,000 damaged copies made in memory: seeded losses of 1, 3 and 10 percent of slices, bursts, and scattered bit flips.

**Hidden checks:** None of the 2,000 damaged streams causes a panic or a hang, every one yields 60 frames, mean decibels against the clean decode are printed for each loss rate, and after any loss the frames from the next stand-alone frame on match the clean decode exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After damaged streams all yield 60 frames | Make each slice stand alone: a start mark, its position in the frame, and movement prediction and block guesses that do not reach across the slice edge. Print what that costs. | Damage inside one slice leaves every other slice of that frame identical to the clean decode, and the extra bits for slicing are printed and under 4 percent. |
| To catch damage that leaves the marks intact | Detect bad slices by impossible contents, a code that does not exist, a movement out of range, too many values in a block, and by a check value per slice. | At least 99 percent of slices hit by bit flips are detected, with the check value catching every one the content tests miss, and the count for each kind of detection is printed. |
| Where a slice is lost | Hide it by copying from the previous frame along the movements of the blocks above and below, not from the same place. | On the sliding clip, decibels of repaired frames are at least 3 higher with movement-following repair than with a plain copy, and both are printed. |
| So that errors do not linger until the next stand-alone frame | Add a rolling refresh: a column of blocks coded on their own sweeps across the frame, so any damage is wiped within one sweep and no single frame is huge. | After a loss, decibels return to within 1 of the clean decode inside one sweep, and the ratio of the largest frame to the mean frame size is lower than with periodic stand-alone frames. |
| For sending in pieces | Split the stream into numbered packets of at most 1,200 bytes in a packet file, with a seeded tool that drops packets singly or in bursts, and a decoder that uses the numbering to know what is missing. | Packets never exceed 1,200 bytes and never split a slice header, the decoder's list of missing packets equals the dropper's list, and with nothing dropped the decode matches the plain stream. |
| Given that nothing is predicted from two-way frames | Mark them as droppable and show that removing them leaves a valid stream at a lower frame rate. | With every two-way frame removed the stream decodes without error, and the remaining frames have the same checksums as in the full decode. |
| Last, one set of numbers for everything | Write a report: for each clip and preset the size, decibels and encode and decode speed, and for each loss rate and repair setting the decibels against the clean decode, as text and comma-separated files. | The report has a row for every clip and preset and for every loss setting, its sizes equal the stream sizes, and the same seeds reproduce the loss figures exactly. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/new-220/catalog/MORE_50.md)
