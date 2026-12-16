# still-image-codec-suite — Still image codec suite

## Persona

An imaging software developer who tries each change on generated test pictures and reports the sizes, decibel figures, checksums and error messages the commands printed.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder is a CMake project for one executable, imgcodec, written in C, with a CTest smoke test. The smoke check prints the name and the size and pixel checksum of a built-in 64 by 64 grey ramp picture. Use only the C standard library, with no outside code and no network access. Generated pictures, compressed files, damaged copies and reports go under scratch/, which is not kept in the repository and is kept under 30 MB in total.

## Product thinking

I want a still image codec suite with two picture formats of its own: a lossless one that restores every pixel exactly and a lossy one that trades size for quality in a controlled way. The hard parts are entropy coding that is exact to the last bit on both sides, integer transforms that every build computes identically, hitting a requested file size, and a file layout that still gives a usable picture when it is cut short or damaged. It needs readers and writers for plain uncompressed pictures, seeded test pictures, pixel prediction with context modelling, a block transform with quantisation and half-resolution colour, adaptive arithmetic coding, progressive decoding by passes and by resolution, quality measures in decibels and by structural similarity, resynchronisation, concealment and repair data, and reports of size, quality and speed.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Plain pictures, test set and quality measures** (add) | I am putting together a still image codec suite in C, named imgcodec, that will have a lossless and a lossy picture format of its own and the tools to measure them. To begin I need to get pictures in and out and have something to measure with: read and write plain uncompressed grey and colour picture files in their text and binary layouts at 8 and 16 bits, generate a seeded set of test pictures of different character, and compare two pictures by numbers. | Each of the 20 pictures written and read back in text and binary layouts gives the same pixel checksum, the printed sizes are 512 by 512, and comparing a picture with itself prints zero differing pixels. | A generated set of 20 pictures at 512 by 512, 12 colour and 8 grey, about 12 MB in scratch/: smooth ramps, cloud-like texture, sharp shapes, line art, blocks of small lettering, pure noise and rings of rising fineness. | See S1 | None new |
| 2 | **Lossless format with prediction and prefix codes** (add) | Now the first format. Guess each pixel from the ones already seen to its left and above, code only how wrong the guess was, and pack those errors with prefix codes built from how often each occurs, so common errors take few bits. Wrap it in a file layout of your own with a header and checked chunks, and show every test picture comes back exact. | All 20 pictures decode to byte-identical pixels, bits per pixel are printed for each, the smooth ramps come out under 3 bits per pixel and the noise picture at no more than 8.1. | The 20 generated pictures, plus 16-bit versions of 4 of them. | See S2 | None new |
| 3 | **Exact round trips and hostile files** (reliability) | A codec that is wrong by one bit is wrong. Go looking for faults yourself: round-trip thousands of seeded small pictures of every awkward size and content, one pixel wide, one pixel high, all one value, all at the extremes, 16-bit, sizes that do not divide into tiles, and feed the decoder files that are cut short, bit-flipped or made up. Fix what you find, each with a test that would have caught it, and tell me what turned up. | All 5,000 pictures restore exactly, all 600 damaged files end in a clear message or a flagged partial picture with no crash and no hang, and the reply lists each fault found beside its new test. | 5,000 seeded pictures from 1 by 1 up to 67 by 53 generated in memory, and 600 damaged files generated from them in memory, none written to disk. | See S3 | None new |
| 4 | **Lossy format: block transform and quantisation** (add) | Now the lossy format. Cut the picture into 8 by 8 blocks, turn each into frequencies with a cosine transform done in whole numbers so every build agrees, divide by a table of step sizes scaled by a quality setting from 1 to 100, and code what is left compactly, with colour carried at half resolution. Show how size and quality move with the setting. | For every picture both file size and decibels rise with each step of quality, the cloud texture at quality 75 prints above 32 decibels at under 2 bits per pixel, and decoding the same file twice gives identical pixels. | The 20 generated pictures, with the cloud texture and lettering pictures as the main cases, encoded at 10 quality settings from 5 to 95. | See S4 | None new |
| 5 | **Adaptive arithmetic coding with context models** (add) | Prefix codes cannot spend less than one bit on a symbol and cannot adapt as the picture changes. Add an arithmetic coder working on yes-or-no decisions with whole-number arithmetic, each decision's odds learned as it goes and chosen by what the neighbouring pixels or frequencies look like, and offer it in both formats beside the prefix codes. | Lossless files still restore exactly, lossy files decode to the same pixels as their prefix-coded twins, total size falls by at least 8 percent for lossless and 5 percent for lossy over the set, and the pictures that needed under 1 bit per pixel in theory now take under 1 bit. | The 20 generated pictures in both formats, and a generated stream of 1,000,000 decisions with known odds held in memory. | See S5 | None new |
| 6 | **Retiring the prefix-coded files** (remove) | Arithmetic coding now wins on every picture, and I do not want two ways of packing bits in both formats for ever. Take the prefix-code path out for good: writer, reader, options, code tables in the file layout and the tests that exist only for it. Everything that leaned on it has to be moved over first, and a file written the old way must be turned away with a clear message that names its version, not decoded as rubbish. | After the removal every arithmetic-coded file decodes to its saved checksum, an old prefix-coded file is refused with a message naming its version, the help text no longer offers the option, and the printed count of source lines is lower than before. | The 20 pictures encoded both ways before the removal, with the decoded checksums and sizes of the arithmetic-coded files saved as the reference. | See S6 | None new |
| 7 | **One container layer and a staged block pipeline** (refactor) | The two formats were built one after the other and it shows. Each has its own chunk walking, its own tile loop and its own copy of edge padding, and the lossy coder does transform, quantising and bit packing in one long function. Progressive decoding comes next and needs the block values held apart from the order they are written in. Tidy this into one container layer, one way of calling the entropy coder, and a lossy path in clear stages. No file and no decoded pixel may change, and the notes on how the program is organised need bringing up to date. | The whole test suite passes, all 120 compressed files are byte-identical before and after, decoded checksums match, and the notes describe the container layer and the stages. | Reference outputs saved in scratch/ before the work: 120 compressed files (20 pictures, both formats, 3 settings) and the checksums of their decoded pixels, about 9 MB. | See S7 | None new |
| 8 | **Progressive decoding by passes and by size** (add) | I want a picture to appear coarse first and sharpen as more of the file arrives. Give the lossy format a progressive order: block averages first, then low frequencies, then the rest, and within those the big bits before the small ones, so a decoder can stop after any pass and still give a whole picture. The finished decode must equal the ordinary one. | Decoding after each of the 6 passes gives a full-size picture whose decibels rise with every pass, the complete decode is pixel-identical to the non-progressive file, and bytes and decibels per pass are printed. | The 20 pictures at quality 75 written in progressive order with 6 passes, and cut copies made in memory at each pass edge and at 100 evenly spaced byte positions. | See S8 | None new |
| 9 | **Megapixels per second in both directions** (optimise) | Before the last feature I want to know how fast this is. Measure encoding and decoding of a 1000 by 1000 colour picture, generated in memory and repeated 20 times, in both formats, and tell me where the time goes between colour conversion, prediction or transform, modelling and the arithmetic coder. Speed up the worst parts and report megapixels per second before and after, with every file byte-identical. | A table prints megapixels per second for encode and decode in both formats before and after with time split by stage, the after figures are higher, and the 120 reference files and checksums are unchanged. | A 1000 by 1000 colour cloud-texture picture generated in memory, and the 120 saved reference files with their decoded checksums. | See S9 | None new |
| 10 | **Surviving damage: resync, concealment and repair** (add) | Files get damaged in storage and in transit. Make both formats fail gently: points where a decoder can pick the stream up again so damage spoils only a stretch, check values that say which part is bad, a decoder that carries on past damage and fills what was lost from its surroundings, and a report of what happened. Then measure it by damaging files in seeded ways and counting how much picture survives. | None of the 2,000 damaged copies causes a crash or a hang, a single 64-byte hit in a lossy file changes under 5 percent of pixels against the clean decode on average, and the extra size the pick-up points cost is printed and under 3 percent. | The 20 pictures in both formats, and 2,000 damaged copies made in memory from seeds: scattered bit flips at three rates, 64-byte stretches zeroed, tails cut off, single bytes inserted or dropped. | See S10 | None new |

