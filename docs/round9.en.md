# Round 9 — two ways to win 1,300,032 placements

[All rounds](../START_HERE.en.md) · [日本語](round9.ja.md) · [Round 9 ZIP](../zip/100-prisoners-one-failure_round9_2026-12-30.zip) · [SHA-256](../zip/SHA256SUMS.txt)

**Research through 30 December 2026.** Ten prisoners each open at most five boxes. At least nine must see their own number. Two strategies each win **1,300,032 of 3,628,800 placements** (35.825397%). Both keep every win of ordinary cycle following (CF) and add 14,112 wins.

Both strategies use 588 words with a common anchor. Write $M$ for the maximum code size in this family and $M_8$ for the maximum when a group of eight symbol permutations must preserve the code. The results through Round 9-5 give

$$
588\le M\le600,\qquad M_8\in\{584,592,600\}.
$$

Whether 600 words are possible remains open. The upper bound applies only to this fixed-anchor construction. The optimal winning probability over all ten-person strategies remains unknown.

## How a word adds 24 wins

Use labels 0 through 9 and fix 9 as the anchor. A word of five distinct symbols from 0 through 8 describes a directed 6-cycle starting at 9. For example, the first word in the [symmetric construction](round9/words_588.txt) is 01238. On the cycle $(9,0,1,2,3,8)$, prisoner 9 sees 0, 1, 2, 3 in the first four openings. Opening box 8 next reveals 9.

Everyone follows CF for the first four openings. Each selected cycle supplies five exceptions for the last opening. For each starting label, take that label and the next four labels on the cycle as the history. Open the box numbered by the sixth label if it differs from 9. Otherwise keep following CF, as for any unlisted history.

Deleting any one symbol from any selected word must give a distinct four-symbol sequence. This ensures that each directed 5-cycle through 9 can trigger at most one exception. On a CF win, only a prisoner on such a cycle can lose, so at least nine still succeed. On a selected 6-cycle, five of its members now succeed. The four remaining labels can be permuted in $4!=24$ ways. Two 6-cycles cannot coexist on ten labels, so these gains add.

| Strategy | Words | Added wins | Wins out of 10! | Win rate |
|---|---:|---:|---:|---:|
| Ordinary CF | 0 | 0 | 1,285,920 | 35.436508% |
| Theorem M | 336 | 8,064 | 1,293,984 | 35.658730% |
| Round 9-2 | 584 | 14,016 | 1,299,936 | 35.822751% |
| **Round 9-3, either construction** | **588** | **14,112** | **1,300,032** | **35.825397%** |

The saved [584-word checks](round9/checks_584.txt) and [588-word checks](round9/checks_588.txt) include direct simulation of all $10!$ placements for each construction, with zero lost CF wins.

## Round 9 — why the upper bound falls from 604 to 600

There are $9\cdot8\cdot7\cdot6=3{,}024$ possible deletion results. Each word covers five. At 604 words just four results would remain uncovered.

Each symbol occurs in 1,344 results, and a word containing it covers four of them. Its uncovered count must be a multiple of four. Thus all four uncovered results use the same four symbols. Each pair among them occurs in 504 results, and a word containing the pair covers three of them. Its uncovered count must be divisible by three, contradicting the count of four.

For each triple of symbols, the uncovered count must be even. For each pair, summing those counts over all triples containing the pair must give twice the pair's count. The [finite check](round9/round9_verify.py) uses these constraints to exclude 603, 602 and 601 words. At 600, the 24 permutations of one four-symbol set pass these necessary tests. Covering the other 3,000 results is a separate problem. See the [proof and enumeration](round9/round9_proof.ja.md).

## Rounds 9-2 and 9-3 — from 336 to 588

Round 9-2[^r1] generates 576 words from 24 seeds under 24 symbol permutations. Eight more words give a [584-word code](round9/words_584.txt). With those 576 words fixed, the 24 possible additions form eight triples of mutually conflicting words. Taking one per triple is optimal for that base.

Round 9-3[^r2] gives two 588-word codes. Each covers 2,940 distinct results and leaves 84 unused.

