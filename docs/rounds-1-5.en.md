# Rounds 1–5 and 5-1 · How to improve on cycle following

[Overview](../README.md) · [Round index](../START_HERE.en.md) · [Complete ZIP](../zip/100-prisoners-one-failure_complete_v1.1.0.zip) · [SHA-256](../zip/SHA256SUMS.txt)

Use the extracted complete ZIP for all commands. Numbered notes give file paths inside that ZIP.

The first improvement for 100 prisoners comes from changing a single box choice in a rare situation. Round 4 makes that improvement much larger by combining compatible changes. Round 5 explains a different mechanism in which prisoners can change course earlier.

These notes present the results in English. The numbered notes give the original file paths inside the complete ZIP. The historical folder numbers differ from the round numbers. In particular, the six-person strategies are in the first results folder, and the Round 3 collision analysis is in the second.

## The common experiment

A uniform permutation $\sigma$ puts number $\sigma(b)$ in box $b$. Each of $n=2m$ prisoners may open at most $m$ boxes. They can agree on a plan beforehand. Each subsequent choice depends only on the prisoner's own observations. Success requires seeing one's own number, and the group wins if at most one prisoner fails.

Under **cycle following** (CF), prisoner $i$ starts at box $i$ and follows each observed number to the next box. A cycle longer than $m$ causes every one of its members to fail. There can be at most one such cycle. For $k>m$, choosing its labels, cyclic order and remaining permutation gives $\binom{2m}{k}(k-1)!(2m-k)!=(2m)!/k$ placements. Thus the set $W$ of CF wins consists of the permutations with every cycle of length at most $m$, and

$$
P_{\rm CF}=1-\sum_{k=m+1}^{2m}\frac1k.
$$

On $W$ everyone succeeds under CF. That gives a new strategy room to risk **one** individual failure on each of those placements.

## Round 1 · Four prisoners and a construction for every even size

### Four prisoners

With two openings each, CF wins 10 of 24 placements. The following strategy wins **13 of 24**. Stop upon success in every row.

| Prisoner | First box | Second box after a miss |
| --- | --- | --- |
| 1 | 1 | 2 |
| 2 | 1 | 3 if the first number was 3, otherwise 2 |
| 3 | 3 | 4 |
| 4 | 1 | 4 if the first number was 3, otherwise 2 |

The Japanese upper-bound manuscript[^file1] divides strategies by first-box occupancy. Here is a separate, reproducible finite check of the optimum. It does not require the manuscript's intermediate lemmas.

Box names and prisoner names can be permuted independently, with number labels changed together with prisoner names. Thus the five representatives below cover all first-box assignments. A player who misses can always use an unopened second box without decreasing the group's chance of winning. For each of three possible first misses the player has three choices, hence $3^3$ decision tables per player. Each mask records the placements on which one player succeeds. Three or more players succeed exactly when one pair succeeds in full and at least one member of the other pair succeeds.

```python
from itertools import permutations, product

placements = list(permutations(range(1, 5)))

def masks(player, first):
    misses = [x for x in range(1, 5) if x != player]
    boxes = [x for x in range(1, 5) if x != first]
    for choices in product(boxes, repeat=3):
        second = dict(zip(misses, choices))
        yield sum(1 << k for k, p in enumerate(placements)
                  if p[first - 1] == player
                  or p[second[p[first - 1]] - 1] == player)

for first in [(1,1,1,1), (1,2,3,4), (1,1,2,2), (1,1,1,2), (1,1,2,3)]:
    tables = [masks(i, f) for i, f in enumerate(first, 1)]
    print(first, max((((a & b) & (c | d)) | ((c & d) & (a | b))).bit_count()
                     for a, b, c, d in product(*tables)))
```

The maxima in this order are **8, 11, 12, 13, 13**. The manuscript's bound of 12 for the all-distinct case allows the observed maximum of 11. Fixing any random choices gives a deterministic strategy, so randomization cannot exceed the largest of these values. This calculation applies only to four prisoners.

### One prescribed directed cycle

