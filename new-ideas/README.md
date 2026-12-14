# 70 new project ideas

All are non-web, product-sized, and buildable with only the language's standard library on a headless Linux box. Every result can be checked from command output, saved files or tests. None repeats a title already in the catalog (accepted, pending or rejected) or a project already built.

Each idea lists: starter language, who it is for, what it is, and 10 milestones.

Every plan has three or four milestones that are not new features: a hardening round, a speed pass and a tidy-up, placed where they fit that product. 23 of the ideas use real public sample data, staged before the first session; see [SAMPLE_DATA.md](SAMPLE_DATA.md).

Each card has a short `name`, the command name its starter text gives the program; the exported roadmap uses it as the project name, so the project and the program are called the same thing.

All 70 are now accepted catalog cards in [catalog/accept](../catalog/accept/), ranked 201 to 270 in the shortlist index, with Ink roadmaps, validation plans and Greenfield files generated from the cards like the other ideas.

## Systems and developer tools (26)

### 1. Pattern matching engine and debugger — Rust
For a tools developer who needs to see why a text pattern matches or fails. A regular-expression engine built from scratch with a step-by-step match explainer.
Milestones: Literals, classes, repetition and alternation · Groups and captures · One shared pattern tree before the second matcher (tidy-up) · Automaton matcher and compare mode · Unicode classes and case folding · Fault hunt across both matchers (hardening round) · Match explainer and dangerous-pattern checker · Search and replace over large files · Speed pass on search and replace (speed pass) · Pattern test suites and reports

### 2. Version control system — Go
For a developer who wants a small, understandable history tool for local folders. Stores snapshots, branches and merges in its own on-disk format.
Milestones: Object store and snapshots · Staging and commits · History log and diff · Speed pass on large folders and long files (speed pass) · Branches, checkout and the shelf · Fault hunt: interruptions, locks and awkward folders (hardening round) · Three-way merge, conflicts and renames · One doorway to stored items (tidy-up) · Pack files and garbage collection · Bundles, integrity check and repair

### 3. Scripting language and bytecode machine — C
For a language hobbyist who wants a complete small language. Lexer, compiler, virtual machine, memory management and standard functions.
Milestones: Expressions, variables and control flow · Functions and closures · Bytecode compiler and disassembler · Garbage collection · Fault hunt in the reader, compiler and machine (hardening round) · Tables, strings and classes · One home for each kind of value (tidy-up) · Error handling, modules and a file library · Speed pass on the virtual machine (speed pass) · Step debugger and profiler

### 4. Toy CPU toolchain — C
For a computer-architecture teacher. An assembler, linker, loader and cycle-level simulator for an invented 16-bit processor.
Milestones: Instruction set and simulator core · Assembler with labels, data sections and macros · Fault hunt: do the table, assembler and simulator agree (hardening round) · Object files, linker, relocation and libraries · One instruction table and one path to memory (tidy-up) · Interrupts, timers and memory-mapped devices · Pipeline and cache timing model · Speed pass on the simulator (speed pass) · Trace and breakpoint debugger · Course exercise packs with auto-grading

### 5. Log analysis workbench — Go
For an operations engineer digging through large log files offline. A query language over mixed-format logs with indexing and saved investigations.
Milestones: Parse mixed log formats · Filter query language · Time-range index · Fault hunt on real and broken logs (hardening round) · Field extraction rules, totals and histograms · Join across files by request id · One reading path for every command (tidy-up) · Similar-line grouping and unusual time windows · Saved investigations, reruns and reports · Gigabyte-scale speed pass (speed pass)

### 6. Log-structured key-value store — Rust
For an application developer who needs a fast embedded store. Write-ahead log, sorted tables, compaction and snapshots.
Milestones: In-memory table and write-ahead log · Sorted files on disk with point and range reads · Compaction levels · Bloom filters and block cache · Speed pass on writes, reads and merging (speed pass) · One view of the live files (tidy-up) · Snapshots, batch writes and transactions · Crash and fault hunt (hardening round) · Tuning and space statistics · Backup, restore and verify tool

