# software-3d-rasteriser fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated test pattern of 12 lines and 8 filled triangles with known corner positions on an 800 by 600 picture. |
| 2 | Two generated crossing triangles of different colours that pass through each other along a known line, at 800 by 600. |
| 3 | A generated unit cube at the origin with a camera at a known position looking at it with a 60 degree field of view, plus a generated floor plane of two large triangles that extends from behind the camera to the far distance. |
| 4 | A generated ball of 2,000 triangles with one white light above and to the right of the camera, plus a generated 64 by 64 checked texture with 8 pixel squares and a tilted wall with ten probe points at known texture positions. |
| 5 | A generated set of 40 saved scenes covering lines, the 360-triangle fan, crossing triangles, see-through layers, cut floors, every light kind and every texture mode, each with the checksums of its colour and depth images recorded before the tidy-up. |
| 6 | The lit textured ball scene from earlier sessions, drawn once by the built-in path and once through user-supplied per-corner and per-pixel steps. |
| 7 | Generated seeded sets: 2,000 random tilings of the whole picture by triangles in which each pixel should be hit exactly once, 10,000 sliver and zero-area triangles, and triangles with coordinates up to a billion, all drawn into a picture with guard rows around it. |
| 8 | A generated ball floating over a large floor with one sun light at a 45 degree angle and a 1024 by 1024 shadow map. |
| 9 | A generated set of five plain-text mesh files and one scene file placing 20 objects with four materials, two lights and a camera, rendered at 800 by 600 with statistics on. |
| 10 | A generated scene of 5,000 scattered objects totalling a million triangles with textures, two lights and a shadow map, rendered at 1920 by 1080, with the checksum of its picture recorded before any change. |
