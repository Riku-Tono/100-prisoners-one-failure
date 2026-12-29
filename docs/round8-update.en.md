# Round 8 — combining rescues of 5-, 6- and 7-cycles

[Overview](../README.md) · [Round index](../START_HERE.en.md) · [Complete ZIP](../zip/100-prisoners-one-failure_complete_v1.1.0.zip) · [SHA-256](../zip/SHA256SUMS.txt)

Use the extracted complete ZIP for all commands. Numbered notes give file paths inside that ZIP.

**Results through 13 October 2026.** Can we keep the Round 7 maximum of 52 rescued 5-cycles and win more placements? Yes. The best Round 8 rule table also rescues three 7-cycles, winning **15,051 of 40,320 placements** (about 37.328869%). A second design rescues a 6-cycle alongside the 52 and wins 15,050. The first count is an achieved lower bound. The optimal total remains open.

These results concern **eight prisoners**. Each opens at most four boxes and at least seven must find their own numbers. We keep the first three openings of cycle following (CF), allow a change only on the fourth opening, and keep every one of the 14,736 CF wins. All exclusions below depend on those restrictions. The eight-person counts do not establish an optimum for 100 prisoners.

## How the extra wins arise

A rule `(b, a, h1, h2, h3)` tells prisoner `a` to open box `b` after seeing `h1, h2, h3` in order. The five labels are distinct. On a directed cycle, the correct **window** for that prisoner is the path from their predecessor through them to their next three successors. It sends them to the predecessor's box, which contains their own number.

Let $R_k$ count directed $k$-cycles with at least $k-1$ correct windows. Rotations describe the same cycle, while reversal changes it. These are the **rescued cycles**. Each contributes $(8-k)!$ placements, since the remaining prisoners can be permuted freely and all lie on cycles of length at most three. Two long cycles cannot fit in one placement.

A rule risks a loss on the directed 4-cycle $(a,h_1,h_2,h_3)$, called its *loss word*. Its unordered set of labels is its *support*. Preserving CF wins permits at most one rule per loss word and forbids two complementary supports. In an 8-cycle, windows four positions apart have complementary supports. At most four can therefore be correct, so $R_8=0$. The count is

$$
N = 14{,}736 + 6R_5 + 2R_6 + R_7.
$$

| Construction | Rules | $R_5$ | $R_6$ | $R_7$ | Wins | Lost CF wins |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| One full star | 208 | 52 | 0 | 1 | 15,049 | 0 |
| Two full stars | 208 | 52 | 0 | 2 | 15,050 | 0 |
| One 6-cycle[^file1] | 210 | 52 | 1 | 0 | 15,050 | 0 |
| Three full stars[^file2] | 208 | 52 | 0 | 3 | **15,051** | 0 |
| Order-5 symmetry[^file3] | 210 | 52 | 0 | 0 | 15,048 | 0 |

In the three-star construction all seven prisoners on each of the following cycles succeed.

- $(1\ 2\ 3\ 4\ 5\ 6\ 7)$
- $(1\ 2\ 7\ 4\ 6\ 5\ 3)$
- $(1\ 3\ 5\ 7\ 2\ 6\ 4)$

An independent simulation opened boxes on all 40,320 placements for each table. The first four certificates[^file4] also passed checks of the archived hashes, raw rules and CSV data[^file5]. As the Japanese audit[^file6] explains, the winning sets can change even when the count improves. Going from two stars to three gained 187 placements and lost 186, all outside the original CF wins.

## Why at most one 6-cycle can coexist with 52 rescued 5-cycles

Closing a rule's five-label path gives a unique directed 5-cycle. A rescued 5-cycle contributes a **block** of four correct rules and sometimes a fifth. Let $F$ count the rescued 5-cycles with all five rules, $E$ the rules outside all rescued 5-cycles, and $M$ the total rules. The 70 four-label supports form 35 complementary pairs, and each support has six directed words. Therefore

$$
M=4R_5+F+E\le 210.
$$