## Session plans

### S1 — Plain pictures, test set and quality measures (add)

**Turn-1 intent:** I am putting together a still image codec suite in C, named imgcodec, that will have a lossless and a lossy picture format of its own and the tools to measure them. To begin I need to get pictures in and out and have something to measure with: read and write plain uncompressed grey and colour picture files in their text and binary layouts at 8 and 16 bits, generate a seeded set of test pictures of different character, and compare two pictures by numbers.

**Fixtures:** A generated set of 20 pictures at 512 by 512, 12 colour and 8 grey, about 12 MB in scratch/: smooth ramps, cloud-like texture, sharp shapes, line art, blocks of small lettering, pure noise and rings of rising fineness.

**Hidden checks:** Each of the 20 pictures written and read back in text and binary layouts gives the same pixel checksum, the printed sizes are 512 by 512, and comparing a picture with itself prints zero differing pixels.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all 20 pictures read back with matching checksums | Print for each picture how compressible it looks: the number of distinct values and the average bits per pixel needed if every value were coded by how often it occurs, for the raw pixels and for the differences between neighbours. | The noise picture prints at least 7.99 bits per pixel, a flat picture prints 0, and the smooth ramps print lower figures for neighbour differences than for raw pixels. |
| With compressibility figures printed | Add the error measures: mean squared error, peak signal-to-noise ratio in decibels, and the largest single difference, per channel and overall. | A copy with 2 added to every pixel prints a mean squared error of exactly 4, 42.11 decibels and a largest difference of 2, and identical pictures print the ratio as infinite with no division fault. |
| Because decibels do not match what the eye minds | Add a structural similarity measure worked out over small windows from local means, spreads and how the two pictures vary together, averaged over the picture. | Identical pictures score exactly 1, and of two damaged copies with the same mean squared error the one with a plain brightness shift scores higher than the one with added noise. |
| For colour pictures | Convert between red, green, blue and a brightness channel with two colour-difference channels, in two forms: a reversible whole-number form for lossless use and the usual rounded form. | The reversible form restores all 16,777,216 colours exactly in a test run in memory, and the rounded form's largest round-trip error is printed and is at most 2 levels. |
| Where headers are written loosely | Accept what these plain layouts allow: comment lines in the header, any mix of spaces and line ends, a top value other than 255, two-byte samples with the high byte first, pictures one pixel wide. Reject what they do not with a message that says where. | Twelve awkward but legal files load with the right sizes and checksums, and 12 illegal ones each give a message naming the byte offset and the field. |
| Once the readers cope with loose headers | Add the helpers later work will need: halve a picture by averaging, double it by interpolation, crop, pad by repeating the edge, and write a difference picture with errors made brighter. | Halving a 512 by 512 picture gives 256 by 256 with every pixel the rounded mean of its four parents, crop after pad returns the original checksum, and the difference picture of identical inputs is all zero. |

