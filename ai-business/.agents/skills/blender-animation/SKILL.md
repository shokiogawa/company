---
name: blender-animation
description: Create original Blender animations from a brief, write new Python scenes, assemble shots, preview and verify MP4 output. 新規の3D動画制作、カット編集、縦横の動画出力に使う。
---

# 新作の作り方

1. 依頼から主役、変化、見せ場、尺、画角、音、最後の状態を決める。カット別に秒数とカメラ位置をメモする。既存作例の題材・配色・動きは引き継ぐ必要がない。
2. このフォルダで README.md を読み、doctor を実行。新しい識別子で new を実行し、生成された scenes 内のコードを作品専用に書き換える。別カットには別の識別子を使える。films の一つの JSON に再生順を記述する。共通コードに個別作品の分岐を入れない。
3. build(ctx) で形状・素材・照明・カメラを準備し、返す frame(t,u) で演技を制御。studio.py は任意。bpy で独自のメッシュ、リグ、シェーダー、カメラも作れる。地面への接触、重心、慣性、影を確認する。
4. validate → preview の順で実行。各カットの先頭・中間・末尾を見て、主役の見切れ、衝突、明暗、つながりを調整する。動きが速い箇所は低解像度の全尺でも確認する。
5. render → check 後に映像を目視し、変更した Python、JSON、必要素材、映像、確認結果を渡す。実行環境がなければコードとコマンドを渡し、未実行と明記する。

## 時間と再現性

- t はカット内秒数、u は先頭0から末尾1（1枚なら0）。ループは t/ctx.seconds を周期にすると終端が重複しない。カットをまたぐ秒数は ctx.start/ctx.fps+t。
- 任意の順番でフレームを呼べるよう絶対時刻から姿勢を算出する。初期配置は build 内の ctx.rng で固定。物理演算など前フレームに依存する処理は先にベイクする。
- ctx.scene は識別子。Blender のシーンは bpy.context.scene。ctx.params は辞書、ctx.assets は Path。ほかに width, height, fps, seconds, frames, seed, samples を参照できる。
- カット間は独立したハードカット。連続した演技や滑らかなカメラ移動は一つのシーンにまとめる。縦横の変更時はカメラも再調整する。