Fix a 6-cycle $C$ and let $Q_v$ be the directed 5-cycle obtained by deleting $v$. For two rescued cycles $Q_v,Q_w$, the rule in $Q_v$ targeting $w$ and the rule in $Q_w$ targeting $v$ would use the same loss word. At least one has to be omitted. Each rescued cycle can omit at most one target. If $k$ of the deletion cycles are rescued, then $k(k-1)/2\le k$, giving $k\le3$.

The six windows of $C$ belong to six different deletion cycles. A rescue needs at least five windows, so at least two rules must be external. Each external path can be a window on three 6-cycles, and a pair of distinct such paths can occur together on at most one 6-cycle. Hence

$$
2R_6\le 3E,\qquad R_6\le E(E-1)/2.
$$

At $R_5=52$ only two rules remain in the budget. A 6-cycle rescue then forces $E=2$, $F=0$, $M=210$ and **$R_6=1$**. The 15,050-win example attains this bound.

The local enumeration[^file7] checks the stronger structural statement by allowing, for each loss word, either no rule or one of its two candidate rules. It omits the global support constraints, so every actual strategy still projects to an allowed local table.

| Correct 6-cycle windows | Tables examined | Maximum windows from rescued 5-cycles |
| --- | ---: | ---: |
| All six | 19,683 | 2 |
| Five, for each of six possible missing prisoners | 39,366 per prisoner | 3 |
| Total | 255,879 | |

For a given missing prisoner, exactly one **choice of three blocks and their omitted targets** reaches three. Three local tables have that choice, but two exceed the external rule budget when $R_5=52$. Relabel the cycle as $(1\ 2\ 3\ 4\ 5\ 6)$ with **prisoner 2** missing the correct window. The forced blocks are $(1\ 2\ 4\ 5\ 6)$ omitting target 2, $(1\ 3\ 4\ 5\ 6)$ omitting 1, and $(2\ 3\ 4\ 5\ 6)$ omitting 3. The two external rules are $P=(5,6,1,2,3)$ and $Q=(6,1,2,3,4)$. Together they trace the path $5\to6\to1\to2\to3\to4$.

The original proof and audit[^file8] give the skip argument in full. The corrected construction report[^file9] distinguishes the missing prisoner from the rule index. The 14 forced rules fix 14 supports on the six labels. The choice between $\{1,2,3,5\}$ and its complement $\{4,6,7,8\}$ stays free.

## Full and partial stars

For a 7-cycle $(c_0,\ldots,c_6)$, delete each adjacent pair $c_x,c_{x+1}$ in turn. The remaining five labels form a possible block. A **full star** uses all seven blocks, each omitting target $c_{x-1}$ (indices modulo seven). Its 28 rules have distinct loss words and supply all seven windows. Six correct windows suffice for rescue.

For each of the seven blocks the local enumeration chooses absence or one of five omitted targets. Of $6^7=279{,}936$ assignments, 7,269 avoid conflicts. Exactly **28 partial stars** supply six windows and **one full star** supplies seven. The enumeration[^file10] counts block patterns for a given cycle. A full star contains six-block witnesses too. When external rules supply windows, a search must explicitly count them before applying this classification.

In the seven-label support family with $R_5=52$, the historical solver logs excluded 35 classes of four full stars, two of five and one of six. The audit[^file6] checked representative coverage and solver records. It did not independently certify an infeasibility proof. Partial stars and more general support choices remain relevant.

## What the compatibility graph bounds

Assume throughout this section that $R_5=52$ and $R_6=1$. We use the normalized six labels and rules $P,Q$ above.

1. **Exclude the ten 7-cycles that use external windows.** Eight have one external window and two have both. They would need five and four block windows respectively. The local audit[^file11] checks those actual requirements. None reaches six correct windows.
2. **Keep the six core labels.** The 14 fixed supports leave at most one available support containing both 7 and 8. A five-label block containing both would need at least two such supports. A 7-cycle containing both has at least three windows containing both, so it cannot be rescued.
3. **Choose one seventh label.** Six block windows on one rescued 7-cycle require 24 distinct supports. Reusing a support would repeat the cyclic order induced by the same 7-cycle, hence its loss word. At least four blocks contain the outside label, with at least three supports each containing that label. Rescuing cycles on both sides would require at least $12+12=24$ choices from just 20 complementary pairs. Exchanging 7 and 8 therefore lets us consider only rescued 7-cycles on labels 1 through 7. **Other blocks may still use 8.**

