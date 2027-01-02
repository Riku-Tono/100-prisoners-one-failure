# Rounds 6 and 7 — from 51 to 52 rescued cycles

[Overview](../README.md) · [Round index](../START_HERE.en.md) · [Complete ZIP](../zip/100-prisoners-one-failure_complete_v1.1.1.zip) · [SHA-256](../zip/SHA256SUMS.txt)

Use the extracted complete ZIP for all commands. Numbered notes give file paths inside that ZIP.

[English README](../README.md) · [Proof and explicit certificate](round7-verification.en.md) · [Verification guide](reproduction.md)

**Round 6** tried deviating from cycle following earlier in a prisoner's search. No tested change beat the starting score of 15,042 wins. **Round 7** reorganized the fourth-box rules while keeping the first three openings unchanged. This gave 15,048 wins and reached the exact upper bound of **52 rescued directed 5-cycles** in the class defined below. The bound leaves open how many additional placements can be won on longer cycles.

## What counts as a win

Eight prisoners each open at most four distinct boxes. A placement is one of the $8! = 40{,}320$ permutations of the eight labels. The group wins if at least seven prisoners see their own labels. In cycle following (CF), prisoner $i$ starts at box $i$ and next opens the box numbered by the label just seen. The group wins exactly on the 14,736 placements whose cycles all have length at most four. Call this set $W$.

A strategy **preserves CF wins** if it wins throughout $W$. If $L_i$ is the subset of $W$ on which prisoner $i$ fails under the new strategy, preservation is equivalent to $L_i \cap L_j = \varnothing$ for every pair of distinct prisoners. A single failure is allowed. Two failures on one placement lose the group win.

A rule specifies a prisoner, the ordered history of labels seen so far, and the next box. Here “mixed” means combining earlier and final-box deviations in a deterministic strategy. Each prisoner may jump at most once. An early jump overrides a later exception. After the jump the prisoner resumes CF, using the lowest-numbered unopened box if needed to avoid a repeat. Finding one's own label ends the search immediately.

## Round 6 — changing the second or third opening

### Scores of the saved strategies

The direct simulator[^file1] follows each prisoner's actual openings on every placement. The last two columns compare winning sets with the 204-rule Round 4 baseline[^file2]. All three saved strategies retain every placement in $W$.

| Strategy and rule table | Early rules | Fourth-box rules | Total wins | Newly won | Lost |
|---|---:|---:|---:|---:|---:|
| Round 4 baseline retained in Round 6[^file3] | 0 | 204 | 15,042 | 0 | 0 |
| Best saved strategy using an early jump[^file4] | 1 | 202 | 15,030 | 0 | 12 |
| Strategy rescuing a 6-cycle[^file5] | 0 | 205 | 15,038 | 2 | 6 |

| Maximum cycle length in a winning placement | Baseline[^file6] | Early jump[^file7] | 6-cycle rescue[^file8] |
|---|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 763 | 763 | 763 |
| 3 | 5,152 | 5,152 | 5,152 |
| 4 | 8,820 | 8,820 | 8,820 |
| 5 | 306 | 294 | 300 |
| 6 | 0 | 0 | 2 |
| 7 or 8 | 0 | 0 | 0 |

In the early-jump example, prisoner 2 opens box 1 after seeing $(3,4)$. Two fourth-box rules are removed. One sent prisoner 4 to box 8 after $(7,2,3)$, the other sent prisoner 6 to box 8 after $(2,3,4)$. The jump fired 720 times. It took priority over a baseline final-box rule 120 times, and the fallback to the lowest unopened box was used 120 times. All 12 losses relative to the baseline involved a 5-cycle.

### Search for compatible early jumps

The single-rule audit[^file9] tried all 2,016 candidate jumps on the second or third opening. Every one cost a win in $W$ when the baseline rules were held fixed. Deleting conflicting final-box rules restored preservation in the best repaired example, at a score of 15,030.

The broader search[^file10] also evaluated 4,725 safe starting strategies derived from the ordered and unordered anchor strategies and 3,567 safe two-prisoner combinations. It used a beam of width 48, depth 6 and a pool of 384 candidates, followed by two passes of local changes to final-box rules and a randomized search permitting temporary losses in score. With seed 20261012, it evaluated 212,672 states. Of 71,859 annealing proposals evaluated, 42,278 preserved $W$. The saved search record[^file3] gives the results by stage. The best overall score remained 15,042. This search did not exhaust joint changes to multiple prisoners' rules.

### A separate exhaustive search targeting one 6-cycle

For each of 3,360 directed 6-cycles, the targeted search[^file11] selected one prisoner to omit and chose an opening at which to intervene for each of the other five. The second, third and fourth openings were available. The search examined

$$
3{,}360 \times 6 \times 3^5 = 4{,}898{,}880
$$

