# still-image-codec-suite fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated set of 20 pictures at 512 by 512, 12 colour and 8 grey, about 12 MB in scratch/: smooth ramps, cloud-like texture, sharp shapes, line art, blocks of small lettering, pure noise and rings of rising fineness. |
| 2 | The 20 generated pictures, plus 16-bit versions of 4 of them. |
| 3 | 5,000 seeded pictures from 1 by 1 up to 67 by 53 generated in memory, and 600 damaged files generated from them in memory, none written to disk. |
| 4 | The 20 generated pictures, with the cloud texture and lettering pictures as the main cases, encoded at 10 quality settings from 5 to 95. |
| 5 | The 20 generated pictures in both formats, and a generated stream of 1,000,000 decisions with known odds held in memory. |
| 6 | The 20 pictures encoded both ways before the removal, with the decoded checksums and sizes of the arithmetic-coded files saved as the reference. |
| 7 | Reference outputs saved in scratch/ before the work: 120 compressed files (20 pictures, both formats, 3 settings) and the checksums of their decoded pixels, about 9 MB. |
| 8 | The 20 pictures at quality 75 written in progressive order with 6 passes, and cut copies made in memory at each pass edge and at 100 evenly spaced byte positions. |
| 9 | A 1000 by 1000 colour cloud-texture picture generated in memory, and the 120 saved reference files with their decoded checksums. |
| 10 | The 20 pictures in both formats, and 2,000 damaged copies made in memory from seeds: scattered bit flips at three rates, 64-byte stretches zeroed, tails cut off, single bytes inserted or dropped. |
