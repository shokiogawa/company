# チケット：natumoriの日別グラフ・アイコン・デザイン確認

- ID: 20261213-director_natumori-分析画面とアイコンの進捗
- 案件: natumori（focus_app）
- 発行日: 2026-12-13 JST
- 担当: 開発担当AI（テスト版）、デザイナーAI（UIレビュー）
- 管理ディレクター: natumoriディレクター／事業統括
- 期限: 未設定
- 優先度: 高
- 状態: DOING
- 依存関係: Android配信時の静的チェック、iPhoneシミュレーター撮影
- 使用Skills: ticket-output-management
- 編集範囲: 組織のチケット・日報。アプリの修正、配信・公開とは別。

## 目的・依頼内容
日付と作業時間がひと目で分かる分析画面、新アイコン、見直し前の実画面を揃える。コード反映・テスト配信・ストア公開を区別する。

## 受入条件
- 日付を横軸、その日の合計を縦棒と値で表示。同日の複数回を合算し、作業なしの日は0分と表示する。
- 日付別グラフと新アイコンが同じ検証用ビルドに入っていることを確認し、Firebaseの配信結果とビルド番号を記録する。
- ホーム、夏めぐり、集中記録、設定の現行スクリーンショットを確認する。記録データがサンプルの場合は明記する。

## 進捗・検証ログ
2026-12-13 12:03 JST 時点。