combinations. It deleted conflicting baseline rules as required by the repair procedure. All 483,840 combinations passing the pairwise safety filter preserved $W$ after repair and rescued the target cycle. The recorded best scores[^file12] were 15,038, 15,008, 14,978 and 14,954 for zero, one, two and three early rules, respectively.

The best example targets $(2\,6\,3\,5\,7\,4)$ with prisoner 2 omitted. The remaining two labels admit $2!$ arrangements. Winning both gains two placements, but the lost 5-cycle costs $3!=6$ placements, giving $15{,}042+2-6=15{,}038$.

Local refinements[^file13] found 1,496 safe single early changes, 900 safe single final-box changes and 88,884 safe two-early-rule candidates from the top 80 single-early states. A separate test[^file14] examined 200 pairs or triples of jumps for prisoners 2, 3 and 5. Eleven preserved $W$, and four recovered at least one lost placement. Neither follow-up improved on 15,038. These checks concern the specified repair and refinement procedures.

## Round 7 — reorganizing the final-box rules

### Why 52 is the limit for this objective

Assume that every prisoner follows CF through the first three openings, makes exceptions only on the fourth, and that the group retains all wins in $W$. A change by prisoner $i$ after seeing $(a,b,c)$ risks an individual failure on the directed 4-cycle $(i\,a\,b\,c)$. Call this cycle the rule's **loss word**. Cyclic rotations describe the same word. The support is the set of its four labels.

Two distinct rules with the same loss word can make two prisoners fail together. Two loss words on complementary sets of four labels can also occur together. Conversely, these are the only ways two final-box exceptions can cost a group win in $W$. Thus the rules use distinct words and at most one support from each of the 35 complementary pairs. Each support has $3!=6$ words.

A rule targeting box $d$ correctly completes exactly one directed 5-cycle, $(d\,i\,a\,b\,c)$. At least four correct rules are needed for a rescue. Therefore the number $N_5$ of rescued directed 5-cycles satisfies

$$
4N_5 \leq \text{number of rules} \leq 35 \times 6 = 210,
\qquad N_5 \leq 52.
$$

The three primary certificates attain this bound with 208 rules each. The remaining three labels may be permuted arbitrarily. Each certificate thus gains $52 \times 3! = 312$ wins and direct simulation finds no wins on longer cycles. The exact total for each is $14{,}736 + 312 = 15{,}048$. Rules may also help cycles of other lengths, so this counting argument alone cannot bound the total by 15,048.

### Four verified rule tables

All four strategies below preserve $W$. The gains and losses compare each with the 51-cycle baseline. Each row has a net gain of six, and each gives up some of the baseline's additional wins.

| Construction | New wins | Lost wins | Simulation |
|---|---:|---:|---|
| Order-four symmetry on seven labels[^file15] | 312 | 306 | Record[^file16] |
| Unused words on separate supports[^file17] | 306 | 300 | Record[^file18] |
| Weighted majority[^file19] | 300 | 294 | Record[^file20] |
| Symmetric table with labels 1 and 8 exchanged[^file21] | 270 | 264 | Record[^file22] |

The relabeling gives exactly the same support family as Round 4. The extension test[^file23] kept that family and all 51 original cycles while allowing their omitted prisoners to change. Backtracking rejected every one of the 2,265 candidate additional cycle/skip pairs. Thus reaching 52 within this family required changing the collection of rescued cycles.

### Structure of the 52-cycle solutions

Write $F$ for the selected supports. A rescue uses four of the five directed words formed by deleting one label from a 5-cycle. The label whose deletion is skipped is $w$. Its successor is the omitted prisoner. Choose four correct rules per rescue even if an extra rule is available. These 52 blocks use 208 distinct words, leaving a set $Y$ of two words outside the blocks. An additional rule in a larger strategy may still use one of these two words.

- **Capacity.** All 35 support pairs must contribute because 34 supports provide only 204 words. Among the 35 selected supports, each contributes at least four words and at least 33 contribute six.
- **Local bounds.** For a five-label set $U$, let $f(U)$ count its four-label subsets in $F$. If $f(U)<4$ no rescue is possible. At four the missing subset forces the skipped label and at most six cycles fit, since each uses a word on every available support. At five the 30 available words permit at most seven cycles.
- **Incidence constraints.** For a label $x$, count blocks skipping it and words in $Y$ containing it. The two counts sum to a multiple of three. Indeed a block containing $x$ contributes three words containing $x$, plus one if it skips $x$. The available count is a multiple of six. For a pair of labels the analogous sum is even, counting blocks containing both and skipping either, plus words in $Y$ containing both.
- **Fixed anchor.** When every support contains one anchor, every rescue must skip that anchor. Each other label must occur in a multiple of three leftover words, impossible with just two leftover words of length four. The stronger Round 4 bound for this family is 49.

