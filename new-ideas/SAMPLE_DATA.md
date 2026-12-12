# Real sample data for the new ideas

These 23 ideas use real public data alongside generated data. The build machines are offline, so the files are
fetched once and placed in the project's `samples/` folder before the first session. The cards name the folder in
their starter text and in the fixtures of the sessions that use it.

Licences are given as commonly stated by each source. Confirm the current terms at the source before staging a
dataset, and keep the source and licence with the staged files.

## 201. Pattern matching engine and debugger (`pattern-matching-engine-and-debugger`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| Public-domain book texts | Project Gutenberg, https://www.gutenberg.org/ | public domain in the US | about a dozen complete books as plain UTF-8 text files, most in English and a few in languages with accented letters; a few megabytes in all | `samples/gutenberg/` | 1, 5, 6, 8, 9 |

## 205. Log analysis workbench (`log-analysis-workbench`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| NASA Kennedy Space Center web access logs, July and August 1995 | Internet Traffic Archive, https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html | freely redistributable | about 200,000 request lines from the July 1995 file and about 200,000 from the August 1995 file, each a run of consecutive lines kept exactly as published, as two plain text files | `samples/nasa-http/` | 1, 4, 5, 7, 8, 10 |

## 207. Binary file inspector with structure templates (`binary-file-inspector-with-structure-templates`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| Program files | the build machine itself (programs under /usr/bin) | their own free licences | about 30 program files copied unchanged from /usr/bin, small and large, a few megabytes in all | `samples/programs/` | 2, 5, 7, 10 |
| Compressed files | the build machine itself (compressed files already on the machine) | their own free licences | about 20 compressed files copied unchanged from the machine, a few megabytes in all | `samples/compressed/` | 2, 7 |
| PNG images | the build machine itself (PNG images under /usr/share) | their own free licences | about 40 PNG images copied unchanged from under /usr/share, from icon-sized to a few hundred kilobytes | `samples/png/` | 2, 5, 6, 7, 10 |

## 211. Compression and archive suite (`compression-and-archive-suite`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| Canterbury corpus | https://corpus.canterbury.ac.nz/ | free benchmark corpora | the whole main Canterbury corpus, all 11 files, unpacked and unchanged | `samples/canterbury/` | 1, 3, 5, 6 |
| Silesia corpus | https://sun.aei.polsl.pl/~sdeor/index.php?page=silesia | free benchmark corpora | the whole Silesia corpus, all 12 files, unpacked and unchanged | `samples/silesia/` | 3, 6, 8 |

## 216. Time-series store (`time-series-store`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| GHCN-Daily daily weather station records | NOAA NCEI, https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily | US government, public domain | Full daily records for about 300 stations with long histories, spread over several countries, plus the station list that comes with the data; roughly 5 million daily values of highest and lowest temperature, rainfall and snow, including days marked missing and quality flags | `samples/ghcn-daily/` | 1, 2, 6, 10 |

## 218. Satisfiability solver and puzzle modeller (`satisfiability-solver-and-puzzle-modeller`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| SATLIB uniform random 3-SAT benchmark problems (DIMACS form) | https://www.cs.ubc.ca/~hoos/SATLIB/benchm.html | free benchmark set | The uniform random 3-SAT groups at 20, 50, 100 and 250 variables: the satisfiable group at each size and the unsatisfiable group at 50, 100 and 250, a few thousand small files in all, kept in one subfolder per group so the group gives the known answer | `samples/satlib/` | 1, 4, 5, 8, 10 |

## 219. Linear programming solver (`linear-programming-solver`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| NETLIB LP test problems with their published best values | https://www.netlib.org/lp/data/ | free benchmark set | About 40 problems unpacked to plain fixed-column model files: roughly the 30 smallest (up to about 300 constraints) and about 10 larger ones (several hundred to a few thousand constraints), plus the published table of rows, columns, non-zero entries and best value for each | `samples/netlib/` | 1, 2, 5, 7, 8, 9 |

## 221. Graph database (`graph-database`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| OpenFlights airports and routes tables | OpenFlights, https://openflights.org/data.php | Open Database License | The airports table and the routes table, whole and unchanged (several thousand airports and tens of thousands of routes), keeping their missing-value markers, quoted names and routes that point at unlisted airports | `samples/openflights/` | 3, 4, 5, 6, 8 |

## 223. Data pipeline runner (`data-pipeline-runner`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| New York City taxi trip records, one month, cut down | NYC TLC, https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page | public city data | One month of yellow taxi trip records cut down to about 200,000 rows and saved as a comma-separated file with a heading row, leaving the odd rows in (zero distance, negative fares, empty passenger counts, pickup times outside the month); plus the same rows split into one file per pickup date. | `samples/nyc-taxi/` | 2, 4, 5, 7, 8 |

