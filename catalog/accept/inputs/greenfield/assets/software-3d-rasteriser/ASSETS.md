# software-3d-rasteriser fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated test pattern of 12 lines and 8 filled triangles with known corner positions on an 800 by 600 picture. |
| 2 | Two generated crossing triangles of different colours that pass through each other along a known line, at 800 by 600. |
| 3 | A generated unit cube at the origin and a camera at a known position looking at it with a 60 degree field of view. |
| 4 | A generated floor plane of two large triangles that extends from behind the camera to the far distance. |
| 5 | A generated ball of 2,000 triangles with one white light above and to the right of the camera. |
| 6 | A generated 64 by 64 checked texture with 8 pixel squares and a tilted wall with ten probe points at known texture positions. |
| 7 | The lit textured ball scene from earlier sessions, drawn once by the built-in path and once through user-supplied per-corner and per-pixel steps. |
| 8 | A generated ball floating over a large floor with one sun light at a 45 degree angle and a 1024 by 1024 shadow map. |
| 9 | A generated set of five plain-text mesh files and one scene file placing 20 objects with four materials, two lights and a camera. |
| 10 | The 20-object generated scene from the previous session, rendered at 800 by 600 with statistics on. |