With $F$ fixed, each block is a four-element edge on the 210 available words. Selecting disjoint edges gives the packing. The [symmetric construction](round7-verification.en.md) takes every four-subset of labels 1 through 7. Its 13 representatives generate 52 blocks under $g=(1\,2\,3\,4)(5\,6)$. The two fixed words $(1\,2\,3\,4)$ and $(1\,4\,3\,2)$ must remain outside the blocks because their use would repeat them in another block of the same orbit. In the second construction the two leftover words have different supports. The weighted construction selects four-subsets whose total weight is at least eight for weights $(0,1,1,2,2,3,3,3)$. The certificate audit[^file24] lists the words and occupancy counts for all three.

### Further searches and the general bound

The local scan[^file25] kept each primary table fixed. For each leftover word, there were 17 options, including no rule or one of four prisoners paired with one of four outside targets. All $3 \times 17^2=867$ cases gave 15,048. The mixed search from 52[^file26] evaluated 212,963 states with seed 20261009. Its best score was also 15,048. The best saved early jump[^file27] scored 15,036 with zero CF losses, 12 losses against the symmetric table and no new wins. Neither experiment excludes improvements through different rule combinations.

For $2m$ prisoners and $m$ openings, the same CF-preserving final-box argument allows at most $A_m=\binom{2m}{m}(m-1)!/2=(2m-1)!/m!$ loss words. Each rescued directed $(m+1)$-cycle needs $m$ of them, giving $N_{m+1}\leq\lfloor A_m/m\rfloor$. A full $2m$-cycle cannot be rescued for $m\geq2$ because opposite starting positions give complementary loss supports, allowing at most $m$ correct rules when $2m-1$ are needed.

The remainder of $A_m$ modulo $m$ equals that of $(m-1)!$. It is $m-1$ for primes, two for $m=4$ and zero for other composite values. Divisibility alone does not prove attainment. At $m=5$ the manuscript reports a search reaching 572 cycles against an upper bound of 604. This larger search falls outside the eight-prisoner verification suite.

## Checking the records

From a fresh working copy of the extracted package, use Python 3.10 or newer with assertions enabled. Some checks regenerate local output files.

~~~sh
python -X utf8 repro/run_verification.py
~~~

The [13-task guide](reproduction.md) describes the checks. The suite simulates the three primary 52-cycle tables with two implementations, audits their certificates, tests selected earlier jumps and the 6-cycle example, and repeats the local scan and extension test. It does not rerun the heuristic searches or establish solver optimality. To check the additional relabeled table separately, run

~~~sh
python -X utf8 repro/verify_mixed_n8.py repro/best52_sameF_round4_n8.json --baseline repro/round4_baseline_n8.json --output relabel-check.json
~~~

Japanese sources include the Round 6 report[^file28], the Round 7 structural analysis[^file29] and the Round 7 independent audit[^file30].


[^file1]: `repro/verify_mixed_n8.py`

[^file2]: `repro/round4_baseline_n8.json`

[^file3]: `repro/best_mixed_n8.json`

[^file4]: `repro/best_explored_mixed_n8.json`

[^file5]: `repro/six_cycle_probe_strategy.json`

[^file6]: `repro/verification_mixed_n8.json`

[^file7]: `repro/verification_explored_mixed_n8.json`

[^file8]: `repro/verification_six_cycle_probe_n8.json`

[^file9]: `repro/audit_single_early_reproduced.txt`

[^file10]: `repro/mixed_search_n8.py`

[^file11]: `repro/probe_six_cycles_mixed.py`

[^file12]: `repro/six_cycle_mixed_probe_result.json`

[^file13]: `repro/refine_six_package_result.json`

[^file14]: `repro/rescue_lost_five_cycle_result.txt`

[^file15]: `repro/best52_costar_Z4_n8.json`

[^file16]: `repro/verification_round7_best52_costar_Z4_n8.json`

[^file17]: `repro/best52_costar_splitY_n8.json`

[^file18]: `repro/verification_round7_best52_costar_splitY_n8.json`

[^file19]: `repro/best52_threshold_n8.json`

[^file20]: `repro/verification_round7_best52_threshold_n8.json`

[^file21]: `repro/best52_sameF_round4_n8.json`

[^file22]: `repro/verification_round7_best52_sameF_round4_n8.json`

[^file23]: `repro/round7-original/round7_52/extend51_exact.py`

[^file24]: `repro/round7_certificate_audit.json`

[^file25]: `repro/round7_fill_two_unused_audit.json`

[^file26]: `repro/best_from52_n8.json`

[^file27]: `repro/verification_best_explored_from52_n8.json`

[^file28]: `repro/round6_mixed_search_report.md`

[^file29]: `results/7ラウンド8人52巡回の構造的解析/Claude/第7ラウンド：8人囚人問題・52巡回の構造解析.md`

[^file30]: `repro/round7_52_independent_audit.md`