## 226. Spelling and grammar checker (`spelling-and-grammar-checker`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| English word lists | SCOWL, http://wordlist.aspell.net/ | permissive | The plain English word lists at several size levels, from the small lists of common words up to the largest, converted to one word per line in plain text; the whole set, as it is only a few megabytes. | `samples/wordlists/` | 1, 2, 3, 10 |
| Public-domain book texts | Project Gutenberg | public domain | Six to ten English-language books as plain text files, novels with plenty of dialogue plus one or two works of non-fiction, about a million words in all, left as published including the notice at the start and end of each file. | `samples/books/` | 4, 6, 10 |

## 229. Orbital mission planner (`orbital-mission-planner`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| Planet position tables | JPL Horizons, https://ssd.jpl.nasa.gov/horizons/ | US government / free | Daily position-and-speed tables for the Sun, the eight planets and the Moon, all in one common frame centred on the solar system's balance point, covering a few years (roughly a thousand rows per body), plus the mass values used for each body. | `samples/horizons/` | 3, 4 |
| Satellite orbit element sets | CelesTrak, https://celestrak.org/ | US government / free | Element sets in the two-line text form for a few hundred satellites, mixed low, medium, high and very stretched orbits, taken on one day. | `samples/celestrak/` | 2, 4 |

## 231. Epidemic modelling workbench (`epidemic-modelling-workbench`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| Daily COVID-19 case counts by region | JHU CSSE COVID-19 data, https://github.com/CSSEGISandData/COVID-19 | CC BY 4.0 | The daily confirmed-case table by region covering 2020 to 2023, kept exactly as published (running totals, one row per region, one column per day; a few hundred regions by roughly 1,100 days). | `samples/jhu-covid/` | 6, 7, 10 |

## 233. Power grid load-flow simulator (`power-grid-load-flow-simulator`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| IEEE bus test cases | https://labs.ece.uw.edu/pstca/ | free test cases | The IEEE 14, 30, 57 and 118 bus power flow test cases, each as one text file exactly as published, including the solved voltage and angle for every bus. | `samples/ieee-cases/` | 1, 3, 4 |

## 240. Signal processing toolbox (`signal-processing-toolbox`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| MIT-BIH Arrhythmia Database heart signal recordings | PhysioNet, https://physionet.org/content/mitdb/1.0.0/ | Open Data Commons Attribution | Ten of the half-hour two-channel recordings, mostly with steady rhythm: for each, the packed signal file, its text header file and its beat annotation file as published, plus a plain-text listing of each annotation file (sample number and beat type per line) prepared at staging so beat counts can be checked independently. | `samples/mitdb/` | 1, 3, 4, 5, 7, 9 |

## 241. Statistics package (`statistics-package`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| NIST StRD univariate summary statistics sets | NIST Statistical Reference Datasets, https://www.itl.nist.gov/div898/strd/ | US government, public domain | All the univariate summary reference sets, each as its published text file holding a descriptive header, the certified mean, standard deviation and lag-one autocorrelation, and the data; they are small files. | `samples/nist-strd/univariate/` | 2, 5, 9 |
| NIST StRD one-way analysis of variance sets | NIST Statistical Reference Datasets, https://www.itl.nist.gov/div898/strd/ | US government, public domain | All the one-way analysis of variance reference sets across the three difficulty levels, each as its published text file with certified sums of squares, mean squares, F value and residual standard deviation ahead of the data. | `samples/nist-strd/anova/` | 3, 5, 9 |
| NIST StRD linear regression sets | NIST Statistical Reference Datasets, https://www.itl.nist.gov/div898/strd/ | US government, public domain | All the linear regression reference sets across the difficulty levels, Longley and Filip included, each as its published text file with the model, certified coefficients, standard errors, residual standard deviation and R-squared ahead of the data. | `samples/nist-strd/regression/` | 4, 5, 9 |

## 242. Machine learning toolkit (`machine-learning-toolkit`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| Iris | UCI Machine Learning Repository, https://archive.ics.uci.edu/ | CC BY 4.0 | The whole table as published (a small file of flower measurements with a text class label) together with its description file. | `samples/uci/iris/` | 1, 6, 8 |
| Wine | UCI Machine Learning Repository, https://archive.ics.uci.edu/ | CC BY 4.0 | The whole table as published (a small file of chemical measurements with the class in the first column) together with its description file. | `samples/uci/wine/` | 1, 6, 8 |
| Optical Recognition of Handwritten Digits | UCI Machine Learning Repository, https://archive.ics.uci.edu/ | CC BY 4.0 | The published training part and test part as two separate files (64 pixel-count columns and a digit class per row, a few thousand rows in all) together with the description file that quotes nearest-neighbour accuracy on the test part. | `samples/uci/optdigits/` | 1, 2, 3, 6, 8 |