### 7. Binary file inspector with structure templates — C
For a file-format engineer. A terminal hex editor where a template language describes a file's layout and decodes it.
Milestones: Paged hex view and navigation · Editing with undo, and search for bytes and text · Template language for fields · Separate reading a template from decoding with it (tidy-up) · Nested structures and arrays · Checksums and computed fields · Fault hunt with damaged files and templates (hardening round) · Compare two files by structure · Speed and memory pass for files bigger than memory (speed pass) · Template library, validation and annotated reports

### 8. Static analyzer for a small language — Python
For a team lead enforcing code quality on scripts in a small invented language. Parses programs and reports real defects with evidence.
Milestones: Parser and syntax tree · Name and type checks · Flow map, unreachable code and unset variables · Hardening against broken and odd scripts (hardening round) · Data-flow for null and range errors · Call graph across files · Speed and memory pass on large projects (speed pass) · Tidy the checks into one rule framework (tidy-up) · Rule settings, suppressions and baselines · Auto-fix suggestions

### 9. Network protocol simulator — C++
For a networking student. A reliable transport protocol running over a simulated lossy, reordering link, with no real network.
Milestones: Simulated link, virtual clock and packets · Stop-and-wait and sliding-window delivery · One sender and receiver with swappable parts (tidy-up) · Retransmission timers · Congestion control · Connection open and close · Fault injection scripts · Protocol hardening under random faults (hardening round) · Several flows on one link, traces and fairness reports · Scale and speed pass (speed pass)

### 10. File system in a file — C
For a systems student. A complete small file system stored inside one image file, with journaling and a checker.
Milestones: Image layout and block allocator · Files, directories, reads, writes and truncation · Links, renames, permissions and timestamps · One block layer, one path walker, one way to fail (tidy-up) · Journal and crash replay · Consistency checker and repair · Stress hunt against an independent model (hardening round) · Fragmentation and defragmenter · Snapshots · Speed pass on large images (speed pass)

### 11. Compression and archive suite — Rust
For a packaging engineer. Its own compressor and archive format with integrity checks and partial extraction.
Milestones: Dictionary and entropy coding · Block format and checksums · Hardening on real files and hostile input (hardening round) · Streaming large files · Separating the coding stages from blocks, streams and commands (tidy-up) · Archive with many files, listing and partial extraction · Solid versus per-file modes · Benchmark reports and a speed pass (speed pass) · Damage detection and recovery records · Parallel compression

### 12. Command shell — C
For a systems programmer. An interactive shell with its own scripting language, pipelines and job control.
Milestones: Line parsing and running programs · Pipelines and redirection · Variables and quoting · Reader, tree, expansion and runner pulled apart (tidy-up) · Conditionals, loops, functions and scripts · Test harness and fault hunt (hardening round) · Job control · Globbing and expansion · Speed pass on scripts and start-up (speed pass) · Line editing, history, built-ins and startup files

### 13. Typed language compiler — Rust
For a language designer. A small statically typed language compiled to a stack machine, with clear type errors.
Milestones: Parser and syntax errors · Type checker, functions and recursion · Hardening the parser, checker and runner (hardening round) · Records, variants and pattern matching · Generics · One resolved, typed form of the program between checking and running (tidy-up) · Code generation · Optimisation passes · Modules, separate compilation and the standard library · Speed pass on the compiler and the machine (speed pass)

### 14. Parser generator — Python
For a tools author. Turns a grammar file into parse tables and a working parser, and explains conflicts.
Milestones: Grammar file format · First and follow sets and table construction · Generated parser runtime · Conflict reports with examples, precedence and associativity · Generator internals: one grammar model, one table builder, one parser writer (tidy-up) · Error recovery · Syntax tree building · Fault hunt across grammars, tables and generated parsers (hardening round) · Grammar test corpora · Table size and speed tuning (speed pass)

### 15. Durable message queue — Go
For a backend developer who needs reliable hand-off between local programs. Topics stored in append-only files with consumer positions.
Milestones: Append-only topic log · Producers and consumers · Consumer groups and offsets · Acknowledgements, redelivery and dead letters · Tidy-up of the file-writing code (tidy-up) · Retention and compaction · Crash recovery · Fault hunt across the whole queue (hardening round) · Partitions, ordering and the admin report · Throughput measurements and speed pass (speed pass)

