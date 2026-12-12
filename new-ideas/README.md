# 70 new project ideas

All are non-web, product-sized, and buildable with only the language's standard library on a headless Linux box. Every result can be checked from command output, saved files or tests. None repeats a title already in the catalog (accepted, pending or rejected) or a project already built.

Each idea lists: starter language, who it is for, what it is, and 10 milestones.

All 70 are now accepted catalog cards in [catalog/accept](../catalog/accept/), ranked 201 to 270 in the shortlist index, with Ink roadmaps, validation plans and Greenfield files generated from the cards like the other ideas.

## Systems and developer tools (26)

### 1. Pattern matching engine and debugger — Rust
For a tools developer who needs to see why a text pattern matches or fails. A regular-expression engine built from scratch with a step-by-step match explainer.
Milestones: Literal and class matching · Repetition and alternation · Groups and captures · Compile to an automaton · Backtracking versus automaton modes · Unicode classes and case folding · Match explainer trace · Catastrophic-pattern detection · Search and replace over large files · Pattern test suites and reports

### 2. Version control system — Go
For a developer who wants a small, understandable history tool for local folders. Stores snapshots, branches and merges in its own on-disk format.
Milestones: Object store and snapshots · Staging and commits · History log and diff · Branches and checkout · Three-way merge and conflicts · Ignore rules and renames · Stash and partial commits · Pack files and garbage collection · Bundle export and import between folders · Integrity check and repair

### 3. Scripting language and bytecode machine — C
For a language hobbyist who wants a complete small language. Lexer, compiler, virtual machine, memory management and standard functions.
Milestones: Expressions and variables · Control flow · Functions and closures · Bytecode compiler and disassembler · Garbage collection · Tables and strings library · Classes and methods · Error handling and stack traces · Modules and a file library · Step debugger and profiler

### 4. Toy CPU toolchain — C
For a computer-architecture teacher. An assembler, linker, loader and cycle-level simulator for an invented 16-bit processor.
Milestones: Instruction set and simulator core · Assembler with labels · Macros and data sections · Object files and linker · Relocation and libraries · Interrupts and timers · Memory-mapped devices · Pipeline and cache timing model · Trace and breakpoint debugger · Course exercise packs with auto-grading

### 5. Log analysis workbench — Go
For an operations engineer digging through large log files offline. A query language over mixed-format logs with indexing and saved investigations.
Milestones: Parse mixed log formats · Filter query language · Time-range index · Field extraction rules · Aggregations and histograms · Join across files by request id · Pattern clustering of similar lines · Anomaly windows · Saved investigations and reruns · Gigabyte-scale speed and reports

### 6. Log-structured key-value store — Rust
For an application developer who needs a fast embedded store. Write-ahead log, sorted tables, compaction and snapshots.
Milestones: In-memory table and write-ahead log · Flush to sorted files · Point and range reads · Compaction levels · Bloom filters and block cache · Snapshots and iterators · Batch writes and transactions · Crash recovery tests · Tuning and space statistics · Backup, restore and verify tool

### 7. Binary file inspector with structure templates — C
For a file-format engineer. A terminal hex editor where a template language describes a file's layout and decodes it.
Milestones: Paged hex view and navigation · Editing with undo · Search for bytes and text · Template language for fields · Nested structures and arrays · Checksums and computed fields · Compare two files by structure · Large-file handling · Template library and validation · Annotated export reports

### 8. Static analyzer for a small language — Python
For a team lead enforcing code quality on scripts in a small invented language. Parses programs and reports real defects with evidence.
Milestones: Parser and syntax tree · Scope and unused-name checks · Type inference · Control-flow graph · Unreachable and uninitialised use · Data-flow for null and range errors · Call graph across files · Rule configuration and suppressions · Auto-fix suggestions · Baselines and trend reports

### 9. Network protocol simulator — C++
For a networking student. A reliable transport protocol running over a simulated lossy, reordering link, with no real network.
Milestones: Simulated link and virtual clock · Packets and checksums · Stop-and-wait delivery · Sliding window · Retransmission timers · Congestion control · Connection open and close · Fault injection scripts · Several flows sharing a link · Trace recorder and fairness reports

