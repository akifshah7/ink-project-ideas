# packet-capture-analyser fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated capture of 50,000 frames from seed 1 with lengths from 60 to 1,514 bytes, and beside it the generator's own record file giving each frame's timestamp, length and a checksum of its bytes. |
| 2 | A generated capture of 100,000 frames mixing address resolution, version 4 and version 6 packets over 300 hosts, 15 per cent carrying one or two virtual network tags, with a record file giving the expected one-line description of every frame. |
| 3 | A generated capture of 400,000 frames holding 3,000 stream connections and 5,000 datagram exchanges between 200 hosts, with a record file giving each conversation's endpoints, packet and byte counts per direction and how it ended. |
| 4 | A seeded damage tool that takes a sound 20,000-frame capture and produces 400 broken variants: file cut at every kind of boundary, record lengths larger than the file, zero and huge frame lengths, header length fields shorter than the minimum or longer than the frame, and random byte flips; plus a list of what each variant should report. |
| 5 | A generated capture of 2,000 stream connections carrying 1 kilobyte to 5 megabytes per direction, with 5 per cent of segments reordered, 2 per cent duplicated and 1 per cent overlapping, and a record file holding the length and checksum of each direction's true byte stream. |
| 6 | A seeded capture of 5,000,000 frames, about 3 gigabytes, with 60,000 conversations, and stored checksums of the conversation table, the endpoint table and all rebuilt streams taken before any change; timings come from an optimised build. |
| 7 | A generated capture of 1,500 stream connections where the generator plants, and records, 4,000 retransmissions of four kinds (after a timeout, after repeated acknowledgements, needless ones, and keep-alive probes), a set round-trip time per connection and 200 zero-window stalls. |
| 8 | Thirty saved captures from earlier sessions covering every header variant, fragment case, damaged file and analysis report, with the stored output of the list, full-view, conversation, reassembly and retransmission commands for each, taken before the reshaping. |
| 9 | The 400,000-frame capture from the conversation session and a set of 60 filter expressions with, for each, the expected count of matching frames worked out by the generator from its own record with separate plain code. |
| 10 | A generated capture of 1,000,000 frames of ordinary traffic with 15,000 name lookups and their answers, into which the generator plants and records 3 port scans, 2 opening-request floods, 4 address conflicts, 500 failed lookups and 50 malformed packets. |