### 16. Time-series store — Rust
For a monitoring engineer. Stores millions of measurements compactly and answers range and roll-up queries.
Milestones: Ingest and series index · Compressed chunks · Range queries · Fault hunt on ingest, blocks and range queries (hardening round) · Roll-ups and retention rules · Query language with label filters and grouping · Tidy-up of how queries are run (tidy-up) · Alert rule evaluation · Speed and size pass at scale (speed pass) · Backup, restore and status report

### 17. Logic rule engine — Python
For a compliance analyst who writes rules instead of code. A Datalog-style language with explanations of every derived fact.
Milestones: Facts and rule parser · Bottom-up evaluation and recursion · Negation and totals in a safe order · Tidy-up of the evaluator (tidy-up) · Why and why-not explanations · Fault hunt on the rule engine (hardening round) · Incremental updates · Rule modules and tests · Speed and memory on large fact sets (speed pass) · Rule change impact reports

### 18. Satisfiability solver and puzzle modeller — C++
For an operations researcher. A logic solver with a modelling language for scheduling and puzzle problems.
Milestones: Formula input and basic search · Unit propagation · Conflict learning, restarts and heuristics · Speed pass on the search core (speed pass) · Proof output and checking · Fault hunt on the solver and the checker (hardening round) · Modelling language with counting constraints · Tidy-up: the solver as a reusable engine (tidy-up) · Clash explanations and best-answer search · Benchmark suite and reports

### 19. Linear programming solver — Python
For a planner optimising costs. A modelling language and a solver for linear and whole-number problems.
Milestones: Model file language · Simplex method · Infeasible and unbounded diagnosis · Sensitivity and shadow prices · Tidy-up of the solver's working table (tidy-up) · Whole-number answers by branching and cutting · Fault hunt on the solvers (hardening round) · Presolve and scaling · Speed and memory on large sparse models (speed pass) · Scenario comparison and plain-language reports

### 20. Computer algebra system — Python
For a mathematics teacher. Symbolic expressions, simplification, calculus and equation solving with shown steps.
Milestones: Expression parser and printer · Simplification and exact numbers · Polynomial arithmetic · Speed pass on exact arithmetic and polynomials (speed pass) · Differentiation and integration by rules · Equation solving, matrices and linear systems · Fault hunt across the algebra (hardening round) · Tidy-up: rules as a named table (tidy-up) · Step-by-step explanations · Worksheet files and checks

### 21. Graph database — Rust
For an analyst exploring connected records. A property graph store with a path query language.
Milestones: Nodes, edges and properties · Storage and reopen · Import and export · Pattern and path queries · Fault hunt on storage, import and queries (hardening round) · Aggregation · Transactions · Tidy-up: queries as a chain of steps (tidy-up) · Indexes and the query planner · Million-edge scale and speed pass (speed pass)

### 22. Offline issue tracker — Go
For a small team working without a server. Issues, boards and history kept in local files that merge cleanly between copies.
Milestones: Issues, comments and workflows · Labels, filters and saved searches · Boards, sprints and links between issues · Speed on a backlog of thousands (speed pass) · One path for every change to the files (tidy-up) · Full history and undo · Merge two copies with conflicts · Hardening the files and the merge (hardening round) · Time tracking, reports and burndown · Import, export and archive

### 23. Data pipeline runner — Go
For a data engineer. Declares steps that transform files, runs only what changed, and records where every output came from.
Milestones: Pipeline file and step runner · Typed table transforms · Dependency order and skipping unchanged work · Data checks and quarantine · Hardening against messy files and broken runs (hardening round) · Retry, resume and parallel running · Speed and memory on large tables and many files (speed pass) · Backfills over date ranges · One record of what every run did (tidy-up) · Lineage, run history and audit reports

### 24. Workflow engine — Go
For a business analyst automating approvals. Long-running processes with waiting steps, timers and a durable history.
Milestones: Definition language and instance runner · Human tasks, timers and deadlines · Room for more than one live position (tidy-up) · Parallel branches and joins · Durable state and restart · Hardening against bad input and bad timing (hardening round) · Compensation on failure · Versioned definitions with running instances · Speed with a year's worth of instances and timers (speed pass) · Simulation, audit trail and bottleneck reports

