# Blender Animation Kit

別のLLMに渡す場合はフォルダ一式を共有し、以下の依頼文の作品部分を取り替えてください。特定のAIサービスやAPIキーは不要です。

> SKILL.md と README.md を読み、独立した新作を作ってください。今回は「夜の机で紙飛行機が飛び立ち、窓を抜けて星空へ」。縦9:16、8秒、無音。カット割りを決め、新規シーンを実装し、プレビュー確認後にMP4と編集用コードを返してください。既存作品は上書きしないでください。

## 実行

Python 3.10以上と Blender（4.3.2 CPU Cycles で検証）、FFmpeg（libx264、AAC）、ffprobe を PATH に設定。Python追加パッケージは不要。シーンは実行可能なPythonなので、提供元と内容を確認して実行してください。

```sh
python animate.py doctor
python -m unittest test_kit
python animate.py new paper_plane
# scenes/paper_plane.py と films/paper_plane.json を編集
python animate.py validate films/paper_plane.json
python animate.py preview films/paper_plane.json --out output/paper_plane
python animate.py render films/paper_plane.json --out output/paper_plane
python animate.py check films/paper_plane.json --out output/paper_plane
```

作例の試運転は python animate.py render films/showcase.json --out output/demo を実行。出力先は作品ごとに分けます。同じ出力先では film.mp4 と receipt.json が更新されます。

## 設定と拡張

- films/showcase.json を構文例にします。width, height は16〜8192の偶数、fps は1〜120の整数、samples は正整数、seed は0以上の整数。shots は再生順。seconds × fps は整数。scene は拡張子なしのモジュール名。params に色・速さなど自作の入力を定義します。
- 例として同じ scene を2回指定し、params だけ変えると同じモデルで別の演技を作れます。新しい造形には scenes/template.py の build 全体を交換してください。
- 音を入れる場合は assets/ に素材を置き、JSON最上位に "audio": "music.wav" を追加。全編に1トラック。短い音は無音補完、長い音は映像尺で終了します。
- studio.py は造形と撮影の補助、render.py は各カットの Blender 処理、animate.py は検証・連番管理・エンコードを担当。preview と render は --threads で並列数を指定できます。
- 中断後は同じコマンドで再開。設定・使用シーン・共通コード・assets・Blenderバージョンを基に連番を再利用します。独自の外部モジュール変更時やキャッシュ破損時は --force を追加。完成後は cache を削除可能です。
- check は形式・尺・フレーム数・音声の有無・デコードを検証します。内容の良し悪しは映像で確認してください。作例は速度優先の低サンプルです。本番では samples を上げてノイズと処理時間を比較してください。