A witness is a local choice of blocks that supplies the required windows consistently with the fixed rules. Two candidate cycles are adjacent if some pair of their witnesses is compatible.

| Scope | Candidates | Witnesses | Compatible pairs | Conflicting pairs |
| --- | ---: | ---: | ---: | ---: |
| Both choices of outside label, from 5,760 directed 7-cycles | 936 | 15,276 | 97,594 | 339,986 |
| After the exchange of 7 and 8 | 468 | 7,638 | 48,797 | 60,481 |

The independent graph audit[^file12] matched the saved adjacency lists, verified an 11-clique and exhausted the search for a 12-clique. Any set of simultaneously rescued cycles must form a clique. This gives **$R_7\le11$** and **$N\le15{,}061$** in this branch only. Different edges may use different witnesses for the same vertex. An 11-clique leaves open whether a common choice of witnesses exists and whether those blocks extend to 52.

## What order-5 symmetry permits

The order-5 example is invariant under $(1\ 2\ 3\ 4\ 5)$. The two cycles $(1\ 2\ 3\ 4\ 5)$ and $(1\ 3\ 5\ 2\ 4)$ each have five rules. The other 50 rescued 5-cycles form ten orbits of size five. This verified example[^file13] shows why the symmetry argument for 208 rules cannot automatically be extended to 210 rules.

In any such invariant solution with $R_5=52$, the number of fixed rescued 5-cycles must be congruent to 52 modulo five. There are only four possible fixed cycles. Exactly two are therefore fixed and each needs all five rules by rotational symmetry. Thus $F=2$ and $E=0$, so $R_6=0$. An independent exact-cover calculation checked whether a 7-cycle can coexist with this symmetry, allowing the support family to vary.

| Calculation | Branches | Outcomes |
| --- | ---: | --- |
| 6 pairs of fixed cycles × 64 invariant families of supports | 384 | 18 feasible branches, 366 without a cover |
| 6 pairs × 144 orbits of 7-cycles × 7 choices of a window allowed to fail | 6,048 | 672 rule conflicts, 1,152 conflicts with the complete fixed cycles, 4,224 without a cover |

All 6,432 branch outcomes[^file14] matched, with no undecided cases. Each of the 18 feasible branches can contain more than one solution. This proves by finite enumeration that **$R_7=0$ under order-5 symmetry and $R_5=52$** in the stated family. The conclusion leaves asymmetric strategies open.

## What remained open on 13 October

The six general solver runs[^file15] all ended `UNKNOWN`. Each allowed the selection of 52 blocks to change. A timeout gives no exclusion.

| Target for at least 15,052 wins | Runs | Rule budget | Search settings |
| --- | ---: | --- | --- |
| $R_5=52$, $R_6=1$, $R_7\ge2$ | 2 | 210 | Free supports, with and without the common-label reduction, 120 seconds each |
| $R_5=52$, $R_6=0$, $R_7\ge4$ | 4 | 208 or 210 | Seven-label or free supports, 60 seconds each |

Trading away rescued 5-cycles is another possibility. With 51 of them, $2R_6+R_7$ must reach 10 to win 15,052 placements. With 50, it must reach 16. These trades lay outside the six runs.

For the original derivations, see the Japanese research report[^file16], its numerical summary[^file17] and the Japanese independent audit[^file18].

## Reproduce the eight checks

The complete package already includes the Round 8 files. To reconstruct the earlier state instead, extract the Round 7 base and then the Round 8 update **from the same release** into the same parent directory. Merge the two `100-prisoners-one-failure` folders and allow the update to replace files. The update alone lacks the earlier code. The Japanese update note[^file19] records the original packaging plan. Its historical log references do not describe the files shipped in this release.

From the extracted project root, use Python 3.10 or later with assertions enabled. These commands require only the standard library. Choose an unused output folder so the saved records remain intact.

