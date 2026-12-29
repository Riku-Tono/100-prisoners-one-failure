# v1.1.0 の使い方

[研究概要（英語）](README.md) · [研究概要（日本語）](ja/README.md) · [完全版ZIP](zip/100-prisoners-one-failure_complete_v1.1.0.zip) · [SHA-256](zip/SHA256SUMS.txt)

v1.1.0 の検証コマンドは完全版ZIPを展開して実行します。日本語原資料を残し、各ラウンドの英語解説を加えました。

完全版だけを展開してください。第7ラウンド版や第8ラウンド差分を重ねる必要はありません。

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