### S2 — Lossless format with prediction and prefix codes (add)

**Turn-1 intent:** Now the first format. Guess each pixel from the ones already seen to its left and above, code only how wrong the guess was, and pack those errors with prefix codes built from how often each occurs, so common errors take few bits. Wrap it in a file layout of your own with a header and checked chunks, and show every test picture comes back exact.

**Fixtures:** The 20 generated pictures, plus 16-bit versions of 4 of them.

**Hidden checks:** All 20 pictures decode to byte-identical pixels, bits per pixel are printed for each, the smooth ramps come out under 3 bits per pixel and the noise picture at no more than 8.1.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every picture restores exactly | Offer several guesses: the left pixel, the one above, their average, and one that follows an edge by taking the lower or higher neighbour when the corner pixel says there is an edge and a flat-slope guess otherwise. Pick the best per row and record the choice. | A table prints bits per pixel for each fixed guess and for the per-row choice on all 20 pictures, and the per-row choice is no worse than the best fixed one on at least 18. |
| With a guess chosen per row | Limit code lengths to 15 bits even when the counts are very lopsided, give codes in a fixed order derived from their lengths alone so only lengths are stored, and store those lengths compactly. | A test with 40 symbols whose counts grow like a doubling series, which would need codes longer than 15 bits, gets lengths of at most 15 that exactly fill the code space, and decodes correctly. |
| In flat areas where the error is zero for long stretches | Code runs of zero errors as a count, so line art and flat backgrounds cost almost nothing. | The line art picture's file shrinks by more than half against the previous step, the noise picture changes by under 0.5 percent, and all pictures still restore exactly. |
| For colour and for 16-bit samples | Apply the reversible colour change before guessing when it helps, chosen per picture, and carry 16-bit samples through the whole path. | For the colour pictures the size with and without the colour change is printed and the smaller is the one stored, and the four 16-bit pictures restore exactly. |
| Next, the file layout itself | Split the picture into tiles, each its own chunk with a check value, alongside a header chunk, an optional text note and an end mark, so that one region can be decoded without the rest. | Decoding a 100 by 100 region gives the same pixels as cropping the full decode, and a file with one byte changed reports the tile whose check value failed while the other tiles still decode. |
| To see how close the codes come to the ideal | Print, per picture, the bits per pixel the errors would need in theory from their frequencies and what the file actually uses. | The actual figure is within 0.1 bit per pixel of the theoretical one except where the theoretical figure is under 1 bit, and those pictures are listed as the cases prefix codes cannot serve well. |

