# Money Grow（money_grow）

確認日 2026年12月11日 JST

## プロダクトコンセプト

**資産を手入力するたびに、数字の変化を庭の木で感じられる資産記録アプリ。**

「貯蓄で木を育てる」というコンセプトを、評価額・元本の記録と庭の体験に結び付けている。資産を記録した後は、ホームで木と現在の評価額・損益を眺め、必要なときはグラフで変化を振り返る。日々の家計明細の管理や投資銘柄の分析より、資産形成の経過を自分で残し、定期的に見返す体験に軸を置く。 [プロジェクト定義](https://github.com/shokiogawa/money_grow/blob/main/pubspec.yaml)・[画面構成](https://github.com/shokiogawa/money_grow/blob/main/lib/app_shell.dart)

## 想定ユーザー

ユーザー像は機能から整理した仮説。対象者の属性や需要を検証した資料は未確認。

| 想定ユーザー | 利用場面 | 得られること |
| --- | --- | --- |
| 資産形成を始めた人 | 積立の残高を月末などにまとめて記録する | 元本と評価額を分け、増減を見ながら続けた期間を振り返れる |
| 表計算や口座アプリを見比べている人 | 全体額を自分で計算した後、集計結果だけ残したい | 入力日と円建ての合計額を自分の記録にまとめられる |
| 数字だけの記録に飽きやすい人 | 前回の記録からの変化を短時間で確かめたい | 木や庭の表現から記録を開くきっかけが得られる |

## 体験と実装

1. **資産を記録する** — 日付、評価額、元本を入力する画面があり、入力時に運用益の差額を表示する。評価額と元本は円建ての0以上の整数。 [資産記録画面](https://github.com/shokiogawa/money_grow/blob/main/lib/features/assets/presentation/asset_entry_page.dart)
2. **庭を開く** — ホームに評価額・元本との差額・木を表示する。元本が正の場合は割合も表示する。緑樹、桜、紅葉から木を選べ、庭には動物のアニメーションを追加したコミットがある。 [ホームとナビゲーション](https://github.com/shokiogawa/money_grow/blob/main/lib/app_shell.dart)・[木の選択](https://github.com/shokiogawa/money_grow/blob/main/lib/features/garden/presentation/tree_selection_page.dart)・[庭のアニメーション](https://github.com/shokiogawa/money_grow/commit/8deeaf7bdb3a3a2c8a04fc26deb5e4c3622e1494)
3. **推移を振り返る** — 資産推移画面で期間を切り替え、直近1・3・6・12か月または全期間を表示する。表示する差額・割合は記録された評価額と元本に基づく。 [画面構成と期間フィルター](https://github.com/shokiogawa/money_grow/blob/main/lib/app_shell.dart)

## リリース・収益・計測

- AndroidはreleaseモードのAPKを開発用署名で作り、mainのビルドをGitHub Releasesのプレリリースへ添付するCI設定を確認。iOS側はCIで未署名ビルドを作る構成。配布成功、実機テスト結果、ストア本番公開は未確認。 [CI定義](https://github.com/shokiogawa/money_grow/blob/main/.github/workflows/ci.yml)
- 価格、課金方式、売上、利用者数は未確認。KPI候補は初回記録完了率、2回目の記録率、翌月の記録継続率。庭の表現が記録の継続につながるかは検証する。
- **担当**　Money Grow専任ディレクターが判断を調整し、開発担当AIが画面・記録・配布を、マーケティング担当AIが対象者と集客仮説を、デザイナーAIが庭と画面の体験を確認する。
- **作業先**　[GitHub money_grow](https://github.com/shokiogawa/money_grow)。ローカル作業場所は未確認。初回の優先確認は、実機で資産入力から保存、再起動後の表示、推移の表示まで通ること。

## プロジェクト内の管理

- [タスク](tasks/README.md)
- [作業領域](workspace/README.md)
- [レポート](reports/README.md)
- [ナレッジ](knowledge/README.md)
