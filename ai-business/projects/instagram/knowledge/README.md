# Instagram自動投稿の運用手順

1. companyのActions Secretsに `INSTAGRAM_ACCESS_TOKEN`（登録済みと所有者から報告、値未確認）と、投稿先を固定する `INSTAGRAM_ACCOUNT_ID`（Meta画面のInstagramアカウントID、秘密として管理）を登録。アプリ設定IDやFacebook IDとは異なる。
2. mainへのマージ承認後、mainへのpushで読み取り専用のverifyが自動実行される。手動でもActionsの Instagram publisher をmode=verifyで実行できる。トークン値は表示せず対象IDが許可されたアカウント一覧に存在するか確認する。
3. 公開して差し支えないJPEG・キャプションを posts に保存。mode=preview は実際のAPI公開を行わない。所有者が承認したコンテンツのみ approved=true にする。
4. mode=publish は当日JSTの承認済み投稿だけを公開する。公開承認とアカウント確認後に使用する。定期投稿は Repository Variables の `INSTAGRAM_AUTO_PUBLISH=true` を設定したときのみ有効。スケジュールは毎日08:17 JST（開始時刻の保証なし）。変えたい場合はワークフローをレビューする。停止は変数をfalseへ変更。
5. APIで最新の投稿を取得して本文一致を確認、同一投稿ならスキップ。公開応答が不明な場合は自動再試行せず、Instagramで公開有無を確認してから判断する。削除や本文変更のある複雑な復旧は手動確認が必要。

参照（2026-12-25）：[Unified Login 認証](https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-unified-login/authentication)、[投稿API](https://developers.facebook.com/documentation/instagram-platform/content-publishing)。Graph v27.0のホストは graph.facebook.com、Instagramアカウント一覧は /me/assigned_instagram_accounts。テストトークンの実際の種類と権限・有効期限はverifyで確認する。投稿用には instagram_basic / instagram_content_publish が必要。API失敗時は他人のアカウントを選択したり権限を拡大せず確認する。

この初版は単一画像のみ。予約フィード・リール・カルーセル・Threadsは別途実装。公開リポジトリのワークフローなので、アカウントのID・トークン・API生レスポンスはログに出力しない。