### 10. File system in a file — C
For a systems student. A complete small file system stored inside one image file, with journaling and a checker.
Milestones: Image layout and block allocator · Files and directories · Read, write and truncate · Hard links and renames · Permissions and timestamps · Journal and crash replay · Consistency checker and repair · Fragmentation and defragmenter · Snapshots · Stress test and space reports

### 11. Compression and archive suite — Rust
For a packaging engineer. Its own compressor and archive format with integrity checks and partial extraction.
Milestones: Run-length and dictionary coding · Entropy coding · Block format and checksums · Streaming large files · Archive with many files · Partial extraction and listing · Solid versus per-file modes · Damage detection and recovery records · Parallel compression · Benchmarks and ratio reports

### 12. Command shell — C
For a systems programmer. An interactive shell with its own scripting language, pipelines and job control.
Milestones: Line parsing and running programs · Pipelines and redirection · Variables and quoting · Conditionals and loops · Functions and scripts · Job control · Globbing and expansion · History and line editing · Built-in commands and startup files · Script test harness and error reports

### 13. Typed language compiler — Rust
For a language designer. A small statically typed language compiled to a stack machine, with clear type errors.
Milestones: Parser and syntax errors · Type checker · Functions and recursion · Records and variants · Pattern matching checks · Generics · Code generation · Optimisation passes · Modules and separate compilation · Standard library and test runner

### 14. Parser generator — Python
For a tools author. Turns a grammar file into parse tables and a working parser, and explains conflicts.
Milestones: Grammar file format · First and follow sets · Table construction · Generated parser runtime · Conflict reports with examples · Precedence and associativity · Error recovery · Syntax tree building · Grammar test corpora · Table size and speed tuning

### 15. Durable message queue — Go
For a backend developer who needs reliable hand-off between local programs. Topics stored in append-only files with consumer positions.
Milestones: Append-only topic log · Producers and consumers · Consumer groups and offsets · Acknowledgements and redelivery · Retention and compaction · Dead-letter handling · Crash recovery · Ordering and partitioning · Replay from a point in time · Throughput tests and admin reports

### 16. Time-series store — Rust
For a monitoring engineer. Stores millions of measurements compactly and answers range and roll-up queries.
Milestones: Ingest and series index · Compressed chunks · Range queries · Downsampling and roll-ups · Query language with functions · Label filters and grouping · Retention policies · Out-of-order and late data · Alert rule evaluation · Backup and scale tests

### 17. Logic rule engine — Python
For a compliance analyst who writes rules instead of code. A Datalog-style language with explanations of every derived fact.
Milestones: Facts and rule parser · Bottom-up evaluation · Recursion · Negation and stratification · Aggregates · Why and why-not explanations · Incremental updates · Rule modules and tests · Large fact sets and indexing · Rule change impact reports

### 18. Satisfiability solver and puzzle modeller — C++
For an operations researcher. A logic solver with a modelling language for scheduling and puzzle problems.
Milestones: Formula input and basic search · Unit propagation · Conflict learning · Restarts and heuristics · Proof output and checking · Modelling language to formulas · Cardinality and arithmetic constraints · Unsatisfiable-core extraction · Optimisation by repeated solving · Benchmark suite and reports

### 19. Linear programming solver — Python
For a planner optimising costs. A modelling language and a solver for linear and whole-number problems.
Milestones: Model file language · Simplex method · Infeasible and unbounded diagnosis · Sensitivity and shadow prices · Whole-number variables by branching · Cutting planes · Presolve and scaling · Scenario comparison · Large sparse models · Solution reports with explanations

### 20. Computer algebra system — Python
For a mathematics teacher. Symbolic expressions, simplification, calculus and equation solving with shown steps.
Milestones: Expression parser and printer · Simplification rules · Polynomial arithmetic · Differentiation · Integration by rules · Equation solving · Exact fractions and roots · Matrices and linear systems · Step-by-step explanations · Worksheet files and checks

### 21. Graph database — Rust
For an analyst exploring connected records. A property graph store with a path query language.
Milestones: Nodes, edges and properties · Storage and reopen · Pattern queries · Path and shortest-path queries · Indexes · Aggregation · Transactions · Import and export · Query planner and explain · Million-edge scale tests

