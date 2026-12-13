# モバイルアプリのストアリリース手順（Android / iOS）

対象：個人開発の新規公開・更新。Firebase App Distribution は社内テスト用、GitHub Actions はビルド・署名・検証用、Google Play / App Store はストア提出・公開用。**成功したCI、署名済み成果物の受取、ストアへのアップロード、審査提出、一般公開はそれぞれ別の状態**。この手順は実行許可を兼ねない。

## 1. リリース候補を固定する（開発担当）

- [ ] 対象アプリ、ストアのアプリレコード、配信国、ソースのコミットSHA、ユーザー向けバージョン、内部ビルド番号をリリースチケットに記録する。
- [ ] Android の `applicationId` と Google Play のパッケージ名、iOS の Bundle ID と App Store Connect のアプリレコードを照合する。初回アップロード前に識別子を確定し、更新時は変えない。
- [ ] Android の `versionCode` は Play に使用済みの番号より大きく、Firebase 版を同一IDで引き継ぐなら、その配布版も上回る番号を採用する。iOS は対象バージョンのアップロード済みビルドと衝突しない番号を付ける。CIの実行回数に任せない。
- [ ] 本番フラグ、バージョン、対象SDK、承認済みの画像・BGM、価格・広告・課金の実装と掲載文を照合。権利・クレジット、プライバシーポリシー、サポート、対象年齢、ストア画像を準備する。
- [ ] 実機で初回起動、主機能、データ保持、前版からの更新を確認する。同一IDでも Android の署名が異なる場合は更新できないため、Firebase配布APKと Play App Signing のアプリ署名証明書を比較し、必要ならデータ移行策を検討する。アンインストールによる記録消失を避ける。

## 2. 署名・ビルドを検証する（開発担当）

| 対象 | 準備 | 成果物と検証 |
|---|---|---|
| Android | Play App Signing とアップロード鍵を区別する。初回アップロード用の鍵を保管・バックアップし、更新で無断交換しない。 | 署名済み **AAB**。Bundle ID相当のパッケージ名、`versionCode`、対象API、アップロード証明書の指紋、承認済みアセットを照合。`jarsigner` などで署名を検証する。 |
| iOS | Apple Distribution 証明書、App Store Connect 配布用プロファイル、対象チームと Bundle ID、提出可能な Xcode / SDK を確認。プロファイルが証明書と一致し、期限内であることを確認。 | App Store 用の署名済み **IPA**（または配布可能な署名済みアーカイブ）。Bundle ID、チーム、ビルド番号、署名・権限、埋め込みプロファイル、承認済みアセットを確認。 |

- [ ] 通常CI、未署名シミュレーター/デバイスビルド、検証後に破棄する署名テストを、ダウンロード可能な本番候補と混同しない。成功条件は候補そのものの識別子・署名・内容・受取が揃うこと。
- [ ] GitHub Actions 上で署名する場合は、OS別に専用 GitHub Environment を用意し、対象ブランチを各1本に限定、所有者レビュー必須、管理者によるバイパス無効を確認する。対象コミットを確認してからレビューする。フォーク・PR・通常CIには本番鍵を渡さない。
- [ ] 鍵、パスワード、トークンをチャット・Git・公開ログに置かない。必要なステップにだけ環境Secretsを渡し、一時ファイル・キーチェーンを終了時に削除する。実物の鍵を書き出すのは、それが必要で所有者が承認した場合だけ。

## 3. 所有者だけが成果物を受け取れる状態にする

初回セットアップと他アプリへの差し替えは [非公開ビルド受け渡しの設定テンプレート](mobile-private-delivery-setup.md) を使う。同じ所有者だけが受け取るアプリは、既存の非公開受取リポジトリ1つを共用する。アプリ名とOSを付けて成果物を区別し、署名鍵・環境・転送トークンはアプリ単位で分ける。受取人やアクセス要件が違う場合に限り、別の受取先を用意する。

- [ ] 公開ソースリポジトリの Actions アーティファクト、キャッシュ、Git の差分、Release に AAB/IPA（承認済みでも非公開の素材を含む）を置かない。所有者のMacで生成するか、所有者だけがアクセスできる非公開の専用受取先へ転送する。
- [ ] 専用 GitHub リポジトリを使う場合は、共有先なし・可視性 Private を所有者が確認。転送には、その1リポジトリだけを対象とする期限付きの fine-grained token（Contents: write）を専用 Environment に登録する。広範な個人トークンや通常の `GITHUB_TOKEN` を転用しない。転送直前にも宛先の所有者・可視性を検査し、一致しなければ停止する。
- [ ] 一意のファイル名とビルド番号でアップロードし、元ファイルの SHA-256 と受取先の照合結果、サイズ、対応するコミットとCIリンクを記録。所有者アカウントで実際にダウンロードできることまで確認する。URLは所有者のプライベートな連絡先に届ける。保管期限とトークン失効日も決める。
- [ ] **私的なファイル受け渡しは、ストアへのアップロードでも一般公開でもない。**

