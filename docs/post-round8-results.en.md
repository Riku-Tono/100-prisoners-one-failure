# After Round 8 — two ways to win 15,051 placements

[Overview](../README.md) · [Round index](../START_HERE.en.md) · [Complete ZIP](../zip/100-prisoners-one-failure_complete_v1.1.1.zip) · [SHA-256](../zip/SHA256SUMS.txt)

Use the extracted complete ZIP for all commands. Numbered notes give file paths inside that ZIP.

**Research through 18 October 2026.** Eight prisoners each open at most four boxes. Seven must see their own number. The best verified score in these materials is **15,051 of 40,320**. One strategy saves three directed 7-cycles. Another trades two of those for one directed 6-cycle. Both keep all 14,736 wins of ordinary cycle following (CF). The second construction shows that a different combination can tie the first. Whether any strategy reaches 15,052 remains open.

[Round 8 results](round8-update.en.md) · [General proofs](post-round8-general-laws.en.md) · [Reproduction](../START_HERE.en.md)

## Why the two scores agree

For the constructions below, the first three openings follow CF. Only the fourth can change. Write $R_k$ for the number of rescued directed cycles of length $k$. Each leaves $(8-k)!$ ways to permute the other labels. Two cycles longer than four cannot coexist, and these rules cannot rescue an 8-cycle. Counting the original wins and the disjoint gains gives

$$
W=14{,}736+6R_5+2R_6+R_7.
$$

| Rule table | Rules | $R_5$ | $R_6$ | $R_7$ | Wins |
|---|---:|---:|---:|---:|---:|
| Three 7-cycles[^file1] | 208 | 52 | 0 | 3 | 15,051 |
| Neutral extension[^file2] | 210 | 52 | 0 | 3 | 15,051 |
| Mixed lengths[^file3] | 210 | 52 | 1 | 1 | 15,051 |
| Three-flip control[^file4] | 208 | 52 | 0 | 2 | 15,050 |
| Six-correct counterexample[^file5] | 208 | 52 | 0 | 2 | 15,050 |

The direct simulation[^file6] checks all 40,320 placements for each table and records zero lost CF wins. The last example matters even though it scores one fewer win. A 7-cycle can be rescued when exactly six of its members succeed. A search that requires seven correct decisions would miss it.

## Which routes to 15,052 were tested?

Each modified final choice can cost a win on a particular directed 4-cycle, its *loss word*. Its four labels form a *support*. To preserve every CF win, two rules cannot compete for a loss word or activate both members of a complementary pair of supports. An **orientation** selects one side of each of the 35 pairs. Six loss words per side give 210 slots. A block of four rules rescues a 5-cycle. At $R_5=52$, the 52 disjoint blocks consume 208 slots and leave room for at most two extra rules.

The branches below assume this representation, CF on the first three openings and preservation of every CF win. A **full star** uses every four-subset avoiding one label. A *flip* replaces one selected support by its complement. These support orientations are distinct from the local star patterns used to describe the windows of one 7-cycle.

### One rescued 6-cycle

With $R_6=1$, reaching 15,052 requires at least two 7-cycles. In the **standard three-flip orientation**, start with the four-subsets of labels 1 through 7. Replace 1234, 1235 and 1236 by 5678, 4678 and 4578. The archived finite search gives **$R_7\le1$** here, and the mixed-length table attains equality.

1. The 18 slots containing label 8 force six blocks. Together they reserve 24 slots. They admit 12 covers.
2. Of 20,160 pairs of a directed 6-cycle and a designated failing member, 3,168 meet the active support conditions. Symmetry reduces them to 88 classes. Only four survive the local tests.
3. These four classes allow 78, 89, 95 and 72 compatible pairs of 7-cycles. The 334 pairs have 4,644 distinct ways to combine their supporting blocks.
4. Two exact-cover implementations find no completion for any of the 4,644 cases. The positive control recovers 13 removed blocks of a known strategy.

For example, in one partial solution the slots `(1,2,3,7)` and `(1,2,7,3)` each have only one remaining candidate block. Both candidates need `(1,2,4,7)`. They cannot coexist. This illustrates the obstruction for one choice of blocks. The full conclusion uses the entire enumeration.

Japanese report[^file7] · Worked obstruction[^file8] · Independent completion record[^file9]

### No rescued 6-cycle

With $R_6=0$, reaching 15,052 requires at least four 7-cycles. The combined finite and solver evidence excludes this target for every **non-full-star** orientation in the stated model.

**Small numbers of flips.** Relabel a minimum-degree label as 8, where degree counts selected supports containing that label. Its degree is the number of flips from the star avoiding 8.