### 22. Offline issue tracker — Go
For a small team working without a server. Issues, boards and history kept in local files that merge cleanly between copies.
Milestones: Issues and comments · States and workflows · Labels, filters and saved searches · Board and sprint views in the terminal · Links and dependencies · Full history and undo · Merge two copies with conflicts · Time tracking and estimates · Reports and burndown · Import, export and archive

### 23. Data pipeline runner — Go
For a data engineer. Declares steps that transform files, runs only what changed, and records where every output came from.
Milestones: Pipeline file and step runner · Typed table transforms · Dependency graph and ordering · Skip unchanged work · Data checks and quarantine · Lineage of every output · Retry and resume after failure · Parallel steps · Backfills over date ranges · Run history and audit reports

### 24. Workflow engine — Go
For a business analyst automating approvals. Long-running processes with waiting steps, timers and a durable history.
Milestones: Process definition language · Run one process instance · Human tasks and decisions · Timers and deadlines · Parallel branches and joins · Durable state and restart · Compensation on failure · Versioned definitions with running instances · Simulation of a definition · Audit trail and bottleneck reports

### 25. Access policy engine — Rust
For a security administrator. A policy language that decides who can do what, with explanations and what-if tests.
Milestones: Policy language and parser · Allow and deny evaluation · Roles and groups · Attribute conditions · Decision explanations · Policy tests · Conflict and shadowed-rule detection · What-if comparison of two policy sets · Large directory performance · Audit and review reports

### 26. Spelling and grammar checker — Rust
For an editor checking long manuscripts offline. Dictionaries, suggestions, grammar rules and house style.
Milestones: Dictionary format and lookup · Suggestions by edit distance · Word forms and affix rules · Tokenising sentences · Grammar rule language · Context-sensitive confusions · House style lists · Personal dictionaries and ignore rules · Whole-manuscript batch run · Correction reports and apply-with-undo

## Simulation, science and engineering (20)

### 27. Rigid-body physics engine — C++
For a game-physics programmer. A 2D engine with scene files, joints and stable stacking, checked by numeric traces.
Milestones: Bodies and integration · Collision detection for shapes · Contact resolution · Friction and restitution · Joints and motors · Stacking stability · Broad-phase for many bodies · Sleeping and continuous collision · Scene files and replay · Determinism and energy reports

### 28. Particle fluid sandbox — C++
For a simulation teacher. Particle-based liquids with obstacles and measurements written to files.
Milestones: Particles and neighbours search · Pressure and viscosity · Boundaries and obstacles · Stable time-stepping · Two liquids with different density · Surface tension · Inflow and outflow · Measurement probes · Scenario files and replays · Scale and conservation reports

### 29. Orbital mission planner — Rust
For a space-systems student. Propagates orbits, plans transfers and checks fuel budgets for an invented planetary system.
Milestones: Two-body orbits · Orbital elements and conversions · Multi-body integration · Transfer manoeuvres · Launch windows · Gravity assists · Fuel and staging budget · Perturbations · Mission files and comparison · Error and sensitivity reports

### 30. Traffic microsimulation — C++
For a transport planner. Individual vehicles on a road network with signals, measured by travel times and queues.
Milestones: Road network format · Car-following model · Lane changes · Signals and priority rules · Demand and routing · Incidents and closures · Public transport vehicles · Signal timing optimisation · Scenario comparison · Calibration and reports

### 31. Epidemic modelling workbench — Python
For a public-health analyst. Compartment and individual-based outbreak models on invented populations, with interventions.
Milestones: Compartment model · Age groups and contact matrices · Individual-based model · Random runs and ranges · Interventions and timing · Fitting to case counts · Reporting delays · Spatial patches and travel · Scenario comparison · Study files and reports

### 32. Molecular dynamics simulator — C
For a chemistry teacher. Simulates atoms with simple force laws and reports energies and structure.
Milestones: Particles and periodic box · Pair forces · Integration and energy checks · Temperature control · Neighbour lists · Bonded molecules · Pressure and structure measures · Trajectory files and restart · Parallel force loop · Validation against known results

### 33. Power grid load-flow simulator — C++
For a grid planning engineer. Solves flows on an invented network and tests outages.
Milestones: Network data format · Direct-current approximation · Full load-flow solution · Voltage limits and overloads · Generator dispatch · Single-outage screening · Transformer taps and compensation · Islanding detection · Scenario comparison · Planning reports