## 244. Sequence alignment and assembly toolkit (`sequence-alignment-and-assembly-toolkit`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| phiX174 genome (NC_001422) | NCBI GenBank, https://www.ncbi.nlm.nih.gov/nuccore/ | public domain | the whole genome as one plain-format sequence file, about 5,400 bases | `samples/genomes/` | 1, 3 |
| lambda phage genome (NC_001416) | NCBI GenBank, https://www.ncbi.nlm.nih.gov/nuccore/ | public domain | the whole genome as one plain-format sequence file, about 48,500 bases | `samples/genomes/` | 1, 3, 4, 7 |
| E. coli K-12 MG1655 genome (U00096) | NCBI GenBank, https://www.ncbi.nlm.nih.gov/nuccore/ | public domain | the whole genome as one plain-format sequence file, about 4.6 million bases | `samples/genomes/` | 1, 3, 4, 5, 6 |

## 255. Plain-text accounting ledger (`plain-text-accounting-ledger`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| Daily euro reference exchange rates | European Central Bank, https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip | free reuse with source named | The whole historical table unpacked as it is published: one row per working day from 1999 to the latest day, one column per currency quoted against the euro, with weekends and holidays absent and empty cells left in; several thousand rows in all. | `samples/ecb-rates/` | 3, 4, 7, 10 |

## 261. Election tally and audit system (`election-tally-and-audit-system`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| San Francisco ranked-choice cast vote records | San Francisco Department of Elections results pages | public records | The published cast vote records for one ranked-choice contest from one city election, a few tens of thousands of ballots, with the city's published round-by-round results report for the same contest saved beside them as text | `samples/sf-cvr/` | 1, 3, 5, 9 |

## 262. Crossword construction studio (`crossword-construction-studio`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| Moby word lists | Moby word lists (Project Gutenberg ebook 3201) | public domain | The single-word and common-word lists as plain text, left exactly as published with their capitals, hyphens and irregular lines | `samples/wordlists/moby/` | 2, 3, 4, 6, 8 |
| SCOWL English word lists | SCOWL, http://wordlist.aspell.net/ | permissive | The English word lists at the smaller size levels, kept as separate files per level so that the level can serve as a starting score | `samples/wordlists/scowl/` | 2, 3, 4, 6, 8 |

## 264. Chart rendering library (`chart-rendering-library`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| Country indicator series | World Bank Open Data, https://data.worldbank.org/ | CC BY 4.0 | Yearly tables for three indicators (population, income per person, life expectancy) for about 30 countries, all available years, as CSV files with their empty cells left in; a few thousand rows in all. | `samples/world-bank/` | 3, 5, 8 |
| Yearly temperature series | NOAA Climate at a Glance | public domain | The global yearly average temperature series from 1880 to the latest full year, one CSV file of under 200 rows with its heading lines left in. | `samples/noaa-temperature/` | 3, 5, 8 |

## 267. Road routing engine (`road-routing-engine`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| Small city road extract | OpenStreetMap via https://download.geofabrik.de/ | Open Database License | The roads of one small city cut from a regional extract and staged in the plain text form, with junction coordinates, road ways with their tags (class, one-way, speed limit) and banned-turn records; a few thousand to a few tens of thousands of junctions. | `samples/city-roads/` | 1, 3, 4 |
| US road graphs, 9th DIMACS challenge | 9th DIMACS Implementation Challenge, Shortest Paths (2006). The challenge's own download page did not open when checked on 2026-12-12; use a current mirror | free benchmark | The distance graph, travel-time graph and coordinate file for one of the smaller regions, a few hundred thousand junctions, unpacked to plain text. | `samples/dimacs-roads/` | 1, 4, 7, 8 |

## 268. 2D geometry kernel (`2d-geometry-kernel`)

| Data | Source | Licence | What to stage | Folder | Sessions |
| --- | --- | --- | --- | --- | --- |
| Country and coastline outlines | Natural Earth, https://www.naturalearthdata.com/ | public domain | Country outlines and coastlines at the coarse and the medium scale, converted before the first session to plain text lists of rings with one longitude and latitude pair per line; a few hundred shapes and up to some tens of thousands of corners. | `samples/natural-earth/` | 2, 3, 4, 8, 10 |