## 4. ストアにアップロードする（個別承認後）

- [ ] **Google Play**：Play Console の対象アプリ・配信トラックを確認し、承認済みの署名済み AAB をアップロード。Data safety、広告・コンテンツの申告、対象API、アカウントの本番アクセス要件を確認。適用対象の新規個人アカウントでは、所定のクローズドテストを行い本番アクセスを得る。Firebase 配布では代替できない。処理後、表示されたパッケージ名とビルド番号を確認する。
- [ ] **App Store**：App Store Connect のアプリに Xcode / Transporter 等で承認済みの署名済みビルドをアップロード。Apple側の処理後、正しいバージョンとビルド番号が表示されることを確認。TestFlight が必要なら別途設定する。App Privacy、年齢区分、暗号化への回答、審査用連絡先・必要なテストアカウント、掲載素材を揃える。
- [ ] 操作前に対象アプリ、トラック、公開範囲、選ぶビルドを所有者に示し、**アップロードの承認**を確認する。署名や受取の承認では代替しない。

## 5. 審査提出、一般公開、確認（各段階で個別承認）

- [ ] 提出内容とバージョンを所有者に見せ、**審査提出の承認**後に送信する。自動公開を意図していない場合は、提出前に利用可能な場合の管理対象の公開（Play）・手動リリース（Apple）を選ぶ。
- [ ] 審査通過後、公開国、開始日時、段階公開可能かとその割合を確認。**一般公開の承認**後に実行し、実際のストアURL、対象国の表示、正しい版のインストール可否を検証する。審査通過と公開済みは同義ではない。
- [ ] 失敗時は停止箇所を記録し、公開範囲を広げない。公開後はクラッシュ、設定値、必要に応じて公開停止や修正版の判断を行う。

## natumoriへの適用（2026-12-13 JST時点）

- ソースは `shokiogawa/focus_app`。両OSのIDは `com.shokiogawa.focusapp`。公開用アプリレコード・権限は各コンソールで最終照合。
- Android：[Firebase版35](https://github.com/shokiogawa/focus_app/actions/runs/49103918006) はテスト配信済み。旧番号2の[署名・BGM検証](https://github.com/shokiogawa/focus_app/actions/runs/48806548913) は成功したが、AABは非公開素材を守るため保存していない。**提出候補は番号36を予定**。Play / Firebase の新しい番号に先行がないことを確認してから確定。
- iOS：[未署名の事前ビルド](https://github.com/shokiogawa/focus_app/actions/runs/48808059566) は成功。所有者のMac上で有効な Apple Distribution 証明書と一致するプロファイルを確認済み。旧署名検証は置き換え、[非公開受け取り用IPAジョブ](https://github.com/shokiogawa/focus_app/actions/runs/49116039981) を準備。署名済みIPAを取得できたことを意味しない。
- 両OSとも GitHub Actions で署名し、所有者だけがアクセスできる専用の非公開受取リポジトリへ渡す方針。環境の保護と登録名を確認済み。両OSのジョブを実行し、署名後に非公開受け取り先で実物を確認する。ストアのアップロード、審査提出、一般公開はいずれも未実施。
- 進捗・残作業は [natumori 本番リリースチケット](../workspace/tickets/doing/20261213-director_natumori-ストア本番リリース準備.md) で管理。承認元、日時、対象、確認できた証跡を残す。

## 公式資料（実行前に最新版を確認）

- Google：[Play App Signing](https://support.google.com/googleplay/android-developer/answer/9842756)、[対象API要件](https://support.google.com/googleplay/android-developer/answer/11926878)、[新規個人アカウントのテスト要件](https://support.google.com/googleplay/android-developer/answer/14151465)、[Data safety](https://support.google.com/googleplay/android-developer/answer/10787469)、[Androidの更新条件](https://developer.android.com/google/play/app-updates)
- Apple：[最低SDK要件](https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/)、[ビルドのアップロード](https://developer.apple.com/help/app-store-connect/manage-builds/upload-builds/)、[審査提出](https://developer.apple.com/help/app-store-connect/manage-submissions-to-app-review/submit-an-app)、[公開方法](https://developer.apple.com/help/app-store-connect/manage-your-apps-availability/select-an-app-store-version-release-option/)
- GitHub：[環境の保護ルール](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)、[Releaseファイルの受け渡し](https://docs.github.com/en/rest/releases/assets)