### 25. Access policy engine — Rust
For a security administrator. A policy language that decides who can do what, with explanations and what-if tests.
Milestones: Policy language and parser · Allow and deny evaluation · Roles, groups and attribute conditions · Hardening the readers and the evaluator (hardening round) · Decision explanations · Policy tests · Rules held as plain data (tidy-up) · Conflict detection and what-if comparison · Speed for a large directory (speed pass) · Audit and review reports

### 26. Spelling and grammar checker — Rust
For an editor checking long manuscripts offline. Dictionaries, suggestions, grammar rules and house style.
Milestones: Dictionaries, lookup and word-form rules · Suggestions by edit distance · Speed and memory with a full-size dictionary (speed pass) · Tokenising sentences · Grammar rule language · Context-sensitive confusions · One shape for every finding and every check (tidy-up) · House style, personal dictionaries and ignore rules · Whole-manuscript runs and corrections with undo · Hardening on real books and broken files (hardening round)

## Simulation, science and engineering (20)

### 27. Rigid-body physics engine — C++
For a game-physics programmer. A 2D engine with scene files, joints and stable stacking, checked by numeric traces.
Milestones: Bodies and integration · Collision detection for shapes · Contact resolution with friction and bounce · Joints and motors · One solver for contacts and joints (tidy-up) · Stacking stability · Speed with thousands of bodies (speed pass) · Sleeping and continuous collision · Scene files, replay, determinism and energy reports · Fault hunting with random scenes and extreme values (hardening round)

### 28. Particle fluid sandbox — C++
For a simulation teacher. Particle-based liquids with obstacles and measurements written to files.
Milestones: Particles and neighbours search · Pressure and viscosity · Boundaries and obstacles · One pass over neighbours for every force (tidy-up) · Stable time-stepping · Two liquids and surface tension · Inflow and outflow · Scale to hundreds of thousands of particles (speed pass) · Probes, scenario files and replay · Conservation, limits and fault hunting (hardening round)

### 29. Orbital mission planner — Rust
For a space-systems student. Propagates orbits, plans transfers and checks fuel budgets for an invented planetary system.
Milestones: Two-body orbits · Orbital elements and conversions · Multi-body integration and small extra forces · Hardening orbits, conversions and long runs (hardening round) · Transfers and launch windows · Faster searches and long runs (speed pass) · Gravity assists · Fuel and staging budget · One shared plan description (tidy-up) · Mission files and sensitivity reports

### 30. Traffic microsimulation — C++
For a transport planner. Individual vehicles on a road network with signals, measured by travel times and queues.
Milestones: Road network format · Driving and lane changes · Signals and priority rules · One simulation loop for the whole network (tidy-up) · Demand and routing · Speed and memory on a full day (speed pass) · Incidents, closures and buses · Hardening files, long runs and repeatability (hardening round) · Signal timing optimisation · Scenario comparison and calibration

### 31. Epidemic modelling workbench — Python
For a public-health analyst. Compartment and individual-based outbreak models on invented populations, with interventions.
Milestones: Compartment model · Age groups and contact matrices · Person-by-person model and repeated random runs · Speed and memory for big towns and many runs (speed pass) · Interventions and timing · Fitting to case counts and reporting delays · Hardening against messy data and broken files (hardening round) · Spatial patches and travel · One way to describe and run any model (tidy-up) · Scenario comparison and study files

### 32. Molecular dynamics simulator — C
For a chemistry teacher. Simulates atoms with simple force laws and reports energies and structure.
Milestones: Particles and periodic box · Pair forces · Stepping, energy checks and temperature control · Neighbour lists (speed pass) · Bonded molecules · One shape for every force and setting (tidy-up) · Measurements and trajectory files · Hardening files, restarts and runaway runs (hardening round) · Parallel force loop (speed pass) · Validation against known results

### 33. Power grid load-flow simulator — C++
For a grid planning engineer. Solves flows on an invented network and tests outages.
Milestones: Network data format · Direct-current approximation · Full load-flow solution · Hardening the readers and the solvers (hardening round) · Limits, taps and compensation · Generator dispatch · One network model with small reversible changes (tidy-up) · Outage screening and islands · Faster screening on the large network (speed pass) · Scenario comparison and planning reports

### 34. Discrete-event simulation toolkit — Go
For an operations analyst. A modelling language for queues, resources and processes with statistically sound results.
Milestones: Event calendar and clock · Resources and queues · Random streams and seeds · Process language · One process engine under everything (tidy-up) · Statistics, warm-up and replications · Hardening models, long runs and repeatability (hardening round) · Priorities, interruption, breakdowns and shifts · Speed for big models and many replications (speed pass) · Experiment grids, model library and reports