| Flips | Reason the target fails in the recorded analysis |
|---:|---|
| 1–2 | Blocks using label 8 need three supports containing it. Too few usable words remain for 52 blocks. |
| 3 | One of ten orientation classes survives the capacity tests. The standard orientation has 248 triangle representatives and 913 pair representatives. The 2,938 associated completion cases all fail. |
| 4 | One of 38 classes remains. Exhaustive completion rejects 48 triangle representatives and 21,097 compound cases, even without imposing $R_6=0$. |
| 5 | Both remaining classes can support at most 49 blocks. |
| 6 | Eight of 11 classes survive the capacity tests. Two rule models reject all eight. |
| 7 | Fourteen of 17 classes survive the capacity tests. The two models reject 12. A separate rule-sharing argument gives $R_7\le3$ in cases 9 and 15. The earlier solver timeouts carry no exclusion weight. |

The three-flip counts of 2,791 and 2,938 refer to different stages. An earlier computation closed 23 starting cases with a solver before enumerating their partial covers. The later enumeration recovers the same 2,791 cases and 147 more from 18 of those 23 starts. The independent comparison[^file10] identifies the extra cases by their fixed blocks and two added rules.

**Eight or more flips.** Every rescued 7-cycle supplies at least six correct decisions. Rotate and relabel those six positions consecutively. In the seven-correct case one can ignore any one position. Of $5^6=15{,}625$ assignments of rule sources, 70 distinct partial configurations survive. Four use no extra rule, 21 use one, and 45 use two. Testing 6,250,496 assignments of the remaining supports leaves 53,392 configuration–orientation pairs and 27,423 distinct orientations. Among these, 22,610 have minimum degree at least eight. Relabeling the prisoners reduces them to **1,378 classes**.

| Number of classes | Evidence |
|---:|---|
| 1,372 | Exact rational weights cover each admissible block pattern with weight at least one. Six times their total weight is less than 52, ruling out 52 blocks. |
| 1 | Class 1267 fails the integer capacity test in CBC and CP-SAT. This step relies on completed solver computations. |
| 5 | Classes 1255, 1291, 1305, 1319 and 1376 pass the relaxed capacity test. Two independently formulated full rule models return `INFEASIBLE` for each. |

See the Japanese nonstar report[^file11], four-flip report[^file12], [source map](post-round8-sources.md) and archived solver summary[^file13]. The standard three-flip audit is complete. The separate independent audit of the entire nonstar argument remains partial. The regular verification commands check the specified finite computations and certificates. Replaying the solver stages requires additional software.

**Open cases.** For a full star, the recorded exclusion of 3,735 cases fixes a particular set of 18 blocks. Other choices remain open. So do the remaining orientations with $R_6=1$, trade-offs with $R_5\le51$, changes before the final opening and strategies that give up some CF wins.

## What carries over to 100 prisoners?

For $2m$ prisoners and $m$ openings, each prisoner can succeed with probability at most $1/2$. The chance that at least $2m-1$ succeed is therefore at most $m/(2m-1)$ by the expected number of successes. A strategy can improve the group outcome by changing **which failures occur together**, even if every individual still succeeds half the time.

The [general proof](post-round8-general-laws.en.md) characterizes when two individual losses are compatible with a CF win, gives a local decoder for a fixed residue class and bounds gains from all long-cycle lengths. The residue checksums in that construction are mathematical constraints on label sequences. File integrity uses SHA-256 separately.

| For 100 prisoners | Probability or bound |
|---|---:|
| Ordinary CF | 31.18278207% |
| Explicit construction with gain $1/495000$ | 31.18298409% |
| Upper bound when only the final opening changes and all CF wins are kept | 31.19654350% (rounded up) |
| Upper bound with unrestricted strategies | $50/99$ |

For the restricted class the gain is at most $(H_{2m-2}-H_{m-1})/(2m^2)$, where $H_j$ is the $j$th harmonic number. No enumeration of $100!$ placements is involved. The eight-person score gives no optimality claim for 100 prisoners.


[^file1]: `repro/post-round8/work/inputs/baseline15051.rules.json`

[^file2]: `repro/post-round8/work/inputs/neutral15051.rules.json`

[^file3]: `repro/post-round8/work/inputs/new15051.rules.json`

[^file4]: `repro/post-round8/work/chatgpt_15050_received.rules.json`

[^file5]: `repro/post-round8/work/fullstar_six_witness_pure_completion_20261018_found_1.rules.json`

[^file6]: `verification/post-round8/certificates.json`

[^file7]: `repro/post-round8/work/2026-10-17_initial/RESULTS_ja.txt`

[^file8]: `repro/post-round8/work/2026-10-17_initial/completion/small_obstruction_ja.txt`

[^file9]: `repro/post-round8/work/2026-10-17_initial/archive_audit/completion_set_audit.json`

[^file10]: `repro/post-round8/work/chatgpt_compound_audit_relationship_ja.txt`

[^file11]: `repro/post-round8/work/NONSTAR_SUPPORT_EXCLUSION_2026-10-18.txt`

[^file12]: `repro/post-round8/work/FOURFLIP_PURE_COMPLETION_2026-10-18.txt`

[^file13]: `verification/post-round8-advanced/summary.json`