Fix a directed $(m+1)$-cycle $C$ for $m\ge2$. Members follow CF for the first $m-1$ openings. If all $m-1$ observed arrows agree with the prescribed cycle, the prisoner opens the box of their **predecessor** on $C$ last. Everyone else follows CF. The predecessor is still unopened.

A prisoner can lose a previous success only on the directed $m$-cycle obtained by deleting that predecessor from $C$. These loss cycles are distinct and intersect, so no two can occur together. Conversely, a gain requires both the $m-1$ prescribed arrows from the prisoner's starting point and the incoming arrow from the predecessor. That specifies all but one arrow of $C$. Two distinct gains force the full cycle, since the missing arrows differ. Any new group win requires at least $m$ gains. On $C$ itself all its members succeed, and the remaining $m-1$ prisoners succeed by CF.

The additional wins are therefore exactly the $(m-1)!$ placements containing $C$. For 100 prisoners the improvement is $49!/100!$, about $6.52\times10^{-96}$. This establishes strict improvement for every $m\ge2$. Original proof in Japanese[^file2]

## Round 2 · Six prisoners

With three openings each and five successes required, CF wins $720-180-144-120=276$ placements. The three subtractions correspond to cycles of lengths 4, 5 and 6.

| Strategy | Wins out of 720 | Added wins | CF wins lost |
| --- | ---: | ---: | ---: |
| Initial adaptive table[^file3] | 285 | 9 | 0 |
| Six prescribed 4-cycles[^file4] | 288 | 12 | 0 |
| Adaptive 294 table[^file5] | 294 | 18 | 0 |

The middle strategy uses three final-box changes per 4-cycle. Each cycle accounts for two placements because the other two numbers can be fixed or swapped. The last strategy changes the second opening as well. Round 5 explains how it wins six more placements than the middle strategy. **The optimum over all six-person strategies remains open.**

## Round 3 · When individually safe changes collide

On a CF win, a **loss** is a prisoner changing from success to failure. For a deterministic strategy that uses the available openings on a miss, a witness for a loss consists of the prisoner's original cycle and the box-to-number arrows observed in the first $m-1$ openings under the new strategy. The cycle fixes the location of the desired number. The observations fix the last box choice. Every permutation containing this witness gives the same loss.

A collection of arrows extends to a CF win exactly when it is a partial injection and every directed cycle and every maximal path has at most $m$ vertices. Close each path into a cycle and fix the unmentioned vertices. Consequently a strategy preserves all CF wins exactly when **no two loss witnesses for different prisoners can be combined** into such a collection.

For a change confined to the last box, the alternative must be unopened and different from the ordinary CF choice. The loss witness then reduces to the $m$-cycle formed by closing the observed path. Two different prisoners can lose together if their loss cycles are identical or disjoint. Distinct intersecting cycles cannot both occur in a permutation. Rules for a single prisoner also need compatible targets for each reachable history.

### A six-person counterexample

Overwrite matching entries in the 294 table with nine of the 288 table's rules, specifically the three rescue groups numbered 3, 4 and 5 in the source. Each table separately retains all 276 CF wins. Their combination loses **46** of those wins and wins **254** placements overall. Of the losses, 42 follow from a shared directed cycle with two different losers. Four depend on an additional observation outside the cycle.

For example, on $(2\,4\,5)$ prisoner 5 incurs a loss under an added rule. Prisoner 4 loses as well when box 1 contains 3 or 6. When box 1 contains 1, prisoner 4 instead succeeds by opening box 2. Counting the cycle alone would predict six lost placements here, whereas the actual count is four. The audit found losses ranging from 10 to 54 among all $\binom{18}{9}=48{,}620$ nine-rule selections. Adding all 18 rules lost 64 CF wins and yielded 236 wins in total.

Collision analysis in Japanese[^file6] · Finite check[^file7]

### An upper bound with a limited objective

For CF-preserving final-box changes, complementary $m$-sets cannot both support loss cycles. At most $\tfrac12\binom{2m}{m}(m-1)!$ directed loss cycles are available. Each rescued $(m+1)$-cycle needs at least $m$ correct exceptions, and each exception determines only one such cycle. Multiplying by $(m-1)!$ remaining permutations per rescued cycle gives a probability gain of at most $1/(2m^3)$ **from cycles of length $m+1$**.

