# Instagram投稿基盤

- 依頼日：2026-12-25 JST／経営者から音声通話で依頼
- 対象：company/ai-business/projects/instagram と .github/workflows/instagram-publisher.yml
- 所有者：Meta開発者アプリ作成、Instagramテスター招待承認、テストアクセストークン発行、company Secretsに登録済みと報告。値未確認。Threadsは後回し。
- 受入：事業別フォルダ、公開可能な画像・記事キュー、手動検証、明示的な投稿、定期実行の停止スイッチ、重複抑制、テスト、運用手順。
- 自動公開はアカウントの特定・投稿方針確定・mainマージと公開開始の承認後。未確認の投稿はしない。

## 12/25 21:45 JST

- [PR #5](https://github.com/shokiogawa/company/pull/5) のCI成功を確認し、所有者承認（21:44 JST）により main 4dfc4c7 へマージ。
- [mainの読み取り専用検証](https://github.com/shokiogawa/company/actions/runs/51787110159) は全ジョブ成功。Unified Login APIがトークンを受け付け、割り当てられたInstagramアカウント1件を返した。値・IDは記録していない。投稿権限・公開は未検証。
- 次に所有者がMeta開発者画面のInstagramアカウントIDをActions Secretsの INSTAGRAM_ACCOUNT_ID に登録し、対象アカウント固定をverifyする。初回の承認済み投稿と日時、定期公開開始を確認してから実投稿。Threadsは保留。

- 12/25 21:48 JST：所有者より INSTAGRAM_ACCOUNT_ID の登録完了報告。[main検証の再実行](https://github.com/shokiogawa/company/actions/runs/51787110159) で「Token and configured target account verified.」を確認。指定IDはトークンに割り当てられたアカウントと一致。読み取り専用の検証であり投稿権限の実動作・画像投稿は未確認。公開キューは空、定期公開は未開始。次に初回の素材とキャプションを準備して公開内容・開始を承認する。

- 12/25 21:54 JST：所有者が初回画像・キャプション「懐かしい帰り道」を今夜テスト投稿することを承認。投稿日を12/25に変更し approved=true。承認範囲はこの1件。定期公開は無効のまま。

- 12/25 21:58 JST：所有者承認済みの初回投稿（懐かしい帰り道）を [PR #6](https://github.com/shokiogawa/company/pull/6) からmain 93d9d98へ反映。main CI成功後、[Instagram publisher手動publish run #9](https://github.com/shokiogawa/company/actions/runs/51788503668) が全ジョブ成功。ログで指定アカウント確認と `Instagram publication confirmed.` を確認。Meta API公開成功、アプリ画面表示は所有者確認待ち。定期公開は未有効、Teams/Threads連携なし。次は定期投稿のテーマ・頻度・承認範囲・開始条件を確定。

- 12/25 21:58 JST：所有者承認に基づき、12/26〜1/1の7日間、毎日1件の夏風景を自動投稿する試行を開始準備。新規生成7枚・短い文章・AIイラスト明示。投稿キューと[運用計画](../workspace/20261226-seven-day-summer-series.md) を登録。CI確認とスイッチ有効化後に実行する。
