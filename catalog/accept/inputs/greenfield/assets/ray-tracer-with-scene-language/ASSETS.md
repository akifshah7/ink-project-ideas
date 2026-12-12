# ray-tracer-with-scene-language fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated scene of five spheres of different radii and flat colours in front of a fixed camera, rendered at 640 by 480. |
| 2 | A generated scene file describing the same five spheres, camera and 640 by 480 image size as the first session. |
| 3 | A generated scene of a floor, two matte spheres, one shiny sphere and one mirror sphere, lit by two point lights at known positions so that each sphere casts a shadow on the floor. |
| 4 | A generated folder of at least 60 broken scene files, each made from a good scene by one known kind of damage (cut off mid-word, an unclosed block, a missing number, stray bytes, an empty file, a 50,000-line file), with the line of the first fault recorded beside each. |
| 5 | A generated plain-text mesh file of a bumpy ball with about 5,000 triangles, plus a scene placing it in front of the camera. |
| 6 | The 5,000-triangle generated mesh scene from the previous session, timed and rendered once by brute force and once with the box tree. |
| 7 | A generated 64 by 64 image texture of numbered colour blocks and a scene with a two-colour checked ground plane under a fixed camera. |
| 8 | A generated set of 40 saved scenes covering every shape, material, light, texture and scene-language feature so far, each with the checksum of its rendered picture and its printed report recorded before the tidy-up. |
| 9 | A generated scene with a square area light above a floor and a block that casts a shadow, rendered with 64 samples per pixel and a fixed seed. |
| 10 | The soft-lighting test scene at 640 by 480, set up with 32 by 32 pixel tiles and a fixed seed, plus two generated 320 by 240 image files that are identical except for a 10 by 10 block changed by a known amount. |