### 35. Cellular automata laboratory — Rust
For a complexity researcher. Rule languages, huge sparse grids and pattern analysis.
Milestones: Grid and simple rules · Rule language, states and neighbourhoods · Sparse infinite grid · Fast repeated-pattern algorithm · Speed and memory of the two engines (speed pass) · Pattern files, library and long-run fates · One way to run any rule on any engine (tidy-up) · Rule search and statistics over many runs · Hardening engines, files and verdicts (hardening round) · Experiment notebooks and reports

### 36. Ray tracer with scene language — Rust
For a graphics student. Renders scene files to image files, checked by pixel statistics and reference images.
Milestones: Rays, spheres and image output · Scene description language · Materials, lights, shadows and reflections · Hardening the scene reader and the awkward cases (hardening round) · Triangles and meshes · Speed pass with a bounding-box tree (speed pass) · Textures and procedural patterns · Tidying how shapes, materials and lights plug in (tidy-up) · Soft lighting by sampling · Parallel tiles, resume and render comparison

### 37. Software 3D rasteriser — C++
For a graphics engineer. Draws triangle meshes to image files with its own pipeline.
Milestones: Lines and triangles · Depth buffer · Camera, transforms and clipping · Lighting and texture mapping · Splitting the drawing path into clear stages (tidy-up) · Programmable shading stages · Hardening the drawing rules (hardening round) · Shadow maps · Scene files, frame statistics and regression images · Speed pass on a million-triangle scene (speed pass)

### 38. Supply chain inventory simulator — Python
For a supply planner. Warehouses, suppliers and shops with ordering policies and service levels.
Milestones: Network and item model · Demand generation · Reorder policies and lead times · One kind of stocking point for every place (tidy-up) · Multi-level stocking and shortages · Hardening the bookkeeping (hardening round) · Cost and service measures with comparison reports · Speed pass before the policy search (speed pass) · Policy optimisation · Disruption scenarios

### 39. Control systems designer — Python
For a controls engineer. Models, responses, tuning and stability checks for feedback loops.
Milestones: Transfer functions and block diagrams · Step and impulse response · Hardening the numerical core (hardening round) · Frequency response and stability margins · Controller tuning · Speed pass on searches and sweeps (speed pass) · State-space models and discrete-time conversion · One simulation engine for every kind of block (tidy-up) · Actuator limits, disturbances and noise · Design files and reports

### 40. Signal processing toolbox — C
For an audio measurement engineer. Works on generated sound files: filters, spectra and measurements.
Milestones: Sound file read and write · Generators and mixing · Spectra, window functions and spectrogram data · Speed pass on transforms and long files (speed pass) · Filter design · Resampling · Hardening the readers and the measuring chain (hardening round) · Distortion and noise measures · Turning commands into reusable steps (tidy-up) · Batch scripts and measurement reports

### 41. Statistics package — Python
For a researcher without other software. Data tables, tests, regression and reproducible reports.
Milestones: Table import and types · Summaries and grouping · Distributions and hypothesis tests · Linear and logistic regression · Hardening the numbers and the file reader (hardening round) · Resampling methods · Speed pass on large tables and resampling (speed pass) · Missing data handling · Results as records instead of printed text (tidy-up) · Analysis scripts and reports

### 42. Machine learning toolkit — Python
For a data science teacher. Classic learning methods from scratch with honest evaluation.
Milestones: Data splitting and scaling · Nearest neighbours and linear models · Speed pass on neighbour search (speed pass) · Decision trees, forests and boosting · Clustering · Hardening every model against bad and odd data (hardening round) · Cross-validation and metrics · One shape for every model and step (tidy-up) · Feature pipelines and model files · Experiment tracking and comparison reports

### 43. Lens system designer — C++
For an optics hobbyist. Traces rays through lens prescriptions and optimises a design.
Milestones: Surfaces and ray tracing · First-order numbers and aberration measures · Spot and vignetting analysis · Hardening the tracer and the analyses (hardening round) · Glass catalogue with dispersion · Tidying how a design is held and measured (tidy-up) · Optimisation of curvatures · Tolerance analysis · Speed pass on tracing, search and trials (speed pass) · Design files, variants and performance reports