For six prisoners, at most $\lfloor20/3\rfloor=6$ directed 4-cycles can be rescued this way. The 288 construction attains that objective. A 20-rule example[^file8] also rescues two 5-cycles, for $276+6\cdot2+2=290$ wins. This illustrates why the bound on 4-cycles alone cannot settle the total.

## Round 4 · Packing compatible cycles

### A single longer cycle and its limit

The fixed-cycle rule extends to one directed cycle of length $m+1\le L\le 2m-1$. The loss cycles use windows of $m$ consecutive vertices. They intersect since $L<2m$. If a prescribed arrow is missing, at most $L-m\le m-1$ members can gain because each gain needs a window of $m$ correct arrows. Thus the only new wins are the $(2m-L)!$ placements containing that cycle. At $L=2m$ opposite windows are disjoint and can close into two simultaneous losses. Construction and finite examples[^file9]

### Many cycles with one fixed anchor

Write each chosen cycle as $(a,p_1,\ldots,p_m)$ with the same anchor $a$. Omit the exception for $p_1$, and equip the other $m$ members with the predecessor rule. Deleting a non-anchor from the cycle gives a loss cycle for its successor. All loss cycles contain $a$. They must be distinct because a repeated deletion would either assign two losers to one cycle or require two targets for the same history. The resulting condition on the words $p_1\cdots p_m$ is that **all single-symbol deletions give distinct words**.

A rescued long cycle must have at least $L-1$ successful members, yet at most $m$ of its length-$m$ windows can contain $a$. Thus only $L=m+1$ can contribute. Each successful predecessor rule on such a cycle uniquely determines the cycle. For a valid family of $N$ words this gives exactly $N(m-1)!$ new wins.

A first design took one ordering per label set and required distinct sets to intersect in at most $m-1$ labels counting the anchor. A greedy choice guarantees a gain of at least $1/(2m\cdot m!\,[1+m(m-1)])$. The key improvement is to allow several orders on the same set. A fixed set admits at most $(m-1)!$ words because there are $m!$ possible deletions and each word uses $m$ of them. The next construction attains this per-set bound by taking the largest class on that set.

### Theorem M

Use labels $0,\ldots,2m-2$ for the non-anchors. Partition the words according to

$$
\left(\sum_{t=1}^m p_t\bmod(2m-1),\quad
\sum_{t=1}^{m-1} t\,[p_t>p_{t+1}]\bmod m\right).
$$

A deletion and the first residue determine the missing symbol. Deleting one symbol deletes one bit from the descent sequence $b_t=[p_t>p_{t+1}]$, since the comparison across the gap agrees with one of the removed adjacent comparisons. The second residue restores the entire descent sequence. Indeed, if the shorter sequence has $w$ ones, the change in the weighted sum upon insertion is either the number of ones to the right of an inserted zero, or $w+1$ plus the number of zeros to the left of an inserted one. These ranges are disjoint and lie between 0 and $m-1$, so the residue determines the restored bit sequence. Two distinct positions for the missing symbol could yield identical comparisons only if that symbol and the intervening entries formed a strictly monotone loop, which is impossible.

Each class therefore satisfies the deletion condition. Dividing the $(2m-1)!/(m-1)!$ words among $m(2m-1)$ classes gives at least $(2m-2)!/m!$ words in a largest class. The guaranteed gain is

$$
\Delta P\ge\frac{1}{2m^2(2m-1)}.
$$

For 100 prisoners this is **at least $1/495000$ above CF**, giving a winning probability of at least approximately $0.311829840892$. This follows from the construction for general $m$. The Japanese proof audit[^file10] also records finite checks of 284/720, 14,916/40,320 and 1,293,984/3,628,800 for six, eight and ten prisoners.

### What the finite packings establish

| Prisoners | Restriction | Rescued $(m+1)$-cycles | Wins |
| ---: | --- | ---: | ---: |
| 6 | Anchor 6, only words 123 and 321 | 2 | 280 |
| 6 | Keep both of those words and extend | 4 at most, attained | 284 |
| 6 | Any fixed-anchor packing | 6 at most, attained | 288 |
| 8 | One order on each of seven selected sets | 7 | 14,778 |
| 8 | Six orders on each of the same seven sets | 42 | 14,988 |
| 8 | Any fixed-anchor packing | 49 at most, attained | 15,030 |
| 8 | Omitted prisoner can vary by cycle | 51 exhibited in Round 4 | 15,042 |