* The [symmetric code](round9/words_588.txt) admits 12 symbol permutations. **588 is optimal among codes invariant under an order-12 subgroup.** Above 588, the orbit sizes leave only 600 as a candidate. The [order-12 search](round9/sym12.ja.md) excludes it.
* The [asymmetric code](round9/words_588_asymmetric.txt) differs in 40 words. Of all $2\cdot9!$ relabelings with or without simultaneous reversal, only the identity preserves it.

## Round 9-4 — why 2,679 exact-cover problems remain

For $M_8$, the group acts on symbols alone. Round 9-4[^r3] shows that above 584 words, both words and deletion results occur in orbits of eight. Hence the next targets are 592 and 600. The six possible group types each fix a unique symbol, called 8. The common anchor is still 9.

At 592 words, 74 word orbits cover 370 of the 378 deletion orbits. The classification[^r4] leaves 9,018 possible sets of eight uncovered orbits up to relabeling and reversal. In 6,358 cases the gaps accommodate another entire word orbit. Any solution there extends to 600, and removing one orbit from any 600-word solution gives 592. This leaves **2,660 nonextendible cases at 592 plus 19 distinct cases at 600**.

All 21 types of additional symmetry combining reversal with a relabeling were excluded for 592. Using reversal to compare two candidates still makes sense even when neither candidate is itself symmetric under reversal.

## Round 9-5 — where can symbol 8 occur?

Let $a,b,c,d,e$ count word orbits with 8 in each of the five positions. Each position in a deletion result has 42 orbits containing 8 there. If $h_0,\ldots,h_3$ count the uncovered ones, counting the possible deletions gives

$$
4a+b=42-h_0,\quad 3b+2c=42-h_1,\quad
2c+3d=42-h_2,\quad d+4e=42-h_3.
$$

For each case, choosing the middle count $c$ determines the other four counts. Round 9-5[^r5] splits the 2,679 cases into 10,687 branches.

| Words with 8 in the middle | Branches | Excluded | Open |
|---|---:|---:|---:|
| 152, 160 or 168 | 690 | 690 | 0 |
| 144 | 1,960 | 239 | 1,721 |
| Below 144 | 8,037 | 21 | 8,016 |
| **Total** | **10,687** | **950** | **9,737** |

Thus **at most 144 words can have 8 in the middle** in any such 592-word code. This includes extendible cases because at 600 the equations give $c\in\{0,6,12,18\}$ and removing an orbit cannot increase $c$. The elementary abelian group gives the sharper bound of 120 words.

The [branch table](round9/status.tsv) still has at least one open branch for **every** original case. Reaching a search limit leaves a branch open. Two further inequivalent 584-word examples, [code 1](round9/words_584_alt1.txt) and [code 2](round9/words_584_alt2.txt), match the earlier score. Finding 592 words with order-8 symmetry remains open. Excluding them would settle $M_8=584$ while leaving $M$ open.

## Verification

Extract the [standalone Round 9 ZIP](../zip/100-prisoners-one-failure_round9_2026-12-30.zip). From its `round9` directory, run Python 3.10 or later with the standard library.

~~~sh
python -X utf8 -B check.py
~~~

The runner verifies hashes, repeats the finite upper-bound enumeration, checks both 588-word certificates and reconstructs the branch table from the archived search records. The 336-word output refers to the original Theorem M example. The [order-12 search record](round9/checks_sym12.txt) and the order-eight searches have separate replay instructions in the ZIP.

To replay the two game simulations without the archive, download [verify_game.cpp](round9/verify_game.cpp), [words_588.txt](round9/words_588.txt) and [words_588_asymmetric.txt](round9/words_588_asymmetric.txt) into one directory. The following commands use g++ and a POSIX shell.

~~~sh
g++ -O3 -std=c++17 verify_game.cpp -o verify_game
./verify_game words_588.txt
./verify_game words_588_asymmetric.txt
~~~

Both runs should report `placements=3628800 CF=1285920 modified=1300032 gained=14112 lost=0`. The numbered references below are paths inside the extracted `round9` directory.

[^r1]: `Round9_2/Round9_600.ja.md`

[^r2]: `Round9_3/Round9_3.ja.md`

[^r3]: `Round9_4/Round9_4.ja.md`

[^r4]: `Round9_4/leaves/README.ja.md`

[^r5]: `Round9_5/Round9_5.ja.md`
