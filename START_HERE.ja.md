# 結果の読み方と検証手順

[日本語の研究概要](ja/README.md) · [English](START_HERE.en.md) · [ZIPのSHA-256](zip/SHA256SUMS.txt)

## 第9ラウンド〜9-5　10人・各5箱

[日本語の解説](docs/round9.ja.md) · [対称版588語](docs/round9/words_588.txt) · [非対称版588語](docs/round9/words_588_asymmetric.txt) · [10,687分岐の判定表](docs/round9/status.tsv)

両構成とも全3,628,800配置のうち1,300,032勝。共通アンカー方式での最大語数は588語以上600語以下です。位数8の対称性を持つ592語は未解決です。

[Round 9 ZIP](zip/100-prisoners-one-failure_round9_2026-12-30.zip)だけを展開し、`round9` フォルダーで次のコマンドを実行します。Python 3.10以上の標準ライブラリを使います。

~~~sh
python -X utf8 -B check.py
~~~

`FILE HASHES PASS` と `588 <= M <= 600` が表示されます。判定表は一時フォルダーで再生成し、全行を原本と照合します。全配置の再検証には[別途C++17を使います](docs/round9.ja.md#検証方法)。全探索や中断した探索の再開手順はZIPの `README.md` から参照できます。

## 第8ラウンドとその後の進展　2026年10月18日まで

[v1.1.1 完全版ZIP](zip/100-prisoners-one-failure_complete_v1.1.1.zip) はRound 9とは別の場所に展開します。第7ラウンド版や第8ラウンド差分を重ねる必要はありません。

[各ラウンドの成果と検証コマンドを英語で読む](START_HERE.en.md) · [日本語の研究概要を読む](ja/README.md)

日本語の原資料は従来どおり `results/` と `repro/` にあります。日本語の説明に出てくる旧版のファイル名、出力先、未収録の会話ログへの参照は、研究当時の記録として残しました。今回の配布内容は `SHA256SUMS.txt` で確認できます。

Python 3.10 以上で、展開先の `100-prisoners-one-failure` フォルダーから実行してください。検証には標準ライブラリを使います。最適化でアサーションを無効にする `-O` は使わないでください。

~~~sh
python -X utf8 -B repro/check_integrity.py
python -X utf8 -B repro/run_verification.py
python -X utf8 -B repro/run_round8_verification.py
python -X utf8 -B repro/run_post_round8_verification.py
python -X utf8 -B repro/check_integrity.py
~~~

最初と最後に `FILE HASHES PASS` と表示されます。今回の実行結果は `recheck/` に出力されます。同梱の `verification/` は研究当時の検証記録です。個別の研究コードは入力ファイルの近くに書き込む場合があるため、作業用コピーで実行してください。

## 修正版の変更点

v1.1.1では、完全版の日本語READMEと報告書のリンクを修正し、配布対象に含まれない会話ログの扱いを明記しました。PC固有のパスを整理し、各ZIPと同梱ファイルの照合情報を更新しました。第9ラウンドのZIPは従来と同じです。