For six prisoners the two fixed words consume all ordered pairs from $\{1,2,3\}$. Each further word must use 45 or 54, so at most two more fit. Without that constraint there are 20 ordered pairs and three are consumed per word. The six words 125, 213, 324, 351, 452 and 543 attain the resulting bound.

For eight prisoners, each ordered pair occurs as a subsequence in 15 possible three-letter deletions. A chosen four-letter word containing the pair consumes two such deletions, so at most seven selected words contain the pair. There are 42 ordered pairs and six pairs per word, hence $6N\le42\cdot7$ and $N\le49$. The 49-word certificate[^file11] attains it.

Allowing different omissions removes that restriction. On a single five-person support this permits seven cycles instead of six. The 51-cycle solution[^file12] uses 204 rules. Round 7 later attains 52 for this objective. In a different example, two opposite 6-cycles[^file13] add four placements to CF's 14,736. These examples answer different questions about cycle length and permitted rules.

Detailed Japanese report[^file14] · Saved verification transcript[^file15]

## Round 5 · Why the 294 strategy works

Only prisoners 1, 4 and 5 change course. On seeing 4, 5 and 1 respectively in their own boxes, they open boxes 5, 1 and 4 respectively. Additional last-box choices complete the strategy. The 720 placement records[^file16] give the following breakdown.

| Outcome | Placements |
| --- | ---: |
| Both strategies win, all six still succeed | 114 |
| Both strategies win, one person now fails | 162 |
| CF alone wins | 0 |
| The new strategy alone wins | 18 |
| Both lose | 426 |

The 18 new wins contain one of $(1\,x\,4\,5)$, $(1\,4\,x\,5)$ or $(1\,4\,5\,x)$ with $x\in\{2,3,6\}$. These are exactly the insertions of one outsider into the directed triangle $(1\,4\,5)$. On each insertion, two anchors jump on their second opening and the third makes a last-box correction. For example, on $(1\,2\,4\,5)(3)(6)$ the three anchors open the sequences $(1,2,5)$, $(4,1,2)$ and $(5,4)$ respectively. Only prisoner 2 fails. Original rule table and analysis[^file17]

### Ordered anchors for any $m\ge3$

Choose $m$ anchors with directed order $T=(a_0,\ldots,a_{m-1})$. For $a_i$, write $p(a_i)=a_{i-1}$ with indices taken modulo $m$. Non-anchors use CF. Each anchor follows CF until one of two possible triggers.

1. If the first $m-2$ observed numbers are the next $m-2$ anchors in order, open the predecessor's box next.
2. Otherwise, if the first $m-1$ observations are that sequence with one outsider inserted before its last anchor or earlier, open the predecessor's box last.

After a jump, follow the observed numbers again. Use an unopened box if a repeat would occur. Stop upon success or after $m$ openings. The early jump therefore uses opening $m-1$, which is the second opening only for $m=3$.

Write $R_T$ for the placements that contain $T$ with one outsider inserted on one edge. The ordered strategy wins exactly $W\sqcup R_T$. Its six-person version and the original 294 table give the same group outcomes. Individual successes and paths can differ. For example, the audit found that removing the extra last-box entry $(1;5,4)\mapsto2$ changed individual outcomes in 12 cases without changing any group outcome.

Ordered theorem[^file18] · Independent audit[^file19]

## Round 5-1 · The same wins without testing observation order

Retain the same directed anchor cycle $T$ and its predecessor function. Remove the order requirement from the trigger. Anchor $a$ jumps once to box $p(a)$ as soon as all other anchors except $p(a)$ and $a$ have appeared, provided neither of these two numbers has appeared and an opening remains. The rule after the jump is unchanged.

