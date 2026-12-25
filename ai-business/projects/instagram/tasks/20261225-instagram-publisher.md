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