### 44. Sequence alignment and assembly toolkit — Rust
For a biology instructor. Aligns and assembles invented sequences and reports quality.
Milestones: Sequence file formats · Pairwise alignment with gap scoring · Tidying the alignment code and how sequences are held (tidy-up) · Index for fast search · Read mapping · Speed pass on indexing and mapping (speed pass) · Overlap graph and assembly · Hardening from files to assembly (hardening round) · Error correction · Variant calling and scoring against the truth

### 45. Warehouse robot fleet coordinator — C++
For a warehouse automation engineer. Plans collision-free routes for many robots on a floor grid.
Milestones: Floor map and tasks · Single-robot routing · Multi-robot conflict avoidance · Task assignment with priorities and deadlines · Hardening the planner and the hand-out (hardening round) · Charging and battery limits · Blockages, replanning and deadlocks · Tidying the code that runs a shift (tidy-up) · Replay files, reports and throughput experiments · Speed pass on long shifts and large fleets (speed pass)

### 46. Greenhouse climate controller — C
For a controls technician. Controller logic running against a simulated greenhouse with sensors and faults.
Milestones: Greenhouse model and clock · Sensor reading and filtering · Heating, vent, humidity and irrigation control · Tidying the control loops and actuators (tidy-up) · Day schedules and setpoints · Sensor fault handling · Hardening the controller (hardening round) · Energy accounting and tuning tools · Speed pass on long runs and the tuning search (speed pass) · Season-long runs with event logs and reports

## Original games and game tools (8)

### 47. Turn-based tactics game — Rust
For a game designer. An original squad game played in the terminal with a map editor and computer opponents.
Milestones: Map, units and movement · Combat, line of sight and cover · Abilities and status effects · Reshaping the rules engine (tidy-up) · Computer opponent · Speed pass on the opponent and whole matches (speed pass) · Mission objectives and map editor · Hardening the rules, the input and the files (hardening round) · Campaign, saving and replays · Balance simulation reports

### 48. Dungeon exploration game — C
For a player who likes procedural worlds. An original terminal game with generated levels, items and monsters.
Milestones: Map display and movement · Level generation · Field of view · Monsters, combat and behaviour · Speed pass on levels, sight and monster turns (speed pass) · Items, inventory and magic · Gathering the game state and shared creature code (tidy-up) · Level variety and bosses · Hardening the whole game (hardening round) · Save files, high scores and seeded replays

### 49. City economy simulation game — Go
For a simulation fan. An original terminal city builder with zones, budgets and services.
Milestones: Grid, zones and roads · Population, jobs and commerce · Budget and taxes · Hardening the simulation core (hardening round) · Power and water networks · Traffic, services and happiness · Speed pass on the monthly step (speed pass) · Untangling the monthly step (tidy-up) · Disasters, scenarios and goals · Save files and statistics

### 50. Deck-building card game — Python
For a card game designer. An original card game with a rules engine, card files and computer players.
Milestones: Card and deck files · Turn structure · Effects engine · Market and buying · Tidy-up of the effects code (tidy-up) · Triggered and lasting effects · Computer players and balance simulation · Speed pass on simulated games (speed pass) · Game logs, replay and tournaments · Hardening round (hardening round)

### 51. Hex strategy game — C++
For a strategy player. An original empire game on a hex map with exploration, economy and opponents.
Milestones: Hex map generation · Units and movement · Speed pass on the large map (speed pass) · Cities, production and research · Combat · Hardening round (hardening round) · Diplomacy · Tidy-up of orders and turn handling (tidy-up) · Computer opponents and fog of war · Scenarios, victory, saves and replays

### 52. Tower defence simulator — Rust
For a level designer. An original defence game with a wave editor and automatic balance checks.
Milestones: Map and paths · Enemies and waves · Towers and targeting · Upgrades and economy · Hardening round (hardening round) · Special effects and unusual enemies · Tidy-up of the simulation core (tidy-up) · Automatic solver and difficulty grading · Speed pass on solving and grading (speed pass) · Wave editor, level packs and replays