### 34. Discrete-event simulation toolkit — Go
For an operations analyst. A modelling language for queues, resources and processes with statistically sound results.
Milestones: Event calendar and clock · Resources and queues · Process language · Random streams and seeds · Statistics and warm-up · Replications and confidence ranges · Priorities and pre-emption · Breakdowns and schedules · Experiment grids · Model library and reports

### 35. Cellular automata laboratory — Rust
For a complexity researcher. Rule languages, huge sparse grids and pattern analysis.
Milestones: Grid and simple rules · Rule description language · Sparse infinite grid · Fast repeated-pattern algorithm · Pattern files and library · Detect oscillators and gliders · Multi-state and neighbourhood variants · Rule search by goal · Statistics over many runs · Experiment notebooks and reports

### 36. Ray tracer with scene language — Rust
For a graphics student. Renders scene files to image files, checked by pixel statistics and reference images.
Milestones: Rays, spheres and image output · Scene description language · Materials and lights · Shadows and reflections · Triangles and meshes · Acceleration structure · Textures and procedural patterns · Soft lighting by sampling · Parallel tiles and resume · Render comparison and noise reports

### 37. Software 3D rasteriser — C++
For a graphics engineer. Draws triangle meshes to image files with its own pipeline.
Milestones: Lines and triangles · Depth buffer · Camera and transforms · Clipping · Lighting and shading · Texture mapping · Programmable shading stages · Shadow maps · Mesh loading and scene files · Frame statistics and regression images

### 38. Supply chain inventory simulator — Python
For a supply planner. Warehouses, suppliers and shops with ordering policies and service levels.
Milestones: Network and item model · Demand generation · Reorder policies · Lead times and delays · Multi-level stocking · Shortages and substitutions · Cost and service measures · Policy optimisation · Disruption scenarios · Comparison reports

### 39. Control systems designer — Python
For a controls engineer. Models, responses, tuning and stability checks for feedback loops.
Milestones: Transfer functions and block diagrams · Step and impulse response · Frequency response · Stability margins · Controller tuning · State-space models · Discrete-time conversion · Nonlinear limits and saturation · Disturbance and noise tests · Design files and reports

### 40. Signal processing toolbox — C
For an audio measurement engineer. Works on generated sound files: filters, spectra and measurements.
Milestones: Sound file read and write · Generators and mixing · Spectrum by transform · Window functions · Filter design · Resampling · Spectrogram data export · Distortion and noise measures · Batch processing scripts · Measurement reports

### 41. Statistics package — Python
For a researcher without other software. Data tables, tests, regression and reproducible reports.
Milestones: Table import and types · Summaries and grouping · Distributions and random numbers · Hypothesis tests · Linear regression · Logistic regression · Resampling methods · Missing data handling · Analysis scripts and rerun · Text and chart-data reports

### 42. Machine learning toolkit — Python
For a data science teacher. Classic learning methods from scratch with honest evaluation.
Milestones: Data splitting and scaling · Nearest neighbours and linear models · Decision trees · Forests and boosting · Clustering · Cross-validation and metrics · Feature pipelines · Model files and versioning · Experiment tracking · Comparison reports

### 43. Lens system designer — C++
For an optics hobbyist. Traces rays through lens prescriptions and optimises a design.
Milestones: Surfaces and ray tracing · Paraxial properties · Spot analysis · Aberration measures · Glass catalogue with dispersion · Stops and vignetting · Optimisation of curvatures · Tolerance analysis · Design files and variants · Performance reports

### 44. Sequence alignment and assembly toolkit — Rust
For a biology instructor. Aligns and assembles invented sequences and reports quality.
Milestones: Sequence file formats · Pairwise alignment · Scoring schemes and gaps · Index for fast search · Read mapping · Overlap graph · Assembly into longer sequences · Error correction · Variant calling · Evaluation against known truth

### 45. Warehouse robot fleet coordinator — C++
For a warehouse automation engineer. Plans collision-free routes for many robots on a floor grid.
Milestones: Floor map and tasks · Single-robot routing · Multi-robot conflict avoidance · Task assignment · Charging and battery limits · Blocked aisles and replanning · Deadlock detection · Priorities and deadlines · Throughput experiments · Replay files and reports

