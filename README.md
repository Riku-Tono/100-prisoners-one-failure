# The 100 Prisoners Problem with One Allowed Failure

[日本語](ja/README.md) · [Illustrated example](#which-box-should-prisoner-1-open-last) · [English results by round](START_HERE.en.md) · [Round 9 ZIP](zip/100-prisoners-one-failure_round9_2026-12-30.zip) · [Through post-Round 8 · v1.1.1](zip/100-prisoners-one-failure_complete_v1.1.1.zip) · [Previous release notes · v1.1.0](https://github.com/Riku-Tono/100-prisoners-one-failure/releases/tag/v1.1.0) · [SHA-256](zip/SHA256SUMS.txt)

**[Round 9 through 9-5](docs/round9.en.md) · 30 December 2026.** For ten prisoners, two 588-word strategies each win **1,300,032 of 3,628,800 placements** (35.825397%). Both preserve every cycle-following win and add 14,112. With a common anchor, the maximum code size lies between **588 and 600**. Whether 592 words are possible with order-eight symmetry remains open.

The [Round 9 ZIP](zip/100-prisoners-one-failure_round9_2026-12-30.zip) runs on its own. The [v1.1.1 archive](zip/100-prisoners-one-failure_complete_v1.1.1.zip) covers [Rounds 1–5 and 5-1](docs/rounds-1-5.en.md), [Rounds 6–7](docs/rounds-6-7.en.md), [Round 8](docs/round8-update.en.md) and the [follow-up through 18 October](docs/post-round8-results.en.md). Numbered notes on this page refer to files in v1.1.1.

This project records a research relay involving ChatGPT, Claude, Codex and Perplexity. It distinguishes proofs, explicit constructions, finite checks, restricted searches and open questions.

The central questions are **what changes when zero allowed failures becomes one, why it changes, and which laws hold for general $n=2m$**. Eight-person constructions and exclusions are part of that investigation; their numerical boundary does not by itself settle the 100-person problem.

**Allowing one failure makes it possible to strictly improve on ordinary cycle following.** A general construction guarantees an improvement of at least $1/495000$ in the 100-person problem. For eight prisoners, the best saved construction rescues **52 directed 5-cycles and three directed 7-cycles**, wins **15,051 of 40,320 placements** (about **37.328869%**), and preserves every placement won by cycle following. The number 52 is optimal for the stated 5-cycle rescue objective within a restricted strategy family. **The optimal total winning probability over all strategies remains unknown.**

## Problem

- There are $n=2m$ prisoners and $2m$ numbered boxes. A uniformly random permutation places each number $1,\ldots,2m$ in exactly one box.
- Prisoner $i$ may open at most $m$ boxes and succeeds only by **actually seeing their own number**. Prisoners may agree on a strategy beforehand, but cannot communicate or change the contents after the procedure starts. Each next box may depend on that prisoner's observed history.
- The group wins when **at least $2m-1$ prisoners succeed**. This differs from the classical objective requiring everyone to succeed.

In **cycle following (CF)**, prisoner $i$ first opens box $i$, then repeatedly opens the box numbered by the number just observed. A prisoner succeeds exactly when their permutation cycle has length at most $m$. If a longer cycle exists, at least $m+1$ prisoners fail. Consequently, allowing one failure does not change CF's winning set, and its exact probability is

$$
P_{\mathrm{CF}}=1-\sum_{k=m+1}^{2m}\frac1k.
$$

For 100 prisoners opening at most 50 boxes each, this is $0.3118278206898048\ldots$, approximately **31.182782%**. The often quoted **30.6853%** is the limiting value as the number of prisoners grows, rather than the finite 100-person value.

## Which box should prisoner 1 open last?

Eight prisoners can open four boxes each. Seven must find their own cards. Prisoner 1 sees **2 → 3 → 4** in boxes 1, 2 and 3. Cycle following sends them to box 4. One of the 208 pre-agreed rules sends them to box 7 instead.

| Cards in boxes 1 through 8 | Follow the cards | Only #1 switches | All use their rules |
|---|---:|---:|---:|
| A · 2 3 4 **7** 5 6 **1** 8 | 3 succeed · loss | 4 · loss | **7 · win** |
| B · 2 3 4 **1** 5 6 **7** 8 | 8 succeed · win | 7 · win | **7 · win** |

Only boxes 4 and 7 differ. In A, prisoners 1, 2, 3 and 4 gain a success together. In B, prisoner 1 misses, but the other seven still win. In both placements each person acts only on their own observations.

Across all 40,320 placements, **each person still succeeds exactly half the time**. What changes is who succeeds together. The Round 8 three-star construction keeps all 14,736 cycle-following wins and adds 315.

[Try the three strategies](docs/last-box.html) · [View the diagram in Japanese](docs/last-box.svg)  
Extract the complete ZIP, open `docs/last-box.html` in a browser and select **English**. You can check all 40,320 placements offline.

## General constructions

### One fixed cycle

For every $m\ge2$, fix one directed cycle of length $m+1$. Conditional changes to the final box of prisoners on that cycle preserve all CF wins and add exactly $(m-1)!$ winning placements. The improvement is

$$
\Delta P=\frac{(m-1)!}{(2m)!}.
$$

For $m=50$, this is $49!/100!\approx6.52\times10^{-96}$. This establishes strict improvement, although the gain is extremely small. See the archived proof[^file1].

### Safe cycle packing: Theorem M

Several exceptional cycles can coexist when their associated short loss cycles do not collide. With a common anchor, this becomes a single-deletion condition on words of distinct labels: two selected words must never produce the same word after deleting one symbol.

Theorem M gives an explicit construction for every $m\ge2$. Label the $2m-1$ non-anchor prisoners by $0,\ldots,2m-2$ and partition their length-$m$ words by the pair of checksums

$$
\left(\sum_{t=1}^{m}p_t\bmod(2m-1),\quad
\sum_{t=1}^{m-1}t\,[p_t>p_{t+1}]\bmod m\right).
$$

Each class satisfies the required deletion condition. The post-Round-8 proof additionally shows that **every class has exactly $(2m-2)!/m!$ words**, so the fixed class $(0,0)$ already gives

$$
P_{\mathrm{new}}-P_{\mathrm{CF}}=\frac{1}{2m^2(2m-1)}.
$$

Thus the 100-person problem has an attainable winning probability of at least

$$
P_{\mathrm{CF}}+\frac1{495000}
\approx0.311829840892.
$$

This is an **attainable lower bound**, not the optimal probability. Its basis is a general proof, with finite examples used as implementation checks; the 100-person placements were not exhaustively enumerated. See the proof audit[^file2]. The audit requires an exceptional target to be unopened and different from CF's ordinary next box. The construction satisfies these conditions. Its novelty in the literature has not been established.

### An anchor strategy that ignores observation order

For $m\ge3$, choose $m$ anchors $A$ and a directed cycle $T$ on them. Write $p(a)$ for the predecessor of anchor $a$ in $T$. Non-anchors follow CF. An anchor $a$ makes at most one jump: after observing every number in $A\setminus\{a,p(a)\}$, while not yet having observed $p(a)$ or found their own number, they next open box $p(a)$ if a box opening remains. Afterwards they follow the observed numbers. When this would revisit an opened box, any unopened box may be chosen.

Let $W$ be CF's winning set. Let $R_T$ consist of placements containing a cycle obtained by inserting one non-anchor into one edge of $T$. The set-based strategy $S_T^{\mathrm{set}}$ satisfies

$$
W(S_T^{\mathrm{set}})=W\sqcup R_T,
\qquad |R_T|=m\,m!.
$$

This is a construction theorem for all $m\ge3$, not an optimality theorem. An anchor harmed on an old winning placement must have its prescribed predecessor outside its own cycle; two anchors cannot suffer such a loss simultaneously. Conversely, rescuing all anchors on a long cycle forces its anchor order to be $T$.

The general proof[^file3] is archived in Japanese. The earlier ordered strategy $S_T$ has the same **group winning set**, but individual successes and box-opening paths need not agree. Historical exhaustive checks gave $294/720$ for six prisoners and $14832/40320$ for eight, with zero lost CF wins. Those set-strategy checks are separate from the Round 7 verification suite.

## Small-instance results and evidence

Counts refer to uniformly random permutations. The table includes the earlier audits and the Round 9 simulations for ten prisoners.

| Prisoners / boxes per prisoner | CF wins | Constructions | Status |
| --- | ---: | --- | --- |
| $4/2$ | $10/24$ | $13/24$; Theorem M gives $11/24$ | See the [Round 1 enumeration](docs/rounds-1-5.en.md) for an independent finite check of $13/24$. |
| $6/3$ | $276/720$ | Theorem M: $284/720$; larger anchored design: $288/720$; ordered and set-based anchor strategies: $294/720$ | Historical exhaustive checks over 720 placements. **Optimality of 294 is open.** |
| $8/4$ | $14736/40320$ | Theorem M: $14916/40320$; set-based anchor strategy: $14832/40320$; fixed-anchor 49 cycles: $15030/40320$; free-omission 51 cycles: $15042/40320$; 52 cycles: $15048/40320$; six-cycle coexistence: $15050/40320$; **three-star construction: $15051/40320$** | 49 is optimal in the fixed-anchor packing family. **52 is optimal for 5-cycle rescue by CF-preserving final-box modifications. Total-win optimality is open.** |
| $10/5$ | $1285920/3628800$ | Set-based anchors $1286520/3628800$, Theorem M $1293984/3628800$, 584 words $1299936/3628800$, **588 words $1300032/3628800$** | [Round 9](docs/round9.en.md) checked all placements for the 584-word and both 588-word constructions. Zero lost CF wins. Overall optimality is open. |

The archived four-person upper-bound document[^file4] and six-person strategy code[^file5] provide the original evidence. Finite enumeration checks a particular implementation; it does not replace a theorem for arbitrary $m$.

## Rounds 4–8: what changed

### Round 4: 49 with a fixed anchor, 51 with a free omitted prisoner

The fixed-anchor packing uses length-4 words on seven labels. For each ordered pair of labels there are 15 length-3 words containing it, and each selected length-4 word containing the pair consumes two of them. At most seven selected words contain any given ordered pair. There are 42 ordered pairs and each selected word contains six, so $6N\le42\cdot7$, giving **$N\le49$**. A saved 49-cycle construction attains this bound.

A different family allows the omitted prisoner to vary by cycle. Its historical 51-cycle certificate wins 15,042 placements. Round 7 closes the former 51-versus-52 gap for the 5-cycle objective; it does not turn 49 or 52 into an upper bound over all adaptive strategies. The Round 4 reproduction suite[^file6] and the saved baseline rule table[^file7] remain available.

### Round 6: restricted mixed-strategy searches

Starting from the 51-cycle baseline, the saved best strategy actually using an early jump wins **15,030** placements. A different final-box strategy rescues two length-6-cycle placements and wins **15,038**, trading away six length-5-cycle placements. Both preserve all CF wins. These are restricted search results, not optimality bounds; neither exceeded the 15,042 baseline. See the Round 6 report[^file8], early-jump certificate[^file9], and six-cycle certificate[^file10].

### Round 7: 52-cycle construction and structural explanation

Three saved constructions each use **208 final-box rules**, rescue **52 directed 5-cycles**, and win

$$
14736+52\cdot3!=15048
$$

of the 40,320 placements, with **zero lost CF wins**. Two implementations directly simulated every placement for each construction in the 2026-10-12 Round 7 checks.

The short upper-bound proof counts directed loss 4-cycles. CF preservation permits at most one side from each of the 35 pairs of complementary four-person supports. Each selected support has six directed cycle words, giving at most 210 available words. Every rescued 5-cycle needs four distinct words, and one rule can correctly rescue only one directed 5-cycle. Therefore

$$
4N_5\le210,\qquad N_5\le52.
$$

The certificates attain this bound. The symmetric construction uses the 35 four-person subsets of $\{1,\ldots,7\}$ and is invariant under $g=(1\ 2\ 3\ 4)(5\ 6)$. It has **13 orbits**, using 208 of 210 words and leaving exactly $(1\ 2\ 3\ 4)$ and $(1\ 4\ 3\ 2)$ unused. Fixing the support family turns the problem into a matching problem in a 4-uniform hypergraph. The [English supplement](docs/round7-verification.en.md) gives the complete scoped counting proof, the 13 representatives, and the rule semantics.

The earlier 51-cycle solution cannot be extended by adding one cycle while retaining its cycles, even if their omitted prisoners are reassigned: the supplied exact extension program rejected all **2,265 candidates** on rerun. A 52-cycle solution nevertheless exists with the same support family after relabeling. The 51-cycle solution is maximal under that extension operation, rather than maximum.

The archived Round 7 searches starting from 52 cycles did not improve 15,048. Keeping the 208 rules fixed and adding rules only on the two unused words was fully scanned in **867 local cases** across the three constructions, also without improvement. These statements are limited to the inspected search spaces. The independent audit[^file11] records their exact scope.

### Round 8: mixed cycle lengths and 15,051 wins

The scope remains **eight prisoners, four openings each, at least seven successes, the first three boxes following CF, and only the fourth box changed**, with all 14,736 original CF wins preserved. Let $R_k$ count rescued directed cycles of length $k$, rather than individual placements. In this family, $R_8=0$ and

$$
N_{\mathrm{win}}=14736+6R_5+2R_6+R_7.
$$

The 5-cycle upper bound of 52 remains valid, while rescuing additional longer cycles improves the total winning count:

| Construction | Rules | $R_5$ | $R_6$ | $R_7$ | Wins / 40,320 | Lost CF wins |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| One 7-cycle star | 208 | 52 | 0 | 1 | 15,049 | 0 |
| Two 7-cycle stars | 208 | 52 | 0 | 2 | 15,050 | 0 |
| One 6-cycle alongside 52 rescued 5-cycles | 210 | 52 | 1 | 0 | 15,050 | 0 |
| **Three 7-cycle stars** | **208** | **52** | **0** | **3** | **15,051** | **0** |

Each star supplies all seven correct final-box windows for its directed 7-cycle. The best saved construction therefore wins **37.328869%** of placements. On **2026-10-13**, the archived independent auditor was rerun: all four constructions passed direct simulation of all 40,320 placements, structural and CSV certificate checks, and package hash checks. The two separately saved JSON files matched the archive. **15,051 is an attainable count; total-win optimality remains unproved.**

The three-star certificate[^file12], six-cycle certificate[^file13], complete four-construction archive[^file14], and independent audit report[^file15] specify the strategies and their checks.

**Proofs and local enumeration.** Within this family, $R_5=52$ implies $R_6\le1$. The saved audit independently enumerated 255,879 local rule tables and checked the uniqueness argument behind this bound. If $M$ is the number of rules, $F_5$ counts rescued 5-cycles having all five correct rules, and $E$ counts rules outside rescued 5-cycles, the additional coexistence inequalities are

$$
M=4R_5+F_5+E\le210,\qquad 2R_6\le3E,\qquad R_6\le\frac{E(E-1)}2.
$$

In particular, $R_5=52$ and $R_6\ge1$ force $E=2$, $F_5=0$, $M=210$, and $R_6=1$. For 7-cycles receiving at least six correct windows from 5-cycle blocks, the local classification has **28 partial-star patterns and one full-star pattern**, checked over $6^7=279936$ assignments. These are local block patterns, not 29 different rescued cycles; when extra rules supply windows, their contributions must be retained.

**Completed finite analysis of coexistence.** Under $R_5=52,R_6=1$, every rescued 7-cycle avoids the two external rules, contains the six labels of the rescued 6-cycle, and uses the same seventh label. Exchanging labels 7 and 8 reduces the local candidate list from 936 to **468**, without fixing the support family of the complete rule table. The resulting 7,638 local witnesses give **60,481 pairwise conflict inequalities**. Exact clique enumeration gives a maximum of 11, hence the conditional bound $R_7\le11$. A clique records pairwise local compatibility; it does **not** construct a strategy rescuing 11 cycles or complete a common 52-block design. The saved independent audit reproduced the candidate sets, graph, and bound.

A separate order-5 symmetric certificate[^file16] uses 210 rules and wins 15,048 placements with no CF loss. It disproves an unconditional extension of the 208-rule “symmetry group is a 2-group” conclusion to 210 rules. For the specific **order-5 invariant, $R_5=52$, at-most-210-rule branch**, the saved finite analysis and independent audit completed **6,432 branches with zero `UNKNOWN`**, giving $R_7=0$. This conclusion does not exclude asymmetric strategies. The research report[^file17] and machine-readable summary[^file18] explain these scoped results.

**Search status at the end of Round 8.** The six saved general CP-SAT runs ended `UNKNOWN`. The two immediate routes to 15,052 wins were $R_5=52,R_6=1,R_7\ge2$ and $R_5=52,R_6=0,R_7\ge4$. Trades with $R_5\le51$ were unresolved as well. Those `UNKNOWN` runs are not exclusion evidence. Later progress closes specified nonstar branches below; it does not settle the overall questions. The local enumeration, clique and symmetry results above are archived Round 8 results, distinct from the post-Round-8 checks.

## Progress after Round 8, through 2026-10-18

### General laws: individual success and simultaneous losses

CF itself gains no placements from allowing one failure: its failure count is zero or at least $m+1$. For **any adaptive strategy**, each prisoner's success probability is at most $1/2$, so the number $X$ of successful prisoners satisfies $\mathbb E[X]\le m$ and $\Pr(X\ge2m-1)\le m/(2m-1)$. This weak all-strategy upper bound does not determine the optimum. The constructions improve the **joint pattern of failures**, while individual success probabilities can remain exactly $1/2$.

A general loss-witness criterion makes pointwise preservation of CF wins precise. For two distinct prisoners, combine their observed arrows and original CF cycles from failed runs. Their losses can coexist in a CF-winning placement exactly when this union is a consistent partial injection whose path and cycle components all have at most $m$ vertices. Thus preserving every CF win means ruling out every such pair. For final-box modifications, this reduces to at most one rule per directed loss $m$-cycle and at most one active side of each complementary support pair. This criterion does not cover exchanges that deliberately sacrifice some CF wins.

The checksum construction now has a self-contained equal-class-size proof. Every residue pair has $(2m-2)!/m!$ words, and fixed residues $(0,0)$ attain the existing general gain exactly. A prisoner can recover the missing label from the first checksum and test its insertion positions using the second, requiring $O(m^2)$ comparisons rather than a stored table of all words. This confirms and makes explicit the earlier lower bound; it does not improve its value.

For **CF on the first $m-1$ openings, only the final box changed, and every CF-winning placement preserved**, counting correct rule-placement incidences across all long-cycle lengths gives

$$
\Delta P\le\frac{H_{2m-2}-H_{m-1}}{2m^2},\qquad m\ge2,
$$

where $H_j=\sum_{r=1}^j1/r$. Full $2m$-cycles cannot be rescued because opposite history supports are complementary; at most $m$ prisoners can succeed. The gain upper bound is $O(m^{-2})$ **within this class**. Earlier changes and strategies trading old CF wins are outside it. The older $1/(2m^3)$ bound concerns only the $(m+1)$-cycle contribution, or the total gain of the anchored deletion-code family.

| 100 prisoners, 50 openings each | Winning probability | Evidence and scope |
| --- | ---: | --- |
| Ordinary CF | 31.1827820690% | Exact formula |
| Fixed checksum class | 31.1829840892% | Explicit construction; gain $1/495000$ |
| CF-preserving final-box class | At most 31.1965434924% | General upper bound; attainment unproved |

The lower construction adds **0.0002020202 percentage points**; the restricted upper bound permits at most **0.0137614234 percentage points**. The [English proof supplement](docs/post-round8-general-laws.en.md) gives the arguments and exact arithmetic. Fresh finite checks verify the supplied single-block and checksum strategies on every four-, six-, and eight-person placement, including checksum counts 11/24, 284/720, and 14,916/40,320, with zero lost CF wins. These checks do not replace the general proofs or enumerate $100!$ placements.

### Eight-person constructions and exclusions

Saved rule tables exhibit different ways to attain the same score. The new mixed-length table reaches **15,051** with $(R_5,R_6,R_7)=(52,1,1)$, while the earlier baseline has $(52,0,3)$. The direct simulation record[^file19] checks the following tables on all 40,320 placements, with zero lost CF wins:

| Saved table | Rules | $R_5$ | $R_6$ | $R_7$ | Wins |
| --- | ---: | ---: | ---: | ---: | ---: |
| Baseline `baseline15051` | 208 | 52 | 0 | 3 | 15,051 |
| Neutral extension `neutral15051` | 210 | 52 | 0 | 3 | 15,051 |
| Mixed-length `new15051` | 210 | 52 | 1 | 1 | 15,051 |
| Standard-three-flip control | 208 | 52 | 0 | 2 | 15,050 |
| Full-star six-correct counterexample | 208 | 52 | 0 | 2 | 15,050 |

The completed nonstar exclusion concerns **52 four-rule 5-cycle blocks plus at most two extra rules, first three boxes CF, only the fourth changed, all CF wins preserved, and $R_6=0$**. An orientation chooses one side of each of the 35 complementary four-element support pairs. Here **full-star** means all 35 four-subsets avoiding one label, up to relabeling. In this model, **every nonstar orientation is excluded for $R_7\ge4$**; the full-star case remains partly open.

| Finite stage | Completed evidence |
| --- | --- |
| Standard three-support flip | 248 triangle orbits; 913 pair-union representatives and 2,938 completion cores exhausted |
| Four-support flip | 48 triangle representatives and 21,097 composite cores excluded |
| General normalized witness screen | 70 cores; 6,250,496 support assignments; 27,423 distinct surviving orientations |
| Minimum support degree at least 8 | 22,610 orientations reduced to 1,378 $S_8$ orbits |

Among those 1,378 orbits, **1,372 have exact rational dual exclusions**, checked with Python `Fraction`. One further orbit is excluded by a completed **CBC integer-solver** run, agreeing with the original CP-SAT result. The remaining five capacity-feasible orbits are excluded by **two independently built complete rule models**, both terminating `INFEASIBLE`. The degree-1-through-7 families are joined by their saved structural, capacity, and completed rule-model exclusions. These evidence types are kept separate; time-limited `UNKNOWN` runs are not used as impossibility proofs.

In the full-star family, **3,735 cores with a particular set of 18 blocks fixed** were excluded, but other witness branches remain open. A separate 15,050-win full-star example rescues a 7-cycle with **exactly six successful members**. It invalidates the proposed reduction that every rescued 7-cycle must have all seven succeed. The best saved attainable count remains **15,051/40,320**; no global optimality follows from these exclusions.

Claude Desktop's independent **`AUDIT_PASS` applies to the standard three-flip result**. Its newer review of the all-nonstar chain is **`PARTIAL`**, with some cited scripts unavailable in that review. It is not a completed second audit of all nonstar orientations. The broader conclusion is supported by the saved Codex computations and independent implementations documented in the [source and evidence map](docs/post-round8-sources.md).

### Reproduce this update

The source map replaces missing continuous conversation logs with file provenance, saved results, and explicit reproduction limits. It also identifies the two [shared conversations](https://chatgpt.com/share/6ad4a125-8c20-83ee-b87e-ca6419d91922) [provided by the author](https://chatgpt.com/share/6ad4a13c-792c-83ec-813c-ee3d16c21a9a); they are context, not executable certificates.

From the extracted project root:

```powershell
python -X utf8 repro/check_integrity.py
python -X utf8 repro/run_post_round8_verification.py
```

See the [post-Round-8 reproduction guide](docs/post-round8-reproduction.md) and fresh check record[^file20]. The quick checks verify saved constructions, general-law implementation checks, and archived evidence consistency. Heavy enumeration and solver reruns have separate dependencies and commands; the quick runner does not repeat every historical exclusion.

## Round 9 · Ten prisoners and a common anchor

A word of five different labels specifies a 6-cycle through a fixed anchor. A collection is safe when deleting one symbol in all possible ways gives distinct results. Each selected cycle adds 24 wins. The [symmetric](docs/round9/words_588.txt) and [asymmetric](docs/round9/words_588_asymmetric.txt) constructions each give 2,940 distinct deletion results.

**588 is optimal under an order-12 subgroup of symbol permutations.** For order eight the possible maxima are 584, 592 and 600. The [search table](docs/round9/status.tsv) records 950 exclusions among 10,687 positional branches. All 2,679 original cases still have open branches. See the [derivation, evidence and verification commands](docs/round9.en.md).

## Reproduce the earlier constructions in v1.1.1

From the extracted project root, run Python 3 with its standard library:

```powershell
python -X utf8 repro/run_verification.py
```

The **2026-10-12 Round 7 release** passed all **13 tasks**. The runner checks the Round 4 suite, independently audits the three Round 7 certificates, simulates each 52-cycle construction with two implementations, checks selected Round 6/7 strategies, scans the 867 local cases, and reruns the 51-cycle extension test. See Round 7 check results[^file21] and the [reproduction guide](docs/reproduction.md). It verifies saved constructions; it does not rerun the heuristic or CP-SAT searches.

The three primary Round 7 strategies are symmetric[^file22], split unused words[^file23], and weighted threshold family[^file24]. A JSON rule `[i, history, target]` means that prisoner `i`, after seeing that exact ordered history, opens box `target` next. Their `mixed-n8-v1` schema also permits earlier jumps; **these three certificates contain no early rules**, only 208 histories of length three for the fourth box. The English supplement specifies precedence, stopping, and fallback behavior.

The **2026-10-13 Round 8 recheck** is separate from that 13-task Round 7 runner. From the extracted project root, audit the four archived Round 8 constructions with Python's standard library:

```powershell
python -X utf8 "results/8ラウンド5・6・7巡回の共存条件と競合不等式/Codex/audit_round8_independent.py" "results/8ラウンド5・6・7巡回の共存条件と競合不等式/Claude/2/round8_claude_2026-10-12.zip" --output round8_certificate_audit.json
```

The auditor[^file25] reads certificate data from the ZIP without executing its scripts. It checks package hashes, raw rule tables, CSV/cycle certificates, and all 40,320 placements for each construction. The resulting JSON should report `status: PASS`, counts 15,049 / 15,050 / 15,050 / 15,051, and zero lost CF wins. It does not rerun the clique, order-5 branch enumeration, or CP-SAT searches.

## Open questions and limits

- Can the common-anchor code reach 600 words for ten prisoners? Under order-eight symmetry, can it reach 592? [Round 9](docs/round9.en.md) leaves both questions open.
- The best total winning count for eight prisoners, including final-box strategies that also rescue length-6 or length-7 cycles, is unknown. **15,051 is the best saved attainable count, not a proved total-win optimum.** For $R_5=52,R_6=0,R_7\ge4$, nonstar orientations have been excluded in the stated block-plus-extras model; the remaining full-star witness branches are open. The $R_5=52,R_6=1,R_7\ge2$ route outside excluded branches and trades with $R_5\le51$ remain open.
- The best unrestricted adaptive strategy for six prisoners, or for 100 prisoners with one allowed failure, is unknown. The six-person 294 strategy should not be treated as a general optimal strategy.
- For CF-preserving final-box modifications, the number of rescued directed $(m+1)$-cycles obeys $N_{m+1}\le\lfloor(2m-1)!/(m\,m!)\rfloor$. Their probability contribution is at most $1/(2m^3)$. This bound concerns that cycle-length objective; it is not a bound on the total gain of broader strategies.
- The harmonic bound controls total gain in the CF-preserving final-box class. The best general gain when earlier openings change, or when some old CF wins may be sacrificed, remains undetermined. The loss-witness criterion alone does not supply an improved construction.
- Attainment of the general cycle-count bound for $m\ge5$, classification of support families admitting 52 cycles at $m=4$, and safe combinations of multiple early jumps remain open. The Round 7 source contains larger-instance search observations; they were not independently rechecked for this release.
- Novelty in the literature has not been established. Classical all-success optimality results do not establish optimality for this one-failure objective.

## Repository and reading order

Related literature includes [Curtin and Warshauer, *The Locker Puzzle*](https://www.cl.cam.ac.uk/~gw104/Locker_Puzzle.pdf), which treats the classical all-success objective, and [Lodato, Shekatkar, and Wong, *On partial information retrieval: the unconstrained 100 prisoner problem*](https://arxiv.org/abs/2012.13484), which studies success thresholds. These references provide context; they are not cited as proofs of optimality or novelty for the constructions in this repository.

See the [English results by round](START_HERE.en.md) for the archived reports, verification commands and limits of each claim. The v1.1.1 archive preserves the earlier documents under `results/` and `repro/`. The Round 9 archive contains its own reports and checks. Historical conversation logs are outside this distribution.


[^file1]: `results/1巡回追跡法を厳密に超える戦略/Claude版/巡回追跡を超える戦略_整形済み.md`

[^file2]: `results/4ラウンド同じ番号集合で異なる巡回順も安全に詰め込めるか/Cluade/安全な巡回詰め込み構成の証明監査.txt`

[^file3]: `repro/S_T_set_proof_2026_10_09.md`

[^file4]: `results/1巡回追跡法を厳密に超える戦略/Claude版/4人囚人問題_上界13-24の証明.docx`

[^file5]: `results/1巡回追跡法を厳密に超える戦略/Claude版/verify_294.py`

[^file6]: `repro/round4/round4_cycle_packing/run_checks.py`

[^file7]: `repro/round4_baseline_n8.json`

[^file8]: `repro/round6_mixed_search_report.md`

[^file9]: `repro/best_explored_mixed_n8.json`

[^file10]: `repro/six_cycle_probe_strategy.json`

[^file11]: `repro/round7_52_independent_audit.md`

[^file12]: `results/8ラウンド5・6・7巡回の共存条件と競合不等式/Claude/2/best15051_three_stars_n8.json`

[^file13]: `results/8ラウンド5・6・7巡回の共存条件と競合不等式/Claude/2/best15050_six_cycle_n8.json`

[^file14]: `results/8ラウンド5・6・7巡回の共存条件と競合不等式/Claude/2/round8_claude_2026-10-12.zip`

[^file15]: `results/8ラウンド5・6・7巡回の共存条件と競合不等式/Codex/round8_independent_audit.txt`

[^file16]: `results/8人囚人問題の混合長巡回救済/Astra/order5_symmetric_210rules_n8.json`

[^file17]: `results/8人囚人問題の混合長巡回救済/Astra/round8_research_report_ja.txt`

[^file18]: `results/8人囚人問題の混合長巡回救済/Astra/research_summary.json`

[^file19]: `verification/post-round8/certificates.json`

[^file20]: `verification/post-round8/current_checks.json`

[^file21]: `verification/current_checks.json`

[^file22]: `repro/best52_costar_Z4_n8.json`

[^file23]: `repro/best52_costar_splitY_n8.json`

[^file24]: `repro/best52_threshold_n8.json`

[^file25]: `results/8ラウンド5・6・7巡回の共存条件と競合不等式/Codex/audit_round8_independent.py`