### 53. Abstract board game framework — C++
For a board game inventor. Describe a game's rules in a file and get play, search-based opponents and analysis.
Milestones: Board and move description language · Rule checking · Terminal play and game records · Speed pass on move generation (speed pass) · Search opponent and evaluation tuning · Opening and endgame tables · Hardening round (hardening round) · Tidy-up of self-play and opponents (tidy-up) · Rule variants and self-play tournaments · Analysis reports

### 54. Space trading game — Go
For a player who likes economies. An original trading and exploration game with a living market.
Milestones: Star map and travel · Goods and prices · Ship, cargo and upgrades · Market dynamics · Speed pass on the living economy (speed pass) · Missions and encounters · Factions and reputation · Hardening round (hardening round) · Tidy-up of the game state (tidy-up) · Save files and economy health reports

## Records, planning and knowledge tools (8)

### 55. Plain-text accounting ledger — Rust
For a freelancer keeping books in text files. Double-entry accounts, budgets and reports.
Milestones: Journal file format · Balances and accounts tree · Multiple currencies · Speed pass on reading and rate lookups (speed pass) · Budgets and recurring entries · Import and matching of statement files · Hardening round (hardening round) · Assertions and period closing · Tidy-up of everything that writes to the books (tidy-up) · Reports, year archive and audit trail

### 56. Project scheduling engine — Python
For a project manager. Tasks, dependencies, calendars and resources, with the critical path explained.
Milestones: Task file and dependencies · Critical path · Calendars and holidays · Hardening round (hardening round) · Resource assignment and levelling · Speed pass on large plans (speed pass) · Progress tracking, text charts and status reports · Uncertain durations and what-if scenarios · Tidy-up before several projects (tidy-up) · Multi-project portfolio

### 57. Linked notes knowledge base — Go
For a researcher with thousands of notes. Notes in plain files with links, search and a query language.
Milestones: Note format and store · Links and backlinks · Search and metadata queries · Speed pass on a 20,000-note collection (speed pass) · Rename with link repair · Hardening the store, index and renames (hardening round) · Templates, daily notes and attachments · Tidying how commands change the collection (tidy-up) · Merge two note collections · Graph analysis, export and health reports

### 58. Warehouse inventory system — Go
For a stock controller. Locations, receipts, picks and counts, run from the terminal.
Milestones: Items and locations · Receiving and putaway · Orders and picking · One place for stock figures (tidy-up) · Lots and expiry · Stock counts, adjustments and returns · Hardening the books (hardening round) · Replenishment · Audit history and management reports · Speed pass on a year of history (speed pass)

### 59. Shift rostering planner — Python
For a ward manager. Builds fair staff rosters under rules and explains what cannot be satisfied.
Milestones: Staff, skills and shifts · Hard rules checking · Hardening the ward file and the rule checker (hardening round) · Automatic roster building · Speeding up the builder (speed pass) · Preferences, fairness and leave · Explaining infeasible rules · One description of the rules (tidy-up) · Swap requests and re-planning after sickness · Multi-week patterns and printed reports

### 60. Spaced repetition study system — Rust
For a language learner. Card collections, scheduling and study sessions in the terminal.
Milestones: Cards and decks · Scheduling algorithm · Review sessions · Hardening the collection, the scheduler and the session log (hardening round) · Card templates, import and export · One history that the schedule is rebuilt from (tidy-up) · Statistics, leeches and duplicates · Scheduler tuning and retention simulation · Speed pass on a ten-year collection (speed pass) · Sync and merge of two copies

### 61. Election tally and audit system — Python
For an elections clerk. Counts ballots under several voting methods and supports audits.
Milestones: Ballot file format · Plurality and runoff · Ranked-choice counting · Speed pass on large ballot files (speed pass) · Invalid ballot handling · One count record for every method (tidy-up) · Proportional seats and tie-breaking rules · Sample-based audit and recount comparison · Hardening the count from end to end (hardening round) · Precinct roll-ups and certified result reports

### 62. Crossword construction studio — Python
For a puzzle setter. Grid design, word lists, automatic filling and clue management.
Milestones: Grid model and symmetry · Word list management · Automatic filling · Speeding up the filler (speed pass) · Theme entries · Hardening grids, word lists and the filler (hardening round) · Clue database, numbering and text layout · Fill quality and fairness checks · One puzzle model (tidy-up) · Puzzle file formats and collection reports

