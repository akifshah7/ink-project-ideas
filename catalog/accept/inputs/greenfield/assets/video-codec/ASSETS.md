# video-codec fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Eight seeded clips of 60 grey frames at 176 by 144, about 1.5 MB each in scratch/: a still scene, a steady slide of 3 pixels right and 1 up per frame, small objects crossing a textured background, a slow zoom, a fade, a hard cut at frame 30, film-like noise, and an object uncovering what is behind it. |
| 2 | The eight clips, each encoded at 8 quality numbers from fine to coarse. |
| 3 | The eight clips with their truth files, coded as one stand-alone frame followed by 59 predicted frames. |
| 4 | A 352 by 288 clip of 120 frames with sliding texture and crossing objects, generated in memory and never written, plus the saved streams of the eight small clips as the reference. |
| 5 | The eight clips coded with 0, 1, 2 and 3 two-way frames between reference frames, at 3 quality settings. |
| 6 | 400 seeded clips of 8 to 20 frames, sizes from 16 by 16 to 99 by 67, generated in memory, and 1,500 damaged streams made from them in memory. |
| 7 | The eight clips at 25 frames a second with targets of 100, 200 and 400 thousand bits per second and a buffer worth one second of stream. |
| 8 | Reference streams saved in scratch/ before the work: the eight clips at 3 settings in 4 frame patterns, 96 streams of about 6 MB in total, with their frame checksums. |
| 9 | Colour versions of 4 clips at 176 by 144 and 60 frames, about 2.3 MB each, one of them also as a folder of 60 numbered plain colour pictures, and 16 grey streams saved before this work with their checksums. |
| 10 | The eight clips coded with slices, and 2,000 damaged copies made in memory: seeded losses of 1, 3 and 10 percent of slices, bursts, and scattered bit flips. |
