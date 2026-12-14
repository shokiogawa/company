# 非公開ビルド受け渡しの設定テンプレート

**目的：** GitHub Actions で作った署名済み Android AAB / iOS IPA を、所有者だけがダウンロードできるようにする。ストアに送る処理はここに含めない。公開ソースの Actions artifacts、Release、キャッシュには成果物を置かない。

## 1. アプリごとに決める値

| 項目 | 差し替える値 | natumoriの例 |
|---|---|---|
| ソース | `<owner>/<source-repo>` と確認済みコミットSHA | `shokiogawa/focus_app` |
| 受け取り先 | 同じ所有者の既存の非公開受け取り先を再利用 | `shokiogawa/natumori-release-delivery`（他アプリも共用） |
| Android 署名環境 | 環境名と許可ブランチ1本 | `natumori-android-signing`／`store-signing/natumori-android` |
| iOS 署名環境 | 環境名と許可ブランチ1本 | `natumori-ios-signing`／`ios-signing/natumori-store` |
| アプリ識別子 | Play の applicationId／App Store Connect の Bundle ID | 両方 `com.shokiogawa.focusapp` |
| ビルド番号・素材 | ストアとテストの既存番号、ビルドに同梱する承認済み素材 | Firebase 35、Android 候補36、BGM照合あり |

**同じ所有者だけが受け取る場合、受け取り用リポジトリは1つでよい。** 現在の `shokiogawa/natumori-release-delivery` をそのまま共用し、署名・受け渡しの実行中にリポジトリ名や可視性を変えない。アプリごとに異なる署名環境と短命の転送トークンを作る。他アプリのアップロード鍵・プロファイル・トークンはコピーしない。iOSのApple Distribution証明書はチーム全体に影響するため、今回使ってよい証明書か所有者と確認する。

## 2. 受け取り先・承認を設定

1. 既存の受け取り専用リポジトリを使用する。GitHub で **Private**、所有者一致、オーナー以外の共同作業者・チームがいないことを確認。初回または受取人が異なる場合だけ新規作成し、READMEを追加して既定ブランチを作る。公開に変更しない。
2. **ソース側**の Settings → Environments でAndroid・iOSの専用環境を作る。Deployment branches and tags は **Selected branches and tags**、対象は **Branch**、各OSのブランチを完全一致で1本ずつ許可。Required reviewers に所有者を入れ、管理者のバイパスを無効化する。一人運用なら、所有者自身が明示的に承認できる設定にする。
3. 使用するイベントは選定ブランチへの push（または同じ保護を適用した手動実行）に限定する。通常CI、フォークやPRで署名ジョブを実行しない。ワークフローにストア用資格情報を渡さない。

## 3. 所有者がローカルでSecretsを登録

| GitHub Environment | 必要な値 |
|---|---|
| Android | `ANDROID_KEYSTORE_BASE64`、`ANDROID_STORE_PASSWORD`、`ANDROID_KEY_PASSWORD`、`ANDROID_KEY_ALIAS` |
| iOS | `IOS_CERTIFICATE_BASE64`、`IOS_CERTIFICATE_PASSWORD`、`IOS_PROFILE_BASE64` |
| 両OS | `PRIVATE_DELIVERY_TOKEN` |

- GitHubの **Fine-grained personal access token** で Resource owner を所有者にし、**Only select repositories → 受け取り先1件だけ**、Repository permissions は **Contents: Read and write**、短い有効期限を設定する。ソースリポジトリ、全リポジトリ、Classic token は選ばない。既存の GitHub CLI ログイントークンは流用しない。
- Mac上の GitHub CLI から、署名ファイルは変換した値を Secret の標準入力に直接渡す。パスワードは `gh secret set <NAME> -R <owner/source> --env <environment>` の非表示プロンプトで入力する。**パスワードをコマンド引数に入れず、チャット・履歴・クリップボードログに残さない。** トークンは宛先1件に限定されていることを確認したうえで、両環境の同名Secretへ登録する。
- `gh secret list -R <owner/source> --env <environment>` で名前だけを確認。受け取り先が違う・余計なリポジトリが見えるときは登録を止め、先にトークンの範囲を直す。部分登録は不足分だけ補い、既存鍵を勝手に上書きしない。

**共用時の権限上の注意：** ファイル名での区分はアクセス制御ではない。GitHubの `Contents: write` トークンは同じリポジトリ内の他アプリのReleaseにも書き込めるため、同一所有者・同一共有範囲でのみ共用する。受取人や運用担当の権限が異なる場合は、受け取り先も分ける。

## 4. ジョブと受取を確認

1. **署名済みファイルを検証する。** AndroidはAABの署名、パッケージ、対象API、versionCode、承認素材。iOSは配布証明書・プロファイル・Bundle ID・期限を照合し、署名済みIPAをエクスポートして署名と素材を再確認する。
2. 受け取り用トークンは**最後の転送ステップだけ**に渡す。宛先の所有者と Private を API で照合し、問題なければ `<app>-<os>-<run-id>-a<attempt>` をタグにし、アプリ名・OS・コミットSHA・CI番号を含む一意のファイル名と SHA-256 を**下書きRelease**に添付する。Actionsの「Approve and deploy」はこのジョブを起動する承認で、ストアの公開承認ではない。対象ブランチ・コミットと環境名を確認してから押す。
3. 受取先でファイルのサイズ・SHA-256（または認証済みの再ダウンロードでハッシュ）を照合。所有者は同じアカウントで、Private リポジトリの Releases にある下書きからダウンロードする。**署名成功でも転送に失敗したら「受け取り未完了」**。公開側に切り替えず、トークン期限や権限を確認する。
4. 一時署名ファイルはCI終了時に削除。受け取り完了後、不要になった一時トークンを失効し、関係するSecretと保管期限を見直す。Play / App Storeへの送信は[別のリリース手順](mobile-store-release-runbook.md)へ。

**実装例（natumori、検証中）：** [Androidワークフロー](https://github.com/shokiogawa/focus_app/blob/0271d0f30b2a1bb6e8cd15d1525335fcea5a1a61/.github/workflows/android-private-store-bundle.yml)／[iOSワークフロー](https://github.com/shokiogawa/focus_app/blob/0271d0f30b2a1bb6e8cd15d1525335fcea5a1a61/.github/workflows/ios-app-store-signing-check.yml)／[非公開受け渡し処理](https://github.com/shokiogawa/focus_app/blob/0271d0f30b2a1bb6e8cd15d1525335fcea5a1a61/scripts/deliver_private_release.sh)。別アプリに丸ごとコピーせず、名前・識別子・素材・SDK・ブランチ制限を差し替えて確認する。

- [GitHub：環境の保護ルール](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)
- [GitHub：Fine-grained token の作成と管理](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
- [GitHub：Release asset API](https://docs.github.com/en/rest/releases/assets)