```powershell
python -X utf8 -B repro/check_integrity.py
python -X utf8 -B repro/run_round8_verification.py --output ../round8-recheck
```

Check for `ALL 8 ROUND 8 CHECKS PASSED` and compare `../round8-recheck/current_checks.json` with the saved summary[^file20]. Dates, Python version and elapsed times can vary. A date inside an older auditor can refer to the source audit on 12 October.

| Check | What to look for |
| --- | --- |
| Four construction certificates | 15,049 / 15,050 / 15,050 / 15,051 wins, zero lost CF wins |
| Symmetric and reference certificates | 15,048 / 15,050 / 15,051 wins, 63 source hashes and six saved `UNKNOWN` records checked |
| Local 6-cycle tables | 255,879 tables, maxima two and three |
| Partial stars | 279,936 assignments, 28 six-window patterns and one seven-window pattern |
| 7-cycle candidates | 936 total, 468 on one side with 7,638 witnesses |
| Compatibility graph | 60,481 conflicts, clique number 11 |
| Order-5 exact covers | 384 base and 6,048 further branches |
| Branch comparison | All 6,432 statuses agree |

The runner[^file21] makes a temporary copy of archived scripts that write results next to their source files. The earlier Round 7 suite of 13 checks is separate. The eight checks inspect the saved general search records without rerunning CP-SAT.

### Optional solver experiments

The original search program[^file22] uses OR-Tools 9.15.6755[^file23]. To repeat representative searches, work in a separate copy of `repro/round8/astra/` with that dependency installed. The commands use relative hint paths in place of historical absolute paths.

```powershell
python -X utf8 search_mixed.py --mode six --k7 2 --seconds 120 --workers 4 --hint search/six_calibration.rules.json --local-patterns local_coexistence/local_patterns.json --pair-compatibility local_coexistence/pair_compatibility.json --same-seven-set --out search/repeat_six.json
python -X utf8 search_mixed.py --mode seven --k7 4 --budget 210 --supports free --seconds 60 --workers 2 --hint search/seven_calibration.rules.json --out search/repeat_free210.json
```

Worker scheduling and time limits can change the search path and final status. Acceptance of a known table in a calibration run establishes feasibility for that model only.


[^file1]: `results/8ラウンド5・6・7巡回の共存条件と競合不等式/Claude/2/best15050_six_cycle_n8.json`

[^file2]: `results/8ラウンド5・6・7巡回の共存条件と競合不等式/Claude/2/best15051_three_stars_n8.json`

[^file3]: `results/8人囚人問題の混合長巡回救済/Astra/order5_symmetric_210rules_n8.json`

[^file4]: `results/8ラウンド5・6・7巡回の共存条件と競合不等式/Claude/2/round8_claude_2026-10-12.zip`

[^file5]: `verification/round8/claude_certificate_audit.json`

[^file6]: `repro/round8/codex/round8_independent_audit.txt`

[^file7]: `verification/round8/six_cycle_results.json`

[^file8]: `repro/round8/codex/round8_lemmas/six_cycle/six_cycle_proof_and_audit.txt`

[^file9]: `results/8ラウンド5・6・7巡回の共存条件と競合不等式/Claude/2/round8_claude_report_for_codex.md`

[^file10]: `verification/round8/partial_star_results.json`

[^file11]: `verification/round8/candidate_results.json`

[^file12]: `verification/round8/graph/audit_result.json`

[^file13]: `verification/round8/astra_certificate_audit.json`

[^file14]: `verification/round8/order5_branch_comparison.json`

[^file15]: `repro/round8/astra/search`

[^file16]: `results/8人囚人問題の混合長巡回救済/Astra/round8_research_report_ja.txt`

[^file17]: `results/8人囚人問題の混合長巡回救済/Astra/research_summary.json`

[^file18]: `repro/round8/codex/astra_independent_audit.txt`

[^file19]: `docs/round8-update.md`

[^file20]: `verification/round8/current_checks.json`

[^file21]: `repro/run_round8_verification.py`

[^file22]: `repro/round8/astra/search_mixed.py`

[^file23]: `repro/round8/astra/requirements.txt`