### S3 — Exact round trips and hostile files (reliability)

**Turn-1 intent:** A codec that is wrong by one bit is wrong. Go looking for faults yourself: round-trip thousands of seeded small pictures of every awkward size and content, one pixel wide, one pixel high, all one value, all at the extremes, 16-bit, sizes that do not divide into tiles, and feed the decoder files that are cut short, bit-flipped or made up. Fix what you find, each with a test that would have caught it, and tell me what turned up.

**Fixtures:** 5,000 seeded pictures from 1 by 1 up to 67 by 53 generated in memory, and 600 damaged files generated from them in memory, none written to disk.

**Hidden checks:** All 5,000 pictures restore exactly, all 600 damaged files end in a clear message or a flagged partial picture with no crash and no hang, and the reply lists each fault found beside its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the round-trip run clean | Harden the decoder against headers that lie: sizes whose product overflows, sizes far larger than the data could hold, code length tables that claim more codes than can exist or leave gaps, data that runs out mid-tile. Nothing may be allocated on the word of an unchecked header. | Twelve kinds of lying header each give a named message, the largest allocation requested during the 600 damaged decodes is printed and bounded by the file size times a fixed factor, and a build with the compiler's memory checking switched on reports nothing. |
| Around the edges of bytes and words | Test the bit writer and reader on their own: codes of every length from 1 to 32 bits starting at every bit offset, a final partial byte, an empty stream, and reading past the end. | A test writes and reads back all 256 combinations of length and offset with random values, reading past the end returns an error and never stale bits, and an empty stream decodes to an empty result. |
| To have a second opinion on every file | Write a second decoder from the format notes alone, deliberately simple and slow, reading one bit at a time with no tables, and compare it with the fast one. | The two decoders give identical pixels for all 5,000 pictures and the 20 test pictures, and any disagreement found on the way is listed with its cause and its fix. |
| For builds on other machines and settings | Look for anything that depends on the machine: byte order in the file, the size of int, shifts of negative numbers, overflow in signed sums. Build with the compiler's undefined-behaviour checking and at two optimisation levels. | Files written by both builds have identical checksums for the 20 pictures, the checking build reports nothing over the whole test suite, and each risky line found is listed with its replacement. |
| Finally the plain readers and the command line | Throw 20,000 randomly altered headers at the plain picture readers, and misuse the command: output path the same as the input, an unwritable folder, a missing argument, an unknown option. | No altered header causes a crash or a read outside its buffer, each misuse prints a message and a non-zero exit code, and no half-written output file is left behind. |

### S4 — Lossy format: block transform and quantisation (add)

**Turn-1 intent:** Now the lossy format. Cut the picture into 8 by 8 blocks, turn each into frequencies with a cosine transform done in whole numbers so every build agrees, divide by a table of step sizes scaled by a quality setting from 1 to 100, and code what is left compactly, with colour carried at half resolution. Show how size and quality move with the setting.