### 46. Greenhouse climate controller — C
For a controls technician. Controller logic running against a simulated greenhouse with sensors and faults.
Milestones: Greenhouse model and clock · Sensor reading and filtering · Heating and vent control · Humidity and irrigation · Day schedules and setpoints · Sensor fault handling · Energy accounting · Controller tuning · Season-long runs · Event logs and reports

## Original games and game tools (8)

### 47. Turn-based tactics game — Rust
For a game designer. An original squad game played in the terminal with a map editor and computer opponents.
Milestones: Map, units and movement · Combat rules · Line of sight and cover · Abilities and status effects · Computer opponent · Mission objectives · Map editor · Campaign and progression · Save, load and replays · Balance simulation reports

### 48. Dungeon exploration game — C
For a player who likes procedural worlds. An original terminal game with generated levels, items and monsters.
Milestones: Map display and movement · Level generation · Field of view · Monsters and combat · Items and inventory · Magic and effects · Monster behaviour · Level variety and bosses · Save files and high scores · Seeded replays and balance tests

### 49. City economy simulation game — Go
For a simulation fan. An original terminal city builder with zones, budgets and services.
Milestones: Grid, zones and roads · Population growth · Jobs and commerce · Budget and taxes · Power and water networks · Traffic · Services and happiness · Disasters and events · Scenarios and goals · Save files and statistics

### 50. Deck-building card game — Python
For a card game designer. An original card game with a rules engine, card files and computer players.
Milestones: Card and deck files · Turn structure · Effects engine · Market and buying · Triggered and lasting effects · Computer players · Card balance simulation · Expansion sets · Game logs and replay · Tournament mode and reports

### 51. Hex strategy game — C++
For a strategy player. An original empire game on a hex map with exploration, economy and opponents.
Milestones: Hex map generation · Units and movement · Cities and production · Technology tree · Combat · Diplomacy · Computer opponents · Fog of war · Victory conditions and scenarios · Save files and replays

### 52. Tower defence simulator — Rust
For a level designer. An original defence game with a wave editor and automatic balance checks.
Milestones: Map and paths · Enemies and waves · Towers and targeting · Upgrades and economy · Special effects · Wave editor · Flying and splitting enemies · Automatic solver for a level · Difficulty grading · Level packs and replays

### 53. Abstract board game framework — C++
For a board game inventor. Describe a game's rules in a file and get play, search-based opponents and analysis.
Milestones: Board and move description language · Rule checking · Terminal play · Search opponent · Evaluation tuning · Opening and endgame tables · Game records · Rule variants comparison · Self-play tournaments · Analysis reports

### 54. Space trading game — Go
For a player who likes economies. An original trading and exploration game with a living market.
Milestones: Star map and travel · Goods and prices · Ship and cargo · Market dynamics · Missions · Encounters · Factions and reputation · Ship upgrades · Save files · Economy simulation reports

## Records, planning and knowledge tools (8)

### 55. Plain-text accounting ledger — Rust
For a freelancer keeping books in text files. Double-entry accounts, budgets and reports.
Milestones: Journal file format · Balances and accounts tree · Multiple currencies · Budgets · Recurring entries · Import and matching of statement files · Assertions and error checking · Period closing · Reports · Year archive and audit trail

### 56. Project scheduling engine — Python
For a project manager. Tasks, dependencies, calendars and resources, with the critical path explained.
Milestones: Task file and dependencies · Critical path · Calendars and holidays · Resource assignment · Resource levelling · Baselines and progress · Uncertain durations · What-if scenarios · Multi-project portfolio · Text charts and reports

### 57. Linked notes knowledge base — Go
For a researcher with thousands of notes. Notes in plain files with links, search and a query language.
Milestones: Note format and store · Links and backlinks · Full-text search · Tags and metadata queries · Rename with link repair · Templates and daily notes · Graph analysis · Attachments · Merge two note collections · Export and health reports

### 58. Warehouse inventory system — Go
For a stock controller. Locations, receipts, picks and counts, run from the terminal.
Milestones: Items and locations · Receiving · Putaway rules · Orders and picking · Lots and expiry · Stock counts and adjustments · Replenishment · Returns · Audit history · Performance and accuracy reports

