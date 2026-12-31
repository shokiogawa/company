---
name: blender-summer-rail
description: Recreate or adapt a 10-second Japanese summer railway animation using Blender Python and FFmpeg. Use for rural sunsets, rice fields, and local train shots. 夏の田園風景、ローカル線、夕景をコードだけで再制作する。
---

# 夏の帰り道

このフォルダ単体で使用できる。別のLLMにはフォルダ全体を渡し、最初にこの文書を読ませる。専用のAIサービス、APIキー、素材の追加取得は不要。映像は固定カメラ用。立体の車体や稲と、正面向きの樹木・遠景、合成する空と鳥を組み合わせる。

## 実行

Linux、Blender 4.3.2（Cycles CPU）、Python 3.12、FFmpeg と ffprobe が必要。Blender は blender コマンドで起動する。通常のPython環境に bpy は不要。出力先に空の専用ディレクトリを使う。既存の同名出力は上書きされる。

この文書と同じディレクトリで実行する。

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python run.py preview --out take01
python run.py film --out take01
python run.py check --out take01
```

1. preview で中央の121フレーム目を描き、take01/Evening.png を開く。地平線、電柱の貫通、窓や稲の色を確認する。
2. film で全240フレームを描く。同一設定なら既存PNGを再利用できる。ファイル破損時は当該フレームだけを退避して再試行する。シーンやサンプル数を変えた場合は別の出力先にする。
3. 完成は take01/Evening.mp4。check は解像度、尺、音声チャンネル、全編デコードを検証する。冒頭・中央・末尾のほか、列車が電柱の後ろを通過する瞬間も確認する。
4. 空、音、合成だけを変える場合、空を変更したら film を再実行する。音や合成だけなら python run.py finish --out take01 で再合成できる。SNSへの投稿は別指示がある場合のみ行う。

## 変更箇所

- scripts/valley.py — Blender内で実行。カメラは +Y、上は +Z。lane があぜ道、train の2つのキーが通過方向、dance が稲の風。色は頂点属性 paint。CPU版ではデノイズを無効化。標準は3サンプル。ちらつきを軽減したい場合は preview と film の両方に --samples 12 を指定。負荷上限は --threads 4 などで調整。
- scripts/sky.py — NumPy と SciPy で入道雲と夕空を描く。雲形は乱数シード107で固定。太陽を動かすときは finish.py の R の中心も合わせる。
- scripts/finish.py — 雲、鳥、逆光を合成し、H.264 とAACで書き出す。空の雲は横に流す。カメラを大きく回り込ませる変更には、背景や木の立体化が必要。
- scripts/sound.py — セミ、風、車輪の音を48kHzで合成。列車が逆方向なら pan を反転し、中央通過時刻と音量のピークもそろえる。
- 尺を変える場合は run.py の検証条件、valley.py のキーとフレーム範囲、finish.py のループとFPS、sound.py の長さとフェードを一緒に変更する。初版はループ専用ではない。

## 別のLLMへの依頼例

このフォルダのSKILL.mdを読んで、元のファイルを保ったまま別コピーで夕暮れを朝焼けに変更してください。電車は左から右へ、走行音の定位も合わせてください。まず中央の静止画を確認し、崩れがなければ10秒を書き出してcheckを実行してください。実行できなければ未検証箇所を報告してください。