**Fixtures:** The 20 generated pictures, with the cloud texture and lettering pictures as the main cases, encoded at 10 quality settings from 5 to 95.

**Hidden checks:** For every picture both file size and decibels rise with each step of quality, the cloud texture at quality 75 prints above 32 decibels at under 2 bits per pixel, and decoding the same file twice gives identical pixels.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After size and quality rise together | Pin down the arithmetic. Compare the whole-number transform with a slow floating-point reference, and make the inverse so exactly defined that any build must produce the same pixels. | Over 100,000 random blocks the whole-number forward and inverse differ from the reference by at most 1 level, and decoded checksums for the 20 pictures are identical between two builds at different optimisation levels. |
| For pictures whose sides are not multiples of 8 or 16 | Pad by repeating the edge before the transform and crop after decoding, for every size down to a single pixel. | Pictures of every size from 1 by 1 to 33 by 17 decode to their original dimensions, and the decibels over the outermost 8 pixels are within 1 of those over the rest of the picture. |
| Where colour detail matters | Offer colour at full resolution, halved across, or halved both ways, with a proper averaging filter going down and interpolation coming up. | A table prints size and per-channel decibels for the three modes, and on a picture with sharp red-against-blue edges full resolution gives the highest colour-channel figure and the largest file. |
| With the three colour modes measured | Order each block's numbers from low to high frequency, code runs of zeros together with the size of the next non-zero value using prefix codes, and code each block's average as a difference from its neighbour. | The file for the smooth ramp at quality 75 is under 0.3 bits per pixel, a block of all zeros after its average costs one end-of-block code, and every file still decodes to the same pixels as before the packing changed. |
| Given two candidate tables of step sizes | Compare a flat table with one that uses bigger steps for fine detail the eye misses, storing the table in the file so the decoder needs no built-in copy. | At file sizes matched within 2 percent, decibels and structural similarity are printed for both tables on all 20 pictures, and the decoder reproduces identical pixels using only the stored table. |
| When what I want is a file of a given size | Take a target in bytes or bits per pixel and find the quality setting that comes closest without going over. | For 3 targets on each of the 20 pictures the file is never over the target and is within 2 percent of it wherever any setting can reach that size, with the chosen setting printed. |
| At low quality, where block edges show | Smooth across block edges in the decoder, by an amount that depends on the step size, as a defined part of decoding, and measure blockiness as the mean jump across block edges less the mean jump inside blocks. | At quality 20 the blockiness figure falls on every picture with smoothing on, decibels drop by no more than 0.1, and at quality 95 the smoothing changes nothing. |

### S5 — Adaptive arithmetic coding with context models (add)

**Turn-1 intent:** Prefix codes cannot spend less than one bit on a symbol and cannot adapt as the picture changes. Add an arithmetic coder working on yes-or-no decisions with whole-number arithmetic, each decision's odds learned as it goes and chosen by what the neighbouring pixels or frequencies look like, and offer it in both formats beside the prefix codes.

**Fixtures:** The 20 generated pictures in both formats, and a generated stream of 1,000,000 decisions with known odds held in memory.