### 59. Shift rostering planner — Python
For a ward manager. Builds fair staff rosters under rules and explains what cannot be satisfied.
Milestones: Staff, skills and shifts · Hard rules checking · Automatic roster building · Preferences and fairness · Leave and absences · Explaining infeasible rules · Swap requests · Re-planning after sickness · Multi-week patterns · Roster and hours reports

### 60. Spaced repetition study system — Rust
For a language learner. Card collections, scheduling and study sessions in the terminal.
Milestones: Cards and decks · Scheduling algorithm · Review sessions · Card templates · Import and export · Statistics · Scheduler tuning from history · Leech and duplicate detection · Sync and merge of two copies · Retention simulation reports

### 61. Election tally and audit system — Python
For an elections clerk. Counts ballots under several voting methods and supports audits.
Milestones: Ballot file format · Plurality and runoff · Ranked-choice counting · Proportional seats · Tie-breaking rules · Invalid ballot handling · Precinct roll-ups · Sample-based audit · Recount comparison · Certified result reports

### 62. Crossword construction studio — Python
For a puzzle setter. Grid design, word lists, automatic filling and clue management.
Milestones: Grid model and symmetry · Word list management · Automatic filling · Fill quality scoring · Theme entries · Clue database · Numbering and layout to text · Solvability and uniqueness checks · Puzzle file formats · Collection and difficulty reports

## Graphics, sound and geometry tools (8)

### 63. Tile map editor and level toolkit — C++
For a game level designer. Layered tile maps with rules, checks and export, driven by commands and files.
Milestones: Map and tileset formats · Layers and editing commands · Undo history · Auto-tiling rules · Objects and properties · Collision and path checks · Large maps and chunks · Procedural fill tools · Export formats · Level validation reports

### 64. Chart rendering library — Python
For an analyst who needs charts without other software. A chart description language rendered to image files.
Milestones: Image writer and drawing basics · Axes and scales · Line and scatter charts · Bars and histograms · Text and legends with its own bitmap font · Layout of several panels · Time axes · Themes · Chart files and batch rendering · Regression images and accuracy checks

### 65. Tracker music sequencer — C
For a hobby musician. Pattern-based songs with built-in synthesis, rendered to sound files.
Milestones: Song and pattern format · Oscillators and envelopes · Pattern playback to sound file · Effects per note · Sampled instruments · Mixing and panning · Filters and delay · Song arrangement · Module import and export · Render checks and loudness reports

### 66. Radio modem laboratory — C
For a radio amateur. Encodes and decodes several digital signalling modes in generated sound files, with noise tests.
Milestones: Tone generation and detection · Timed-code keying and decoding · Frequency-shift mode · Phase-shift mode · Framing and checksums · Error correction · Noise and fading channel · Synchronisation · Multi-carrier mode · Error-rate experiments and reports

### 67. Road routing engine — C++
For a logistics developer. Fast routes on an invented road network with restrictions and many-stop tours.
Milestones: Road graph format · Shortest path · Faster search with heuristics · Turn restrictions · Time-dependent speeds · Preprocessing for speed · Alternative routes · Distance tables · Multi-stop tour planning · Scale tests and reports

### 68. 2D geometry kernel — C++
For a CAD tool builder. Robust polygon operations that survive awkward input.
Milestones: Points, segments and robust predicates · Polygon model · Intersection finding · Union, difference and intersection · Offsetting · Triangulation · Convex hull and nearest queries · Curves and arcs · Degenerate input handling · Test corpus and accuracy reports

### 69. Mesh repair and analysis toolkit — Rust
For a 3D printing technician. Loads triangle meshes, finds defects, repairs and measures them.
Milestones: Mesh file formats · Topology structure · Hole and edge defect detection · Hole filling · Self-intersection repair · Simplification · Smoothing and remeshing · Thickness and overhang analysis · Volume and mass properties · Batch reports

### 70. Grid puzzle studio — Python
For a puzzle magazine editor. Generates, solves and grades several kinds of number and logic grid puzzles.
Milestones: Puzzle definition format · Solver for one puzzle family · Human-style solving steps · Uniqueness checking · Generator · Difficulty grading · Second and third puzzle families · Variant rules · Puzzle book assembly to text · Quality and duplication reports
