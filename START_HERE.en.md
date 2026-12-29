# Read and verify the results · v1.1.0

[Overview](README.md) · [日本語](START_HERE.ja.md) · [Complete ZIP](zip/100-prisoners-one-failure_complete_v1.1.0.zip) · [SHA-256](zip/SHA256SUMS.txt)

**Download the [complete package](zip/100-prisoners-one-failure_complete_v1.1.0.zip) for normal use.** Extract it once. It includes the earlier results, the October 18 follow-up and the original Japanese research files. Numbered notes identify files in that ZIP.

To reproduce the earlier Round 8 snapshot, start in a separate folder and extract the [Round 7 base](zip/100-prisoners-one-failure_round7_v1.1.0.zip). Then merge the [Round 8 update](zip/100-prisoners-one-failure_round8_update_v1.1.0.zip) over it. Both must come from v1.1.0.

## English results

Start with the [research overview](README.md) or choose a question below. CF means ordinary cycle following. Scores count placements won under the one-failure rule.

| Round | Question and result |
|---|---|
| [1](docs/rounds-1-5.en.md#round-1--four-prisoners-and-a-construction-for-every-even-size) | Can a strategy beat CF? Four prisoners can win 13 of 24 placements. A fixed directed cycle gives a strict improvement for every even size starting at four. |
| [2](docs/rounds-1-5.en.md#round-2--six-prisoners) | For six prisoners, the saved strategies reach 285, 288 and 294 wins out of 720. |
| [3](docs/rounds-1-5.en.md#round-3--when-individually-safe-changes-collide) | Which exceptions can coexist? A direct combination loses 46 previous wins. The loss criterion explains why. |
| [4](docs/rounds-1-5.en.md#round-4--packing-compatible-cycles) | A packing construction gives a gain of at least $1/495000$ for 100 prisoners. For eight prisoners, a fixed anchor allows 49 rescued 5-cycles. Varying the omission permits 51. |
| [5](docs/rounds-1-5.en.md#round-5--why-the-294-strategy-works) and [5-1](docs/rounds-1-5.en.md#round-5-1--the-same-wins-without-testing-observation-order) | Ordered and set-based anchor strategies yield the same group wins, including 294 of 720 for six prisoners. |
| [6](docs/rounds-6-7.en.md#round-6--changing-the-second-or-third-opening) | Earlier jumps and longer cycles change the winning set. The tested changes did not beat 15,042 wins for eight prisoners. |
| [7](docs/rounds-6-7.en.md#round-7--reorganizing-the-final-box-rules) | Three constructions reach 15,048 wins. The [proof](docs/round7-verification.en.md) establishes a maximum of 52 rescued 5-cycles under the stated final-box restrictions. |
| [8](docs/round8-update.en.md) | Keeping 52 rescued 5-cycles and adding three 7-cycles raises the score to 15,051 of 40,320. |
| [After 8](docs/post-round8-results.en.md) | A different construction ties 15,051. Some restricted branches have been excluded. The [general bounds](docs/post-round8-general-laws.en.md) explain what extends to 100 prisoners. |

A construction proves that its score can be reached. Optimal total scores for six, eight and 100 prisoners remain open.

## Run the checks

Use Python 3.10 or newer with assertions enabled. Open a terminal in the extracted `100-prisoners-one-failure` directory. On Windows, choose a short extraction path. These commands use the standard library.

~~~sh
python -X utf8 -B repro/check_integrity.py
python -X utf8 -B repro/run_verification.py
python -X utf8 -B repro/run_round8_verification.py
python -X utf8 -B repro/run_post_round8_verification.py
python -X utf8 -B repro/check_integrity.py
~~~

Expect `FILE HASHES PASS` on both integrity checks. The [Round 7 suite](docs/reproduction.md) runs 13 tasks. The [Round 8 suite](docs/round8-update.en.md) runs eight.

The [post-Round 8 suite](docs/post-round8-reproduction.md) checks five tables and a series of finite arguments. For the extended run including all 913 pair representatives, add `--extended`. On Windows with PowerShell and C# available, also add `--orientation` to repeat the support screen and orbit partition.

~~~sh
python -X utf8 -B repro/run_post_round8_verification.py --extended --orientation
~~~

These commands do not rerun the optional solver searches. An incomplete search marked `UNKNOWN` cannot establish impossibility.

## What the checksums cover

The supplied SHA-256 list[^file1] covers every distributed file in this installation except the list itself. The main verification commands write fresh output under `recheck/`. The distributed results in `verification/` remain unchanged. Use a scratch copy for individual research scripts, some of which write next to their inputs.

The [Japanese README](ja/README.md) and original research materials remain in Japanese. Older notes can refer to earlier filenames, output locations, or conversation logs. No separate `log/` collection is included. Use this guide and the current top-level checksum file for v1.1.0. Files under `docs/history/` document earlier distributions.


[^file1]: `SHA256SUMS.txt`