**Hidden checks:** Lossless files still restore exactly, lossy files decode to the same pixels as their prefix-coded twins, total size falls by at least 8 percent for lossless and 5 percent for lossy over the set, and the pictures that needed under 1 bit per pixel in theory now take under 1 bit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After both formats shrink | Test the coder alone. Code a million decisions that are yes one time in ten and compare the size with the theoretical 0.469 bits each; then drive it through the worst cases for carries, such as very long stretches of the same byte in the output. | The measured size is within 1 percent of theory, a test built to force a carry through 10,000 bytes decodes exactly, and both ends agree bit for bit on a random run of 10 million decisions. |
| With the coder proven on its own | Try two ways of learning the odds, counts that are halved now and then and a quick shift toward each outcome, and a blend of a fast and a slow learner. | On a stream whose odds flip between 0.1 and 0.9 every 10,000 decisions the size is printed for all three, and the blend is the smallest or within 0.5 percent of the smallest. |
| For the lossless errors | Break each error into decisions, is it zero, its sign, which size bucket, then its remaining bits, and choose the odds by how busy the neighbourhood is, measured from differences among the pixels already decoded. | A table prints bits per pixel with 1, 8, 64 and 512 neighbourhood classes on the 20 pictures and on 64 by 64 crops, the gain flattens as classes grow on the full pictures, and the largest count is worse than a smaller one on the crops. |
| For the lossy frequencies | Model whether each value is non-zero from its place in the block and how many non-zero values lie around it, in this block and the finished blocks beside it, with a separate decision for the end of the block. | Each of the 20 pictures at qualities 30, 60 and 90 is smaller than its prefix-coded file with identical decoded pixels, and the gain per picture is printed. |
| At the end of each tile | Finish the stream cleanly so a tile can still be decoded alone: flush without wasting bytes, begin each tile on a byte edge with fresh odds, and keep the cost of doing so small. | Region decoding still equals a crop of the full decode, and the printed cost of closing a tile is at most 4 bytes. |
| Where a decision is as good as a coin toss | Send near-random decisions such as signs and the lowest bits of large values straight through as raw bits, to save time for no real cost in size. | Total size over the set changes by less than 0.2 percent, megabytes per second for decoding are printed before and after with the after figure higher, and every round trip is still exact. |

### S6 — Retiring the prefix-coded files (remove)

**Turn-1 intent:** Arithmetic coding now wins on every picture, and I do not want two ways of packing bits in both formats for ever. Take the prefix-code path out for good: writer, reader, options, code tables in the file layout and the tests that exist only for it. Everything that leaned on it has to be moved over first, and a file written the old way must be turned away with a clear message that names its version, not decoded as rubbish.

**Fixtures:** The 20 pictures encoded both ways before the removal, with the decoded checksums and sizes of the arithmetic-coded files saved as the reference.

**Hidden checks:** After the removal every arithmetic-coded file decodes to its saved checksum, an old prefix-coded file is refused with a message naming its version, the help text no longer offers the option, and the printed count of source lines is lower than before.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Before the old reader goes | The slow second decoder only understands prefix codes. Write its replacement for the arithmetic-coded layout, again separately from the fast decoder and from the notes alone. | The new simple decoder and the fast one give identical pixels for the 5,000 small seeded pictures and the 20 test pictures in both formats. |
| Where the size target leaned on code tables | Hitting a target size used a quick size estimate from symbol counts. Replace it with an estimate that fits the adaptive coder, so the search does not need a full encode at every try. | The estimate is within 1 percent of the real file size on all 20 pictures at 5 qualities, and the three size targets are still met within 2 percent without going over. |
| With nothing left that calls the old path | Remove it everywhere: the chunk kind for code tables, the option, the length-limiting code, their tests, and every mention in the format notes. Raise the file version. | A search of the source prints zero remaining mentions of the removed option and chunk kind, the whole test suite passes, and source line counts before and after are printed. |
| Since the hostile-file tests were written for code tables | Rebuild the 600 damaged files in the new layout and add what the arithmetic decoder needs: a damaged stream must still end in bounded time, never read past its tile, and say so. | All 600 regenerated damaged files end in a message or a flagged partial picture, the longest decode time is printed and bounded, and the memory-checking build reports nothing. |

### S7 — One container layer and a staged block pipeline (refactor)

**Turn-1 intent:** The two formats were built one after the other and it shows. Each has its own chunk walking, its own tile loop and its own copy of edge padding, and the lossy coder does transform, quantising and bit packing in one long function. Progressive decoding comes next and needs the block values held apart from the order they are written in. Tidy this into one container layer, one way of calling the entropy coder, and a lossy path in clear stages. No file and no decoded pixel may change, and the notes on how the program is organised need bringing up to date.

**Fixtures:** Reference outputs saved in scratch/ before the work: 120 compressed files (20 pictures, both formats, 3 settings) and the checksums of their decoded pixels, about 9 MB.

