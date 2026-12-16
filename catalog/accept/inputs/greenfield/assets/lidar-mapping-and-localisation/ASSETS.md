# lidar-mapping-and-localisation fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated warehouse from seed 1, 60 m by 40 m, with outer walls, 8 aisles of shelving, 3 rooms and doorways, about 400 wall segments; a 600 m drive at up to 1.2 m/s that goes round the aisles twice, recorded as 3,000 scans of 360 beams with 30 m reach at 5 Hz and odometry at 20 Hz; the recording stays under 7 MB in a compact binary form. |
| 2 | The seed 1 warehouse recording with its truth file; the floor plan rasterised at 5 cm as the reference grid of 1,200 by 800 cells; a hand-built 3 m room with one scan whose expected cell states are listed by hand. |
| 3 | A generated set of 50 damaged recordings from a seeded mangler: cut off mid-record, wrong check values, scans with the wrong beam count, times going backwards, ranges that are negative, infinite or not a number, odometry gaps of 5 s, and a header with zero beams; a 300 m by 300 m sparse site; a 1 m cupboard; 1 million random beams generated in memory. |
| 4 | The four generated recordings with default odometry errors and their truth files; 500 single-scan test cases cut from the warehouse, each with a known pose and a starting guess off by up to 0.5 m and 10 degrees. |
| 5 | The warehouse recording with two laps, the office recording with 14 look-alike rooms, and a generated figure-of-eight drive of 900 m; 200 pose graphs generated from seed 5 with 50 to 2,000 poses, known true poses, noisy links and a stated number of loop links. |
| 6 | The four recordings, the saved maps and path tables from the previous sessions as the comparison, and a generated 1,500 m drive of five laps with 40 loop closures. |
| 7 | The saved warehouse and office sessions; 100 new generated drives of 60 m each from random start points with their truth files, 20 of them in the office with look-alike rooms; 10 drives where the robot is silently moved to another place halfway; a drive with 30 pallets added that are not in the map. |
| 8 | The 1,500 m five-lap recording; a generated graph of 20,000 poses and 60,000 links built in memory; 300 loop test pairs; the saved final paths and maps of the four recordings as the reference for unchanged results. |
| 9 | A generated batch of 30 buildings from seeds 100 to 129 across the four building styles with drives of 300 m to 900 m, each recording under 7 MB and regenerated on demand so that no more than three are on disk at once; three hand-built paths of 5 poses with alignment and errors worked by hand. |
| 10 | The saved outputs of 36 sample runs from fixed seeds: mapping on four building styles, resumed sessions, locate runs with and without relocation, converted old maps, and the full report for 6 buildings. |
