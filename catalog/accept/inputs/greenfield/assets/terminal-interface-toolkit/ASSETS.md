# terminal-interface-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated drawing script of 20,000 calls (text, boxes, lines, fills, clip changes) on a 200 by 60 buffer, with a second, deliberately simple cell-at-a-time implementation in the tests to compare against, and twelve hand-drawn expected screens. |
| 2 | A sequence of 5,000 generated screen states on an 80 by 24 buffer, each a small change from the last, a test-only terminal emulator that understands the control sequences the library emits, and a generated stream of 100,000 encoded key presses with the expected decoded keys. |
| 3 | A generated set of 300 layout trees of 5 to 200 widgets with a mix of fixed, proportional and content sizes, each solved at ten screen sizes by a simple reference solver in the tests, and 50 focus-walk scripts with the expected order of focused widgets. |
| 4 | Sixty saved key scripts from earlier sessions with the snapshot of the final screen and the event trail of each, plus the emitted terminal bytes for the 5,000-state sequence, all stored with checksums before the tidy-up. |
| 5 | A generated data source of 1,000,000 rows with eight columns of text, numbers and dates produced on demand from a seed, 40 key scripts of 500 keys each, and the expected visible rows and selection after each script worked out by a simple model in the tests. |
| 6 | A set of 200 generated editing scripts of 1,000 keys each over texts containing narrow, wide and combining characters, with the expected final text and cursor position from a simple reference editor in the tests, and 30 generated form definitions with 10 valid and 10 invalid fill-in scripts each. |
| 7 | A seeded generator of 100,000 random widget trees and key scripts of 2,000 events each, including resizes to sizes between 0 by 0 and 1,000 by 400, a raw byte stream of 50 megabytes of random and near-valid input for the key decoder, and an allocator wrapper that can be told to fail the Nth allocation. |
| 8 | Sixty generated window scripts that open, move, resize, raise, lower and close up to 30 overlapping windows on a 160 by 50 screen, with the expected screen after each step from a simple painter's-order reference, and 25 menu and dialog scripts with expected results. |
| 9 | A generated record set of 200,000 records for the sample application, 80 scripts covering its features with stored snapshots, and four theme files including one for terminals with no colour. |
| 10 | The 200,000-record sample application on a 400 by 120 buffer, a 5,000-key script mixing scrolling, editing, window moves and menu use, the stored snapshot after every 100th key, and the test terminal emulator to replay the emitted bytes. |