**Hidden checks:** The whole test suite passes, all 120 compressed files are byte-identical before and after, decoded checksums match, and the notes describe the container layer and the stages.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the files come out identical | Readers, measures and the two codecs carry pictures in three slightly different structures. Settle on one picture type with planes of any bit depth and colour resolution. | Conversion functions between the old structures are gone, the 120 files and checksums are unchanged, and the memory-checking build passes the suite. |
| With one picture type | Errors are reported by a mix of return values, printed lines inside library functions and sudden exits. Give the library one way to report an error with a code and its place (file offset, chunk, tile), and let only the command print. | The messages for the 600 damaged files are the same text as a saved list from before, and a test confirms no library function prints or exits. |
| Now the command line | Encode, decode, measure, generate and compare each read their options their own way. Give them one shared option reader and consistent help. | Sixty saved invocations, right and wrong, give the same outputs and exit codes as before, and each command prints its help in the same layout. |
| To make the codec usable from other programs | Split the code into a library with one small public header and a command that uses only that header, and keep everything else internal. | A test program that includes only the public header encodes and decodes a picture in both formats, and the list of functions the library exposes is printed and matches the header. |

### S8 — Progressive decoding by passes and by size (add)

**Turn-1 intent:** I want a picture to appear coarse first and sharpen as more of the file arrives. Give the lossy format a progressive order: block averages first, then low frequencies, then the rest, and within those the big bits before the small ones, so a decoder can stop after any pass and still give a whole picture. The finished decode must equal the ordinary one.

**Fixtures:** The 20 pictures at quality 75 written in progressive order with 6 passes, and cut copies made in memory at each pass edge and at 100 evenly spaced byte positions.

**Hidden checks:** Decoding after each of the 6 passes gives a full-size picture whose decibels rise with every pass, the complete decode is pixel-identical to the non-progressive file, and bytes and decibels per pass are printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the six passes decode in turn | Cope with a file that stops anywhere, not just at a pass edge: decode whatever is there. | For cuts at 100 evenly spaced positions in each file, every cut decodes without error, and decibels never fall by more than 0.1 as more bytes are kept. |
| When only the coarse bits of a value have arrived | Rebuild a partly known value at the middle of the range it could still lie in, not at the low end. | At every pass before the last, decibels with middle-of-range rebuilding are printed beside those with low-end rebuilding and are higher on all 20 pictures. |
| For the lossless format | Make it progressive by size: store a small version of the picture and then, level by level, exactly what is needed to double it, using whole-number averages and differences so the last level is still exact. | Decoding stops cleanly at one eighth, one quarter, half and full size, the full decode is byte-identical to the original, and total size is within 5 percent of the plain lossless file. |
| Given that some passes buy more quality per byte | Order the passes of the brightness and colour channels by how much error each removes per byte, and record the order in the file. | The area under the curve of decibels against bytes received is printed for the simple order and the chosen order, and is larger for the chosen order on at least 18 of 20 pictures. |
| Should one part of the picture matter most | Let me name a rectangle whose blocks are sent ahead of the rest in every pass. | With a quarter of the file received, decibels inside the rectangle exceed those outside by at least 3, and the complete decode is still pixel-identical. |
| Now that both formats decode in stages | Add a preview command that decodes up to a byte budget or down to a largest side, and a listing of passes and levels with their byte ranges. | A preview with a 10 percent byte budget reads no more than that many bytes, the listing's byte ranges cover the file with no gaps, and asking for a largest side of 128 returns the one-quarter level of a 512 picture. |

### S9 — Megapixels per second in both directions (optimise)

**Turn-1 intent:** Before the last feature I want to know how fast this is. Measure encoding and decoding of a 1000 by 1000 colour picture, generated in memory and repeated 20 times, in both formats, and tell me where the time goes between colour conversion, prediction or transform, modelling and the arithmetic coder. Speed up the worst parts and report megapixels per second before and after, with every file byte-identical.

**Fixtures:** A 1000 by 1000 colour cloud-texture picture generated in memory, and the 120 saved reference files with their decoded checksums.