| 項目 | 状態 | 根拠・残件 |
| --- | --- | --- |
| 日付別の縦棒グラフ | mainへ反映済み | [PR #45](https://github.com/shokiogawa/focus_app/pull/45)。タイトル・タグ別集計は下に残した。 |
| 新アイコン | mainへ反映済み | [PR #46](https://github.com/shokiogawa/focus_app/pull/46)。朝日と波を描いたストップウォッチ。PR時点ではAndroid・iOSともにビルド成功。 |
| AndroidのFirebaseテスト配信 | 新版未配信 | 現時点の配信済みは旧[ビルド31](https://github.com/shokiogawa/focus_app/actions/runs/48939101327)。[32](https://github.com/shokiogawa/focus_app/actions/runs/49055833138)・[33](https://github.com/shokiogawa/focus_app/actions/runs/49057322581)は、日付別グラフの文字列補間に不要な波括弧が2か所あり、`flutter analyze`で停止。 |
| 見直し前の画面撮影 | 現行4画面の撮影・目視確認済み | [iPhoneシミュレーター撮影](https://github.com/shokiogawa/focus_app/actions/runs/49058430286)で集中タイマー・夏めぐり・集中記録・設定を確認。記録はサンプルで、日付別の縦棒を表示。配色やレイアウトは未変更。 |
| ストア公開 | 未実施 | 上のテスト配信・画面撮影とは別。今回の変更でストアへ提出・公開していない。 |

## 成果物パス（中間・最終）
実装と検証ログは上表のアプリリポジトリを参照。組織側に画像やビルドは複製しない。最終成果物フォルダへの移動は行わない。

## 承認記録（承認者・日時・対象版）
- 経営者、2026-12-13 11:20 JST：日付別グラフのPR #45をマージするよう指示。
- 経営者、同日11:32 JST：朝日と波のストップウォッチ版を採用。PR #46を反映。
- 経営者、同日11:49–11:52 JST：現行画面の撮影と、組織リポジトリへの進捗記録を依頼。リデザイン内容・ストア公開は別途。

## 次の行動・ブロッカー
1. 静的チェックで停止した2か所を修正し、配信と同じチェックを通してから、グラフとアイコンが入ったAndroidテスト版の配信結果を確認する。
2. 撮影した現行4画面を見比べ、アイコンに寄せるUIの範囲を決める。まず選択色とボタンの配色から検討する。
3. 実機テストでは同日の合算・0分の日、ホーム画面のアイコン、画面ロック中の音と復帰時の二重記録がないことを確認する。

## デザインレビュー追記

- 2026-12-13 JST：経営者がデザイナーAIへの相談とモック確認を依頼。実装承認ではない。
- ホーム・集中記録を先行。既存の無人駅の風景を使い、画面下に音・タイマー・開始をまとめる。記録は濃紺に水色の縦棒、今日のみ薄橙と下線。色だけで当日を区別しない。
- 色案：背景 #0B1728、カード #14263A、主操作 #72C9E8、差し色 #FFC68E。夏めぐり・設定はまず共通色のみ。素材は [現行の無人駅イラスト](https://github.com/shokiogawa/focus_app/blob/main/assets/images/station.webp) を継続利用。
- チャットのモックで見た目を確認待ち。採用前に小さい画面での文字・音量操作、グラフの日付ラベル、0分表示を確認する。アプリ未変更。

### 夏めぐりのモック追記
- 2026-12-13：色だけ揃える案から、写真なしのゲーム風マップに踏み込んで調整。濃紺の地形に木立・川・道。達成済みは薄橙とチェック、選択中は水色の輪、未解放は鍵と条件を表示。詳細カードは下部で「この風景へ行く」。
- 既存のタブ・絞り込み・60分でスポット達成・場所ごとの解放条件は維持。モックの達成数と作業分数は例示。アプリの変更・配信はまだ行っていない。

### デザイン実装の進捗
- 2026-12-13 12:46 JST：経営者がモックのデザインで開発を依頼。マージ・配信の指示ではない。
- [実装PR #47](https://github.com/shokiogawa/focus_app/pull/47)。風景、60分の達成、解放条件と既存操作は維持。記録の補間lintを修正。CI・シミュレーター検証が次。マージ、Firebase配信、ストア公開は未実施。

### 新デザインのmain反映（2026-12-13 13:11 JST）
- 経営者が13:10 JSTに [実装PR #47](https://github.com/shokiogawa/focus_app/pull/47) のmainマージを指示。[CI](https://github.com/shokiogawa/focus_app/actions/runs/49064302090) が全4ジョブ成功後、[mainへ反映](https://github.com/shokiogawa/focus_app/commit/67a86e9809bfb032a7ba343810e64f8436857569)。
- マージ後のFirebase配信、実機動作、ストア提出・公開は未確認。CI成功とは分けて追跡する。

### main反映後の検証（2026-12-13 13:18 JST）
- [main CI](https://github.com/shokiogawa/focus_app/actions/runs/49065314733) の分析・テスト、Android・iOSビルドとBGM確認が成功。[Android Firebaseテスト版34](https://github.com/shokiogawa/focus_app/actions/runs/49065314527) で Distribute Android の成功を確認。
- iPhoneは [初回の新デザイン実行画面](https://github.com/shokiogawa/focus_app/actions/runs/49063346444) を4画面確認。表示を変えない不要importの削除後の[再撮影](https://github.com/shokiogawa/focus_app/actions/runs/49064296549)はシミュレーター準備で時間切れのため、初回撮影を実装の見た目の参考とする。
- 次はFirebase版34で実機確認。ストアは未公開。旧ビルド32・33は配信失敗の履歴として残す。

### 「夏の宵」アイコン案（2026-12-13 夜）
- 既存ストップウォッチは維持し、背景 #132137、輪郭 #BDD6E5、三日月 #F4DCA0。波を落ち着いた青2色に。比較画像はチャットの確認用。
- 経営者の意向を受けた案で、採用・本体変更は未実施。Firebaseテスト版34は引き続き朝日版。

- 20:06 JST追記：夏らしさを足すため月と水面の間に入道雲を追加。時計・夜の配色を維持し、小さい表示の見え方も比較。モックのみ。

- 20:09 JST追記：月を外し、濃紺の空、入道雲、水面に絞ったモックを用意。採用・実装は未実施。

- 20:11 JST追記：季節感を強めるため「夏の帰り道」案に更新。夜の濃紺 #172239、夕焼けで染まる入道雲 #F3BEA0、緑の田んぼ。月はなし、ストップウォッチの輪郭は維持。48px相当を確認。アプリ・配信は変更なし。

- 20:15 JST承認：経営者が夕焼けの入道雲と田んぼの「夏の帰り道」版を採用し、アイコン差し替えを指示。[PR #48](https://github.com/shokiogawa/focus_app/pull/48) に不透明1024×1024 PNGとSVGを差し替え。アプリ本体UI・ストア掲載は未変更。CI中、main未マージ・未配信。

- 20:16 JST承認：PR #48のmainマージ。CI完了待ち。ストアの変更承認とは別。

- 20:27 JST：[PR #48](https://github.com/shokiogawa/focus_app/pull/48) の [CI](https://github.com/shokiogawa/focus_app/actions/runs/49102748770) がAndroid・iOSを含めて全4ジョブ成功し、承認どおり [mainへ反映](https://github.com/shokiogawa/focus_app/commit/7f4118b490cc2419e2471e7adf96eb595dec9620)。Firebaseは自動配信の結果待ち。ストア操作なし。
- 20:45 JSTの確認：[Androidテスト版35](https://github.com/shokiogawa/focus_app/actions/runs/49103918006) は「夏の帰り道」アイコンを含み、Firebase App Distributionの配信成功を確認。[main CI](https://github.com/shokiogawa/focus_app/actions/runs/49103918250) はAndroid・iOSを含む4ジョブすべて成功。実機動作は未確認、ストアは未公開。