**Preserving previous wins.** Both versions require $m-2$ particular anchors to have been observed. If $a$ loses a previous success, its original cycle contains all anchors except $p(a)$ and excludes $p(a)$. Indeed, if the predecessor were present, the cycle of length at most $m$ would consist of the anchors alone, and the jump would find $a$. Two losses would force the two cycles to share at least $m-2\ge1$ anchors. They would be the same cycle and contain every anchor, a contradiction.

**Rescuing an insertion.** On a cycle in $R_T$, an outsider appearing before the required anchors have all been observed delays the jump until the last opening. The predecessor's box then contains $a$. Otherwise the anchor jumps one opening earlier and either sees $a$ immediately or follows the outsider for one more step. Every anchor succeeds, and the outsider alone fails.

**Excluding other new wins.** On any long cycle every non-anchor fails. Winning requires exactly $m+1$ members on that cycle, including all $m$ anchors. Each anchor must jump, which requires its prescribed predecessor to be the last of the other anchors encountered along the cycle. This condition for every anchor forces order $T$. For a different order, some anchors may still jump, but they cannot all succeed.

Both rules therefore give exactly

$$
W\sqcup R_T,\qquad |R_T|=m\cdot m\cdot(m-1)!=m\,m!,
$$

by choosing an edge, an outsider and the remaining permutation. The resulting win counts for six, eight and ten prisoners are 294, 14,832 and 1,286,520 respectively. The historical set-based verification enumerated the first two cases. The third count here follows from the theorem. The original set-based proof[^file20] gives the precise assumptions. The literature review[^file21] leaves the novelty of the construction open.


[^file1]: `results/1巡回追跡法を厳密に超える戦略/Claude版/4人囚人問題_上界13-24の証明.docx`

[^file2]: `results/1巡回追跡法を厳密に超える戦略/Claude版/巡回追跡を超える戦略_整形済み.md`

[^file3]: `results/1巡回追跡法を厳密に超える戦略/Perplexity版/n=6, m=3 「5人以上成功」戦略の検算スクリプト.py`

[^file4]: `results/1巡回追跡法を厳密に超える戦略/Perplexity版/n=6, m=3 長さ4巡回の救済戦略の検算スクリプト-Peplexity.py`

[^file5]: `results/1巡回追跡法を厳密に超える戦略/Claude版/verify_294.py`

[^file6]: `results/2例外ルール/Claude/例外ルールの損失衝突と安全な合成条件_整形・監査版.md`

[^file7]: `results/2例外ルール/Claude/collision_check.py`

[^file8]: `repro/round4/round4_cycle_packing/out/ilp_m3_full_capNone.json`

[^file9]: `results/4ラウンド同じ番号集合で異なる巡回順も安全に詰め込めるか/Codex/衝突しない例外の配置_第1結果.md`

[^file10]: `results/4ラウンド同じ番号集合で異なる巡回順も安全に詰め込めるか/Cluade/安全な巡回詰め込み構成の証明監査.txt`

[^file11]: `repro/round4/round4_cycle_packing/out/anchor_m4.json`

[^file12]: `repro/round4/round4_cycle_packing/out/ilp_m4_rescue_capNone.json`

[^file13]: `repro/round4/round4_cycle_packing/out/n8_two_six_cycles.json`

[^file14]: `results/4ラウンド同じ番号集合で異なる巡回順も安全に詰め込めるか/Perplexity/第4ラウンド：同一集合上の巡回詰め込みと削除語の衝突.md`

[^file15]: `repro/round4/round4_cycle_packing/out/verification_transcript.txt`

[^file16]: `results/5ラウンド6人294戦略のコードを解析/Codex/analysis_294_all720.csv`

[^file17]: `results/5ラウンド6人294戦略のコードを解析/Codex/analysis_294.md`

[^file18]: `results/5ラウンド6人294戦略のコードを解析/Claude/S_T定理：294戦略の一般化（n=2m, m≥3）.md`

[^file19]: `results/5ラウンド6人294戦略のコードを解析/Codex/audit_ST_294.md`

[^file20]: `results/5-1順序を問わない錨戦略/Codex/S_T_set_proof_2026_10_09.md`

[^file21]: `results/5ラウンド6人294戦略のコードを解析/Perplexity/S_T 定理の文献上の位置づけ.md`