**Hidden checks:** A table prints megapixels per second for encode and decode in both formats before and after with time split by stage, the after figures are higher, and the 120 reference files and checksums are unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first table of timings | Speed up the cosine transform: a version that shares work between terms and needs far fewer multiplications, and an inverse that skips rows and columns that are all zero, with results that match the defined arithmetic exactly. | Over 100,000 random blocks the new transform gives bit-identical output to the old, and blocks per second are printed before and after. |
| If the arithmetic coder leads the table | Tighten its inner loop: bring in whole bytes at a time, look odds updates up in a small table, and cut the branches taken per decision. | Megabits per second through the coder alone are printed before and after and are higher, and the 10-million-decision test still agrees bit for bit. |
| Next, the lossless pixel loop | The guess and its neighbourhood class are worked out with edge tests on every pixel. Pad the row buffers so the inner loop has no special cases, and keep only the rows it needs. | Lossless megapixels per second are printed before and after and are higher, and the 5,000 small pictures still restore exactly. |
| With time under control, memory | Count peak memory with the program's own allocation counter and stop holding several whole-picture copies at once: work in strips of rows. | Peak memory for the 1000 by 1000 picture is printed before and after for encode and decode in both formats and is lower in all four, with files unchanged. |
| Where a size target costs many encodes | Hitting a byte target transforms the picture again for every quality tried. Transform once and reuse the block values for each try. | Time to hit a target on the 1000 by 1000 picture is printed before and after and is lower, and the file produced is byte-identical. |

### S10 — Surviving damage: resync, concealment and repair (add)

**Turn-1 intent:** Files get damaged in storage and in transit. Make both formats fail gently: points where a decoder can pick the stream up again so damage spoils only a stretch, check values that say which part is bad, a decoder that carries on past damage and fills what was lost from its surroundings, and a report of what happened. Then measure it by damaging files in seeded ways and counting how much picture survives.

**Fixtures:** The 20 pictures in both formats, and 2,000 damaged copies made in memory from seeds: scattered bit flips at three rates, 64-byte stretches zeroed, tails cut off, single bytes inserted or dropped.

**Hidden checks:** None of the 2,000 damaged copies causes a crash or a hang, a single 64-byte hit in a lossy file changes under 5 percent of pixels against the clean decode on average, and the extra size the pick-up points cost is printed and under 3 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the damaged copies all decode to something | Place pick-up marks on byte edges at a chosen spacing of block rows, numbered so the decoder knows how many it missed, and make sure ordinary data can never look like a mark. | A scan of 5,000 encoded files finds the mark pattern only at real marks, and an inserted or dropped byte spoils at most one stretch between marks. |
| Where blocks are lost | Fill lost lossy blocks by blending from the good blocks around them, grey out lost lossless tiles, and write a mask picture that shows exactly which pixels were not truly decoded. | Decibels against the clean decode are higher with blended filling than with grey filling on the damaged set, and the count of marked pixels in the mask equals 64 times the lost blocks. |
| In case the header itself is hit | Keep a second copy of the header near the end of the file with its own check value, and fall back to it. | With damage placed in the first 32 bytes of 200 files, all 200 decode from the spare header, and damage to both copies gives a message that says so. |
| For damage that can be undone, not just hidden | Add optional repair data: extra chunks worked out from groups of data chunks so that a chunk whose check value fails can be rebuilt exactly from the others in its group. | With 10 percent repair data a single damaged stretch of up to 4,000 bytes is rebuilt to a byte-identical file in 500 of 500 seeded trials, and damage beyond what the repair data can cover is reported and handed on to filling. |
| With repair data available | Add verify and repair commands: list every chunk with its state, good, repaired or lost, and write out the best file that can be made. | For a damaged file the listing names the bad chunks at the offsets the damage generator recorded, and the repaired file passes verify with all chunks good or marked lost. |
| For progressive files | Make damage in a late pass cost only that detail for the stretch it hits, not the picture underneath it. | A 64-byte hit in the last pass lowers decibels by under 1 on average, and the same hit in the first pass is confined to one stretch between marks. |
| To close, the numbers for the whole suite | Produce one report: for each format and setting the size, decibels, structural similarity, encode and decode speed, and for each kind of damage the share of pixels that survive, as readable text and comma-separated files. | The report has one row per format and setting over the 20 pictures and one per damage kind, its sizes equal the file sizes on disk, and the same seed reproduces the damage figures exactly. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/new-220/catalog/MORE_50.md)