## Graphics, sound and geometry tools (8)

### 63. Tile map editor and level toolkit — C++
For a game level designer. Layered tile maps with rules, checks and export, driven by commands and files.
Milestones: Map and tileset formats · Layers, editing commands and undo · One path for every change to a map (tidy-up) · Auto-tiling rules · Objects, collision and path checks · Hardening files, edits and rules (hardening round) · Large maps and chunks · Speed and memory pass on huge worlds (speed pass) · Procedural fill tools · Export formats and level validation reports

### 64. Chart rendering library — Python
For an analyst who needs charts without other software. A chart description language rendered to image files.
Milestones: Image writer and drawing basics · Axes, scales and time axes · Line, scatter and bar charts · Text and legends with a built-in pixel font · Hardening round on table reading, shapes and saving (hardening round) · Layout of several panels · Tidy-up of how chart kinds are drawn (tidy-up) · Themes and chart files with batch rendering · Speed pass on rendering and saving (speed pass) · Regression images and accuracy checks

### 65. Tracker music sequencer — C
For a hobby musician. Pattern-based songs with built-in synthesis, rendered to sound files.
Milestones: Song and pattern format · Oscillators and envelopes · Pattern and song playback to a sound file · Speed pass on loading and rendering (speed pass) · Effects per note · Sampled instruments · Tidy-up of the player before mixing and tone shaping (tidy-up) · Mixing, filters and echo · Compact song file and render reports · Hardening round across the whole program (hardening round)

### 66. Radio modem laboratory — C
For a radio amateur. Encodes and decodes several digital signalling modes in generated sound files, with noise tests.
Milestones: Tones and timed-code keying · Frequency-shift and phase-shift modes · Tidy-up of the sending and receiving code (tidy-up) · Framing, checksums and error correction · Noise and fading channel · Hardening round on the receivers (hardening round) · Synchronisation · Multi-carrier mode · Error-rate experiments and reports · Speed and memory pass on the experiments (speed pass)

### 67. Road routing engine — C++
For a logistics developer. Fast routes on an invented road network with restrictions and many-stop tours.
Milestones: Road graph format · Shortest path and guided search · Turn restrictions · Hardening round on maps and searches (hardening round) · Time-dependent speeds · Tidy-up of the searches and the cost of a move (tidy-up) · Preprocessing for speed · Scale measurements and speed pass (speed pass) · Alternative routes · Distance tables and tour planning

### 68. 2D geometry kernel — C++
For a CAD tool builder. Robust polygon operations that survive awkward input.
Milestones: Points, segments and robust predicates · Polygon model · Intersection finding · Union, difference and intersection · Tidy-up of shapes, edges and tolerances (tidy-up) · Offsetting · Triangulation, hulls and nearest queries · Speed pass at growing sizes (speed pass) · Curves and arcs · Nasty inputs, test collection and accuracy reports (hardening round)

### 69. Mesh repair and analysis toolkit — Rust
For a 3D printing technician. Loads triangle meshes, finds defects, repairs and measures them.
Milestones: Mesh file formats · Topology structure · Speed and memory pass on loading and joining (speed pass) · Defect detection and hole filling · Self-intersection repair · Hardening round on readers and repairs (hardening round) · Simplification, smoothing and remeshing · Tidy-up of mesh editing and the spatial lookup (tidy-up) · Thickness, overhang and mass figures · Batch reports

### 70. Grid puzzle studio — Python
For a puzzle magazine editor. Generates, solves and grades several kinds of number and logic grid puzzles.
Milestones: Puzzle definition format · Fast solver and uniqueness checking · Human-style solving steps · Generator and difficulty grading · Hardening round on files, solvers and the generator (hardening round) · Tidy-up so the rules are described once (tidy-up) · More puzzle families and variant rules · Puzzle book assembly to text · Speed pass on making and grading puzzles (speed pass) · Quality and duplication reports

## 50 more, all in Rust

Ideas 71 to 120 are in [RUST_50.md](RUST_50.md): 50 Rust projects, ranked 271 to 320.

## 50 more, in six languages

Ideas 121 to 170 are in [DIVERSE_50.md](DIVERSE_50.md): 50 projects in Go, C, C++, Rust, Python and TypeScript, ranked 321 to 370.
