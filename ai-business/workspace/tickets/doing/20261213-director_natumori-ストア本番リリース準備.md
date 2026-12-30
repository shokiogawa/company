# natumori 本番リリース TODO（Android・iOS）

- ID: 20261213-director_natumori-ストア本番リリース準備
- 案件: natumori（focus_app）
- 発行日: 2026-12-13 JST
- 担当: 開発担当AI（ビルド）、デザイナーAI（画像）、natumoriディレクター（提出準備）
- 管理ディレクター: natumoriディレクター／事業統括
- 期限: 初回公開日は未設定
- 優先度: 高
- 状態: DOING
- 使用Skills: app-release、ticket-output-management

共通手順：[モバイルアプリのストアリリース手順（Android / iOS）](../../../organization/mobile-store-release-runbook.md)。

## 現在地（2026-12-14 08:00 JST）

- [Androidテスト版35](https://github.com/shokiogawa/focus_app/actions/runs/49103918006) は「夏の帰り道」アイコンを含み、Firebase App Distributionの配信成功を確認。[main CI](https://github.com/shokiogawa/focus_app/actions/runs/49103918250) はAndroid・iOSを含む4ジョブすべて成功。実機動作は未確認、ストアは未公開。 Firebase版はGoogle Play公開用ビルドではない。
- Android：[提出候補の署名済みAAB 36](https://github.com/shokiogawa/focus_app/actions/runs/49116041502) は検証済みで所有者が非公開で受け取り可能。Google Playには未アップロード。
- iOS：未署名ビルドは成功。提出候補の [署名済みIPAの実行](https://github.com/shokiogawa/focus_app/actions/runs/49116039981) は所有者の承認待ち。App Store Connectには未アップロード。
- [プライバシーポリシー](https://shokiogawa.github.io/focus_app/privacy/) は既存。審査に出すビルドの実際のデータ取り扱いと突き合わせてから申告。

- 12/13 21:45 JST：所有者のMacでアップロード鍵の存在を確認し、GitHub Actionsの署名設定4件の登録も名称のみで確認。値は取得していない。[署名の事前テスト](https://github.com/shokiogawa/focus_app/actions/runs/48806548913) を再実行。番号2の検証用で、提出用ビルド・ストアアップロードではない。

- 12/13 21:49 JST：iOS署名も並行着手。所有者のMacは Xcode / iOS SDK 26.5。開発用の有効な署名は確認したが、配布用の有効な署名は見つからず、対象リポジトリに iOS 署名用 Secrets の該当名はない。Macの空き容量は約 300 MiB でローカルアーカイブ未着手。[iOS提出前の未署名CI](https://github.com/shokiogawa/focus_app/actions/runs/48808059566) の再実行を開始。App Store Connect の実 Bundle ID とチームを確認し、Apple Distribution と App Store Connect 用プロファイルを用意する。Firebaseの配布用設定とは混同しない。アップロードなし。

- 12/13 21:56 JST：所有者のMacに有効な Apple Distribution 証明書を1件確認。`com.shokiogawa.focusapp` に一致する有効な App Store 用プロファイルは端末上で未確認。App Store Connect 側の Bundle ID を確認し、対象プロファイルを作成するよう案内。証明書のエクスポート・CI登録・アップロードは未実施。

- 12/13 22:00 JST：Macにダウンロードした App Store 用プロファイルが有効で、natumori の Bundle ID と Mac 上の有効な Apple Distribution 証明書に一致することを確認。[iOS の未署名事前ビルド](https://github.com/shokiogawa/focus_app/actions/runs/48808059566) で SDK、コンパイル、承認済み BGM の検証が成功。署名済みビルドと App Store Connect へのアップロードは未実施。

- 12/13 22:05 JST：配布用鍵を所有者の Mac に書き出したことを確認し、所有者のみ読み書き可能に設定。内容は未閲覧、外部送信なし。Mac の空きは約 280 MiB。ブランチを制限した署名専用の GitHub Actions 環境か、空きを確保した Mac のどちらで署名するか確認待ち。公開アーティファクト、ストア操作なし。

- 12/13 22:06 JST：所有者が GitHub Actions での iOS 署名を選択。専用環境は専用ブランチのみ、所有者レビュー必須・管理者によるバイパス無効と確認。最新版 main を土台に署名・IPA 検証のみの [実行](https://github.com/shokiogawa/focus_app/actions/runs/49113431788) を準備。公開アーティファクトへの保存・ストア送信なし。main へ未マージ。

- 12/13 22:20 JST：[Android の検証用 AAB](https://github.com/shokiogawa/focus_app/actions/runs/48806548913) は再実行にて署名と承認済み音源の検証がどちらも成功。番号2の旧検証版。最新版・新しい番号での提出候補作成、所有者限定の受け渡し、Play Console の公開条件確認は未完了。アップロードなし。

- 12/13 22:32 JST以降：所有者が Android・iOS とも GitHub Actions＋非公開受け取りを承認。専用非公開リポジトリ `shokiogawa/natumori-release-delivery` を作成し、所有者以外の協力者なしと確認。専用ブランチと所有者の承認に限定し、[Android AAB（候補36）](https://github.com/shokiogawa/focus_app/actions/runs/49116041502)・[iOS IPA](https://github.com/shokiogawa/focus_app/actions/runs/49116039981) の検証・受け渡しを待機。iOSの証明書ファイル・照合済みプロファイルは専用環境へ登録済み。iOSのパスワードと、非公開受け取り先にだけ Contents 書き込み可能な期限付きトークンの私的入力が残る。ワークフローは構文確認済み、実行結果と成果物は未確認。ストア操作なし。

- 12/13 22:42 JST：所有者の入力後、Android/iOSの署名・非公開受け取り設定名がすべて揃ったことを確認。受け取り先は非公開かつ所有者以外の共同作業者0名。両OSの新しい実行は所有者の承認待ち。旧iOS署名検証を取り消し済み。成果物・ストア提出は未確認。

- 12/13 22:52 JST：[Android ビルド36](https://github.com/shokiogawa/focus_app/actions/runs/49116041502) の署名・パッケージ・対象API・ビルド番号・BGM検証が成功。受け取り専用リポジトリの下書きにAAB（106,385,255バイト）とチェックサムの登録、SHA-256一致を確認し、所有者の個別会話へ案内。Playへのアップロードは未実施。[iOS](https://github.com/shokiogawa/focus_app/actions/runs/49116039981) は所有者の承認待ち。

## 12/14 朝：提出候補の購入表示レビュー（コード確認）

- [購入ダイアログ](https://github.com/shokiogawa/focus_app/blob/0271d0f30b2a1bb6e8cd15d1525335fcea5a1a61/lib/features/purchase/presentation/purchase_dialog.dart#L5-L15) のデモ決済は既定で無効。一方、[夏めぐりのセットカード](https://github.com/shokiogawa/focus_app/blob/0271d0f30b2a1bb6e8cd15d1525335fcea5a1a61/lib/features/summer_map/presentation/summer_map_page.dart#L84) と[風景の詳細](https://github.com/shokiogawa/focus_app/blob/0271d0f30b2a1bb6e8cd15d1525335fcea5a1a61/lib/features/summer_map/presentation/summer_map_page.dart#L180-L182) は別条件で 980 円／480 円や購入ボタンを表示し、[設定](https://github.com/shokiogawa/focus_app/blob/0271d0f30b2a1bb6e8cd15d1525335fcea5a1a61/lib/features/settings/presentation/settings_page.dart#L14) にもデモ購入表示が残る。購入画面の無効化だけでは表示は消えない。
- 初版を課金なしにする場合の受け入れ条件：新規インストールで、セット、個別価格、購入ボタン、設定の購入表示が出ない。未解放の風景は購入できるように見せず、公開対象の風景・タイマー・記録を従来どおり使える。Android / iPhone の候補版で確認し、修正があれば再署名してから提出。課金する場合はデモ表示／処理を実決済・復元に置き換える。今回はコード変更なし。

## TODO（順番）

### 1. アカウント・署名を先に確認（経営者＋開発担当）
- [ ] Play Consoleで対象アプリの本番アクセス、アカウントの確認状況・猶予期限、パッケージID `com.shokiogawa.focusapp` を確認。該当する個人アカウントに限り、クローズドテストで12人以上が14日間連続参加した後に本番アクセスを申請。Firebaseでは代替不可。[公式要件](https://support.google.com/googleplay/android-developer/answer/14151465)
- [ ] Android：初回アップロード用の鍵を所有者管理で安全に作成・バックアップし、GitHub Actionsに署名Secretsを登録済みか確認。未登録なら登録。鍵とパスワードはチャット・Git・成果物に載せない。[Play App Signing](https://support.google.com/googleplay/android-developer/answer/9842756)
- [ ] iOS：App Store Connectのアプリレコード、Bundle ID、チーム、署名方法、アップロード権限を確認。App Store提出に使える証明書／プロファイルまたは管理署名が必要。暗号化・輸出申告も確認。

### 2. 公開ビルドの仕様を固める（開発担当）
- [ ] 新アイコン反映後のmainを候補SHAに固定。ストア版番号の案は1.0.0。Androidの `versionCode` はテスト／ストア間で単調増加するよう明示的に指定。現時点の [Firebaseテスト版38](https://github.com/shokiogawa/focus_app/actions/runs/49806978384) に加え、作成時点のテストとPlayへの提出済み番号も上回ること。別々の CI 実行番号をそのまま使わない。iOS の build 番号も既存の提出候補と衝突しないようにする。
- [ ] 初版は「広告なし・実課金なし」を推奨（未決定）。その場合はデモ購入を無効にするだけでなく、夏めぐりの480円・980円表示や設定のデモ表記など、購入できると誤解される導線を隠す。「特別な夏」は初回に何を見せるか確定する。広告や買い切りを入れるなら本物のストア決済／復元、SDKと申告を先に確認。
- [ ] Androidは署名付きAABを作り、対象API、署名証明書、パッケージID、アイコン、versionCode、承認済みBGMの同梱を検証。再実行前に、検証済み AAB を所有者が受け取れる経路（所有者の Mac で生成・検証、または所有者限定のストレージへの受け渡し）を決める。PR #42 は公開 GitHub アーティファクトへのアップロードを削除しており、代替経路は未設定。非公開音源入りビルドは公開しない。[対象API](https://support.google.com/googleplay/android-developer/answer/11926878)
- [ ] iOSはSDK事前チェックをやり直し、提出用の署名済みアーカイブ／IPAを作る。App Store Connectにアップロード可能なSDKと、対象Bundle ID・アイコン・BGMを確認。[Appleの最小SDK要件](https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/)

### 3. 実機・ストア原稿（開発／デザイン／マーケティング）
- [ ] Android・iPhoneで初回起動、集中開始〜終了、記録保存／当日合算、ロック中のBGM・環境音、割込み復帰と二重記録防止、オフライン、版更新時の記録保持を確認。iOSはTestFlight内部テスト等で提出候補を確認。
- [ ] Android の Firebase 版からの移行：配信済み APK の証明書の SHA-256 を、Play Console の**アプリ署名証明書**（アップロード証明書ではない）と突合する。Firebase 版の実署名は未確認。別端末にダミーの集中記録を作り、上書き更新と強制終了・再起動後に日付別グラフと夏めぐりの進捗が残るか確認する。署名不一致なら上書き更新は不可。実データがある端末でアンインストールしない。保存が必要な記録がある場合のみ、ローカルの書き出し・復元をリリース前に検討。[Android の更新条件](https://developer.android.com/google/play/app-updates)
- [ ] 最新の公開候補でストア画像を撮り直す（ホーム・夏めぐり・記録）。iPadをサポートする場合は必要サイズの実画面を確認。Playのアイコン・フィーチャーグラフィック、説明文・カテゴリ・公開地域・年齢区分、Appleの審査メモ・サポートURLを用意。
- [ ] ポリシー本文、Play データセーフティ、Apple App Privacyを本番候補のSDKと挙動に揃える。BGM・環境音・画像の商用利用範囲と必要なクレジットを再確認する。[Googleの申告案内](https://support.google.com/googleplay/android-developer/answer/10787469)・[Appleの申告案内](https://developer.apple.com/help/app-store-connect/manage-app-information/manage-app-privacy/)

### 4. 審査提出と一般公開（経営者承認）
- [ ] AndroidのPlay登録／アップロード、必要な確認・テスト・本番アクセスを完了。iOSのスクリーンショット・メタデータとビルドを揃える。
- [ ] 対象ビルド・公開範囲・手順を示して、各ストアの提出と公開の承認を確認。Appleは手動リリース推奨。承認後にストアへ提出し、審査通過後に公開。ストアの公開URLとインストール可否まで確認。

## 音源の利用許諾（12/14 追記・確認中）

- [提出候補の同梱マニフェスト](https://github.com/shokiogawa/focus_app/blob/0271d0f30b2a1bb6e8cd15d1525335fcea5a1a61/scripts/fetch_private_bgm.py) に生成BGM 8曲。ビルドのハッシュ照合はファイルの一致を確認するもので、利用許諾の証明ではない。
- 12/10に生成された長尺の夏祭り・花火・二人の勉強会は、制作記録と候補ファイル名を照合できた。生成日はStarterの契約期間内。生成履歴のワークスペース・適用プラン・音源IDと候補ファイルの対応は未確認で、他の曲にこの判断を流用しない。
- [Eleven Music利用条件 §1.5・別表A](https://elevenlabs.io/music-terms) では、Starterの個人利用には商用メディア用途が含まれるが、楽曲の単独ストリーミング配信・音楽ライブラリ配布などは対象外。集中タイマーの演出用BGMとして同梱する想定で、単体販売・配布はしない。現時点でプラン変更や再生成は行わない。
- [ ] 公開前に8曲それぞれについて、収録ファイルと生成日時・ワークスペース・生成時プラン・出力ID（取得できる場合）を照合。対応が取れない曲は確認できた素材に差し替えるか、初版から除外する。証跡の原本やアカウント情報は非公開で管理。
- [ ] 既存の設定クレジットに載るMacLeodの2曲とミックス済みひぐらしは、提出候補の実機で表示・リンク・加工表記を確認。既存欄を使い、二重に画面は作らない。

## ストア掲載原稿
- [日本語の掲載文・スクリーンショット構成](20261213-director_natumori-ストア掲載原稿.md) を準備。ログインが必要なため、両ストアとも入稿・提出は未実施。Androidは署名済み候補36を確認。iOSの署名済み候補は未確認。

## 成果物・受入条件
[アプリ側の公開手順](https://github.com/shokiogawa/focus_app/blob/main/docs/store-release.md)。両OSの署名済みビルド、申告・掲載素材・実機確認の証跡、提出・公開の承認が揃うこと。**このチケット追加では、提出・公開・アプリコード変更は行っていない。**

## 12/14：バックグラウンド再生中の音切れ（実機報告）

- バックグラウンド中に音が時々途切れるとの報告。端末・ビルドは未確認。配信候補はバックグラウンド再生を設定し、音源もアプリに同梱。通信の待ち時間と断定しない。
- [BGM制御](https://github.com/shokiogawa/focus_app/blob/0271d0f30b2a1bb6e8cd15d1525335fcea5a1a61/lib/features/audio/application/bgm_controller.dart)はプレーヤーの一時停止をシーンの再生状態へ反映し、[環境音プレーヤー](https://github.com/shokiogawa/focus_app/blob/0271d0f30b2a1bb6e8cd15d1525335fcea5a1a61/lib/features/audio/data/bgm_player.dart)もBGM停止に合わせて止まる。OSによる割り込みと手動停止の区別・復帰は要実機確認。短い途切れが決まった間隔で起きる場合は、別途ループの継ぎ目を確認。
- [ ] Android・iPhoneで、ロック後・他アプリ切替後・短い音声割り込み後に両方の音が戻ること、および手動停止時は勝手に再開しないことを確認。症状が起きた風景と再生時間、メディア通知が残るかを控える。確認までは公開前の実機テストを完了扱いにしない。
- 追加の実機情報：音は再生ボタンを押さず、アプリを開くだけで戻る。 ロック画面の再生カードは正常再生中から表示されていないとの追加報告（12/15）。表示の有無だけで再生の継続やサービスの停止を判定しない。この症状はループの継ぎ目より、バックグラウンドでのみ再生または出力が止まる経路を優先して調べる。ロックのみ／アプリ切替の両方で、メディア通知・再生位置・BGMと環境音それぞれの状態を確認する。原因未確定。

### 12/15：実機で原因を絞る順番（未実施）

1. Androidの現行Firebase版で、BGMと環境音の両方が分かる風景を選ぶ。まず動く背景をオフにして、画面ロックとホームに戻る操作を別々に試す。最初の5分と、問題が出なければ普段使う集中時間まで確認。テスト版を消したりデータを消去したりしない。
2. 音が消えたらBGM・環境音のどちらが消えたかと経過時間を控える。アプリに戻ると曲が途中から戻るか、先頭からかも確認。ロック画面のカードは元から出ないため前後比較に使わない。通知欄で正常時に操作が出る場合は、通知欄だけ前後比較の補助に使える。
3. BGMのみ・環境音のみで同じ操作を各1回試す。BGMが一時停止すると環境音は一緒に止まるが、その監視処理に対称な環境音の再開はない。片方だけ戻らない場合はこの経路を優先し、両方が消える場合は再生サービスの状態を先に追う。動く背景オフで再現しない場合はオンでも比較する。
4. 合格条件：ロック・アプリ切替で途切れない。一時割り込み後は停止前に流れていた音だけ戻る。手動で停止した場合はアプリを開き直しても勝手に鳴らない。集中タイマーの記録は一度だけ保存される。

- 12/15の追加情報：裏でBGM・環境音が両方止まり、アプリを開くと戻る。環境音だけの自動再開漏れより、BGM側が止まるきっかけと、音の出力／メディア再生サービスが裏で継続しているかの確認を優先。ロックだけと他アプリ切替を分け、再現時にアプリを戻す前後の再生状態、再生位置、割り込みイベントを比較。カード表示の変更は[別PR #52](https://github.com/shokiogawa/focus_app/pull/52)で、今回の原因確定や修正には数えない。

## 12/15追記：Androidの36は同じ番号の別ビルド

- Google Play用の旧署名済みAAB：versionCode **36**、`0271d0f30b2a1bb6e8cd15d1525335fcea5a1a61`、[署名検証の実行](https://github.com/shokiogawa/focus_app/actions/runs/49116041502)。新しい風景ループ9本のmain反映より前。Playへの登録は未確認。
- Firebaseテスト用APK：versionCode **36**、`64f6a1aea391de57f69f10441fedc4359ada6a7a`、[配信成功の実行](https://github.com/shokiogawa/focus_app/actions/runs/49417654189)。新しい風景ループ9本を含む。実機再生は未確認。
- 次の提出候補は最新の承認対象コミットを固定し、その時点のテスト・ストア番号双方を確認して、上回るversionCodeを使用する。

## 12/16：ロック画面の再生カード

- Androidのロック画面に風景名と再生・一時停止・停止を出す実装は [PR #52](https://github.com/shokiogawa/focus_app/pull/52) に用意済み。[CI](https://github.com/shokiogawa/focus_app/actions/runs/49417284586) は解析・テストと両OSビルドが成功。音切れの修正は含まない。
- 所有者から再生カードの実装依頼を再確認。mainマージとFirebase配信は未実施。次は承認後に最新mainとのCIを確認し、カード入りテスト版でロック画面の表示、再生・一時停止・停止をAndroid実機で確認する。音切れの再現確認は別項目のまま。
- 12/16 08:20 JST：所有者がアプリ側PR #52のみmainマージ・Android Firebaseテスト配信を承認。mainへ [ddf092c](https://github.com/shokiogawa/focus_app/commit/ddf092c1529486ccb92ae863e0e7bb09056cb5ad) としてマージ済み。配信結果は未確認。ストア提出なし。
- マージ後に [Android Firebaseテスト配信](https://github.com/shokiogawa/focus_app/actions/runs/49672779182) と [main CI](https://github.com/shokiogawa/focus_app/actions/runs/49672780108) が開始。配信成功後にビルド番号と実機確認結果を記録する。
- 12/16 08:30 JST：Androidテスト版37の初回ビルドはMaven CentralのHTTP 429で失敗し、Firebase配信ステップには到達せず。同じ配信実行の失敗ジョブを1回再実行。結果待ち。
- 12/16 09:00 JST確認：同じ実行の再試行で [Android Firebaseテスト版37](https://github.com/shokiogawa/focus_app/actions/runs/49672779182) の配信ステップが成功。対象mainは `ddf092c1529486ccb92ae863e0e7bb09056cb5ad`。別のmain CIでは解析・テスト・iOSビルド成功、Androidビルドは初回失敗の記録が残る。音切れ修正やストア提出は含まない。次はAndroid実機で音を流してロックし、風景名・再生／一時停止／停止を確認する。

## 12/16 夜：提出候補とテスト用ビルドの区別

- [main CIのAndroidジョブ](https://github.com/shokiogawa/focus_app/actions/runs/49672780108/job/153001862335) の失敗はGradleの依存取得時のMaven Central HTTP 429。同一コミットのFirebase用APKはビルド・配信とも成功。main CIも全件成功とは扱わない。
- [旧iOS署名実行](https://github.com/shokiogawa/focus_app/actions/runs/49116039981) は `0271d0f` で所有者承認待ち。風景動画9本と再生カードの反映前のため、承認しても署名経路の検証用であり、最新版の提出候補ではない。提出用は公開範囲を確定した新しいコミットから署名する。[GitHubの承認待ち上限](https://docs.github.com/en/actions/reference/limits) は30日。
- Google Playの [内部アプリ共有](https://support.google.com/googleplay/android-developer/answer/9844679?hl=ja) は専用証明書で再署名するため、Play配布版への上書き移行の検証には使わない。Firebase APKとPlayのアプリ署名証明書を照合し、内部テストトラック等で予備端末のダミー記録が残るか確認。既存記録のある端末ではアンインストールしない。

## 12/16 夜：音切れの再発と修正候補

- 再生カードのテスト配信後も音切れが起きるとの報告。端末のビルド番号・収録シーン・発生時の操作は未確認。元の音切れの原因は断定しない。
- [修正PR #53](https://github.com/shokiogawa/focus_app/pull/53)：手動の再生意思とOSの一時割り込みを分け、主音声の再開に環境音を追従させる。手動停止や出力先の切断後に勝手に再開しないことをユニットテストで検証する。mainマージ・配信なし。CI結果と実機での再現／修正確認は別に記録する。
- 12/16 22:16 JST：[PR #53のCI](https://github.com/shokiogawa/focus_app/actions/runs/49799774411) で解析・ユニットテスト、Android/iOSビルド、同梱BGM検証が全て成功。実機の音切れは未検証。次は承認後にmainマージ・Androidテスト配信し、画面ロック、アプリ切替、一時割り込みと手動停止を分けて実機確認する。
- 12/16 22:23 JST：所有者が音切れ対策PR #53のみmainマージとAndroid Firebaseテスト配信を承認。[mainへ反映](https://github.com/shokiogawa/focus_app/commit/6450c7ad254e647fef16269f696e6c56cbae478e)、配信結果は確認中。ストア操作なし。
- 12/16 22:35 JST確認：[Android Firebaseテスト版38](https://github.com/shokiogawa/focus_app/actions/runs/49806978384) は初回で配信成功。対象main `6450c7ad254e647fef16269f696e6c56cbae478e`。[main CI](https://github.com/shokiogawa/focus_app/actions/runs/49806978815) は解析・テスト、Androidビルド、BGM検証が成功し、確認時点でiOSは待機中。ストア提出なし。次はAndroid実機でBGM・環境音を流したまま画面ロックとアプリ切替をそれぞれ確認し、元の音切れが解消したかを判定する。

## 12/17 朝：ストア向け再ビルド前の確認

- 最新mainは音切れ対策入り `6450c7a`。[Firebase版38](https://github.com/shokiogawa/focus_app/actions/runs/49806978384) は配信済み、実機の音切れ再確認は未完了。[同じmainのCI](https://github.com/shokiogawa/focus_app/actions/runs/49806978815) は解析・テスト、AndroidとBGM検証が成功。iOSジョブはキャンセルでビルド結果なし。PR側のiOS成功とmainの結果は分ける。
- Android：[旧署名実行](https://github.com/shokiogawa/focus_app/actions/runs/49116041502) の専用ワークフローは `STORE_VERSION_CODE: 36` に固定。単純な再実行では最新版・新しい番号にならない。最新候補のコミットを固定し、現在のテスト版38とPlayに登録済みの番号を確認して上回る番号を入力し、署名後に実AABの番号を確認する。
- iOS：[承認待ちの署名実行](https://github.com/shokiogawa/focus_app/actions/runs/49116039981) は旧版 `0271d0f`。初回提出用には流用せず、公開範囲と対象コミットが決まったら新しい候補の未署名ビルド、署名、実機確認を分けて進める。ストア・署名設定は未変更。

## 12/17 朝：背景再生で再発、診断用テストを準備

- バックグラウンド再生で引き続き音切れが起きるとの報告。再生カードは最初から出ていない可能性があり、音切れの前後比較には使わない。端末のビルド番号、再現操作、主音声と環境音の実際の停止条件は未確認。
- [診断PR #54](https://github.com/shokiogawa/focus_app/pull/54)：Firebase用Androidビルドのみ、設定画面から前面／背景切替・両音声の状態・OSの割り込みなどの短いログをコピーできる。端末メモリのみ、自動送信なし。再生動作は変えない。CI確認中、main反映・配信は未実施。ログに割り込みがなければ、次に再生サービスの維持と映像の有無を切り分ける。
- 12/17 08:18 JST：[診断PR #54のCI](https://github.com/shokiogawa/focus_app/actions/runs/49928284234) で解析・テスト、Android/iOSビルド、BGM検証が成功。診断版のmainマージとFirebase配信は承認待ち。実機で音が切れた後、設定から手動でログをコピーして原因を切り分ける。ストア作業なし。

## 12/18 朝：診断版の配信判定と実機での切り分け

- [Firebase版38の配信ジョブ](https://github.com/shokiogawa/focus_app/actions/runs/49806978384/job/153453566965) で番号38のAPK作成・配信成功を再確認。これは修正候補 #53 まで。診断ボタンは含まない。[診断PR #54](https://github.com/shokiogawa/focus_app/pull/54) は同じCI成功済みコミットで未マージ。配信承認待ち。ストア提出なし。
- ビルド時に生成されるAndroid設定の[スクリプト](https://github.com/shokiogawa/focus_app/blob/6450c7ad254e647fef16269f696e6c56cbae478e/scripts/configure_background_audio.py) では、`mediaPlayback` サービスと `WAKE_LOCK` / フォアグラウンド再生の権限を指定済み。設定の存在は、配布APKでの実行状態や再生カード表示を証明しない。
- 次回テスト配信後：更新したビルド番号と「音声の診断ログをコピー」ボタンを確認。同じ風景・出力先でBGMと環境音を流し、①画面ロック、②ロックせずホーム画面へ、を別々に試す。音が切れたら再生操作や強制終了をせずにアプリに戻り、直後にログをコピー。ログと一緒に①/②、だいたいの秒数、両方か片方かを控える。再生カードの有無は別項目。再現しなければ未再現として記録し、直ったとは判定しない。
- ログの読み方：割り込み・出力切替があればそのイベントを起点に調べる。両音声の状態・位置が動いているのに聴こえない場合は、再生位置を発音の証拠にせず、出力経路を確認する。状態・位置も止まり、割り込み記録がなければ、風景の動きをオフにした同条件と比較し、再生サービスの継続を次に確認する。ログが空ならアプリの再起動有無も確認する。
- 12/18 08:10 JST：音切れが再発。所有者の承認を受け、診断用の [PR #54](https://github.com/shokiogawa/focus_app/pull/54) のみ [mainへマージ](https://github.com/shokiogawa/focus_app/commit/2ba8f9611f943951a42d3ec5be84396919d16f7e)。AndroidのFirebase配信結果待ち。ストア操作なし。
- 12/18 08:47 JST確認：[Android診断版39](https://github.com/shokiogawa/focus_app/actions/runs/50180454943) のAPKビルド（診断フラグ有効）とFirebase配信が成功。次はFirebase App Testerで版39へ更新し、音切れ後は強制終了せずアプリに戻って設定から診断ログをコピーする。実機での原因確認・修正・ストア提出は未実施。
- 12/18 夜：バックグラウンドで一定時間後に止まるとの報告。ループの境目が仮説。診断版39の [再生コード](https://github.com/shokiogawa/focus_app/blob/2ba8f9611f943951a42d3ec5be84396919d16f7e/lib/features/audio/data/bgm_player.dart#L134-L152) では主音源・併用環境音とも `LoopMode.one` を明示。設定漏れは見つからず、実機のループ失敗は未確認。風景名と再生開始からの経過時間をもとに音源の長さと照合し、診断ログの completed・割り込み・出力切替を確認する。コールバックのない区間は無音や継続再生の証拠にしない。
- 12/19：診断ログを確認。主音源・環境音とも再生開始まで確認できたが、背景移行、停止、割り込み、エラー、ループ境目を示す記録なし。停止直後に取得したものか、対象の風景と再生開始から停止までの概算を確認し、音源の長さと照合する。生ログは転記しない。
- 12/19：追加ログで、バックグラウンド移行約59秒後、再生位置約93秒で `interruption:unknown/true`。直後1〜2msで両音源を一時停止する現行コードと一致し、復帰後も停止。直前の両音源は ready/playing。環境音位置の巻き戻り相当は観測したが、聴こえていたことは証明しない。この停止はループ終了イベントではなく、Android音声フォーカス喪失に対する処理。フォーカスを失ったきっかけや他の停止事例は未特定。画面ロックのみか他アプリ操作かを確認し、必要なら再現中の端末側フォーカス履歴で取得元を確認する。フォーカス喪失の無視・強制再開は行わない。生ログは転記しない。

## 12/19 朝：診断版39と同じmainのビルドを確認

- [main CI](https://github.com/shokiogawa/focus_app/actions/runs/50180455891)：診断版39と同じ `2ba8f96` で解析・テスト、Android/iOSビルド、BGM検証が成功。旧mainで未確認だったiOSビルドは今回のmainで確認できたが、`--no-codesign` のため提出用IPAではない。本番署名・審査提出なし。
- Android音切れの次の確認は、同じ風景・音の出力先を使い、①画面ロックのみ、②ホームに戻るのみ、③別アプリで意図的に音を鳴らす対照、を別々に行う。①②で再現した場合は、許可済みの検証端末で再現直後の音声フォーカス履歴を確認し、要求元が別アプリ・同一アプリ・特定不能のどれかを記録する。履歴の生データは共有しない。③は割り込み時の正常停止と区別し、未再現は修正済みと扱わない。

## Google Play提出前：アカウント条件を確認

- [新規個人アカウントのテスト要件](https://support.google.com/googleplay/android-developer/answer/14151465) は、2023年11月13日より後に作成した個人デベロッパーアカウントが対象。基準日より前に利用していたアカウントがあるため、Natsumoriが同じアカウントか、対象アプリのダッシュボードで「製品版（Production）」が利用可能かを先に確認する。未確認のまま12人・連続14日を公開日程に組み込まない。
- Play Consoleで、アカウントの利用停止に関する通知と未完了タスクを確認する。[取引業者ステータスの申告](https://support.google.com/googleplay/android-developer/answer/17594752?hl=ja) は本人確認とは別で、日本のみの配信でも既存の対象アカウントは2027年2月1日までに必要。完了状況と区分は所有者が画面で確認する。ストア・アカウント設定は未変更。
- 12/19 10:31 JST：端末操作なしで止まるとの再報告。追加ログの背景区間は約35秒と103秒。音声フォーカス喪失、出力切替、停止命令、`completed` は記録なし。復帰直後に主音源の推定位置が約4秒戻って `buffering`→`ready`、環境音も復帰後にバッファ待ち。アプリ状態上の待ちは約20ms以内で、実際に聴こえなかった時間や原因はこのログから確定できない。前回のフォーカス喪失だけでは説明できない事象として扱う。次は同じ風景・出力先で「風景の動き」オフの単独比較。再現する場合は端末の再生サービス・実再生状態を確認し、設定やコードを推測で変えない。
- 12/19 10:34 JST：風景の動きオフの比較でも停止が報告された。追加ログでは約55秒の背景区間の前後で主音源位置が約141秒→16秒、環境音約47秒→8秒と巻き戻る（ループと整合するが可聴出力は未確認）。別の約120秒の背景区間でもフォーカス喪失や停止命令なし。復帰時の短いバッファ待ちと、主音源に連動した環境音一時停止は確認。映像オフだけでは解消しない。このログの範囲でフォーカス対策やループ設定の変更はしない。
- 次の実機確認：検証端末で版39を起動し、映像オフ・同一音源/出力先、2分以上の画面ロックのみ。止まった時点でアプリを開く前に、接続済み端末で再生サービスのフォアグラウンド状態、メディアセッション、音声出力・フォーカス状態を確認する。サービス・音声出力の差を分類してから修正を選ぶ。端末の出力全文は公開せず、アプリと該当時点の状態だけをまとめる。
- 12/19 10:36 JST：追加ログでバックグラウンド中にもBGMのバッファ待ちがあり、その直後に現行ロジックが環境音を止めることを確認。フォーカス喪失は記録なし。[PR #55](https://github.com/shokiogawa/focus_app/pull/55) では再生意図が続くBGMのバッファ待ちに限り再生中の環境音を維持し、新規開始・手動停止・OS割り込みの条件は維持。回帰テスト追加、CI確認中。BGM自体のバッファ待ちの原因と実機での改善は未確認。main反映・配信なし。
- 12/19 10:37 JST：所有者がPR #55のみmainへのマージを承認。[CI](https://github.com/shokiogawa/focus_app/actions/runs/50426342174) 成功後に同じ差分を反映する。手動配信・本番提出は対象外。
- 12/19 10:46 JST：[PR #55のCI](https://github.com/shokiogawa/focus_app/actions/runs/50426342174) は全4件成功。承認された差分を [mainへマージ](https://github.com/shokiogawa/focus_app/commit/bb04a55a072620b175b918e25726dae491f4d39d)。BGM待ちに伴う環境音停止の対策のみ。自動テスト配信を確認中。本番提出・BGM自体の原因解消なし。
- 12/19 10:54 JST確認：[Androidテスト版40](https://github.com/shokiogawa/focus_app/actions/runs/50427398792) は診断フラグ有効でAPK作成、Firebase配信成功。対象main `bb04a55`。環境音の連動停止対策のみ。BGM自体の途切れと実機での改善は未確認。ストア操作なし。
- 12/19 追加確認：診断ログの `AudioPlayer.position` は、[just_audioの `_getPositionFor` 実装](https://github.com/ryanheise/just_audio/blob/just_audio-v0.10.6/just_audio/lib/just_audio.dart#L671-L683) で、再生中・readyでは直近のイベント位置から経過時間を足した推定、bufferingでは直近のイベント位置を返す。復帰時の4〜6秒の位置差は表示推定の補正で説明でき、巻き戻りや無音の長さの証拠にはしない。版40の実機ではまずスピーカー出力を直接観測し、再現した場合にプレーヤーのイベント位置と推定位置、Android側の再生状態を照合する。出力の比較には検証音を使い、録音や端末ログの全文は公開しない。

## 12/20 朝：版40と本番候補を分けて検証

- [版40のmain CI](https://github.com/shokiogawa/focus_app/actions/runs/50427399398) は `bb04a55` で解析・テスト、Android/iOSビルド、BGM検証がすべて成功。iOSは未署名。Androidは [Firebase APK 40](https://github.com/shokiogawa/focus_app/actions/runs/50427398792) の配信成功と、Play向け署名済みAABを分ける。実機でのBGM改善は未確認。
- [旧Android署名ワークフロー](https://github.com/shokiogawa/focus_app/blob/store-signing/natumori-android/.github/workflows/android-private-store-bundle.yml) は番号36固定で、現在のアプリ差分を取り込まないまま再実行しても候補にならない。次の候補は承認対象SHAを固定し、テスト版40とPlay Consoleの既存最大番号をどちらも上回る番号を採用する。ビルド後に署名・パッケージ名・実番号・同梱BGMを確認する。Firebase版だけが診断フラグを明示的に有効にしており、提出候補では有効化せず、端末上で「音声の診断ログをコピー」が表示されないことも確認する。未署名iOSのCI成功を提出可能とは扱わない。署名・配信・ストア設定は未変更。
- 12/20 13:58 JST：版40の実機確認を案内した後、BGMは途切れず環境音だけが途切れると報告（版番号の直接確認は未実施）。[版40のコード](https://github.com/shokiogawa/focus_app/blob/bb04a55a072620b175b918e25726dae491f4d39d/lib/features/audio/data/bgm_player.dart) では環境音プレーヤーに個別の状態・エラーログがある。環境音の `buffering`・`idle`・`ambient_error` が記録される場合と、`playing/ready` のまま聴こえない場合を区別する。風景名と、環境音が消えた直後のログを確認するまでは原因やBGM全般の改善を断定しない。

## 12/21 朝：環境音素材と2系統再生の切り分け

- 版40の[素材選択](https://github.com/shokiogawa/focus_app/blob/bb04a55a072620b175b918e25726dae491f4d39d/lib/features/audio/application/bgm_controller.dart)は風景ごとのM4Aを優先し、なければ同名WAV。Firebaseの[ビルド準備](https://github.com/shokiogawa/focus_app/blob/bb04a55a072620b175b918e25726dae491f4d39d/.github/workflows/android-distribute.yml)は[プレビュー音生成](https://github.com/shokiogawa/focus_app/blob/bb04a55a072620b175b918e25726dae491f4d39d/scripts/generate_preview_audio.py)を実行し、田んぼ・夏祭り・夜の自習に既存WAVを上書きせず48秒の予備音源を作る。発生風景と実際に選ばれたファイルは未確認。所要時間だけでループ不具合と断定しない。
- 次は発生した風景と実収録ファイルを照合し、素材の末尾と先頭をつないで無音や段差を確認。素材が正常でログも決め手にならない場合、同じ環境音素材を副プレーヤーで鳴らす場合とBGMなしで主プレーヤーに載せる場合を、同じ端末・出力先で比較する。BGMの音量をゼロにするだけでは同じ比較にならない。自然再発時のログ待ち、修正やストア提出は行っていない。

## 12/22 朝：環境音単独停止時の処理と版40の検証範囲

- [版40の再生コード](https://github.com/shokiogawa/focus_app/blob/bb04a55a072620b175b918e25726dae491f4d39d/lib/features/audio/data/bgm_player.dart#L36-L70)では、環境音の状態変化は診断に記録し、エラーは上位に通知するが、環境音の状態変化だけを受けた再開処理はない。通常の追従判断は主音源の状態通知で行う。次のログで主音源が `ready/true` のまま環境音だけ `false`・`idle`・エラーになるなら再開経路を確認。環境音も `ready/true` のまま聴こえないなら、再開処理を足す前に素材と端末の実出力を確認する。手動停止やOS割り込みは従来どおり尊重する。
- [版40の配信ジョブ](https://github.com/shokiogawa/focus_app/actions/runs/50427398792)はビルド・配信成功。Actionsに版40の保存APKはないため、配信成功だけで同梱環境音の確認済みとはしない。既存のFirebase配信APKを入手できる場合は対象風景のM4A/WAVと無音部分を確認する。ソース修正・マージ・再配信・ストア提出なし。

## 12/22〜25：環境音の切り分けとPlay審査対策

- 12/22 夜：版40の9種類のM4A音源をGitのblobと照合してデコード。全て再生可能・-55dB以下が0.3秒以上続く無音区間は検出なし（末尾2秒と先頭2秒の連結部も同様）。実機の音切れ原因を特定したわけではなく、同梱ファイルと端末出力は未確認。
- 12/24：現行の状態変更ログは、再生状態が変わらないループ境界を記録しない可能性がある。ネイティブの再生位置・ループイベントを診断ログで観測し、実出力と照らす案を整理。BGMは途切れず環境音のみ途切れるという報告を前提に、実機検証を継続。
- 12/25 朝：[Google Playのフォアグラウンドサービス要件](https://support.google.com/googleplay/android-developer/answer/13392821?hl=ja)では、mediaPlaybackはユーザーが開始する再生が対象で、アプリ起動時の自動再生は対象外。現行実装では起動時にplaying=trueのため、公開前に修正する。
- 12/25 16:53 JST：所有者より対応指示。現行mainを基点とする [focus_app PR #56](https://github.com/shokiogawa/focus_app/pull/56) を作成。起動直後は音声停止、明示的な再生で開始、風景選択時は再生・停止の状態を維持する。音声ボタンのツールチップ、回帰テスト、仕様・実機確認手順を追加。CI結果待ち。mainマージ、Firebase配信、Google Playへの提出は別途承認が必要。
- 審査前に対象SDK・manifest・署名済みAABの実際の挙動、Play ConsoleのmediaPlayback申告を照合する。動画は起動時無音→明示再生→ホーム/ロック画面で継続→カードの停止操作→停止中の風景切替を実機で撮影。不要なFGSが残らないことも確認する。環境音の既存の音切れは別件として実機結果を追跡する。

- 12/25 17:15 JST：[PR #56のCI](https://github.com/shokiogawa/focus_app/actions/runs/51751015892) は4ジョブ（非公開BGM検証、Flutter analyze/test、Android release、iOS unsigned release）全て成功。head ae896bfのmain向けPRはマージ可能。未マージ・未配信・実機未検証・ストア未提出。次はmainマージ・テスト配信の承認を得て、実機で審査用の挙動を確認する。

- 12/25 19:23 JST：所有者がPR #56のmainマージとAndroid Firebaseテスト配信を承認。PRのheadとCI成功を再確認し、squash merge `52a25895316c8c53effb76cd843291a153e43508` を確認。main pushの[CI](https://github.com/shokiogawa/focus_app/actions/runs/51770029493)・[Android配信版41](https://github.com/shokiogawa/focus_app/actions/runs/51770029222)が起動。結果待ち。実機での自動再生廃止と環境音の確認、ストア申告・提出は未実施。

- 12/25 19:45 JST：[main CI](https://github.com/shokiogawa/focus_app/actions/runs/51770029493) 全4ジョブ成功。 [Androidテスト版41](https://github.com/shokiogawa/focus_app/actions/runs/51770029222) はFlutter analyze/test、release APK（診断フラグ付き・build-number 41）、非公開BGM取得、Distribute Androidの全ステップ成功。実機で起動無音・再生ボタン・停止中風景切替・ロック画面継続を確認する。環境音単独の途切れは未解決。iOSは未署名CIのみ成功。ストア提出・公開なし。

## 12/25 23:35 JST：本番リリースへ進む依頼

- 所有者からバックグラウンド再生は良さそうだったとの実機報告、本番リリースを希望。検証時間・風景・版番号および起動無音、停止、割込み、記録保持など全項目は未確認。テスト版41（main `52a2589`）を基準に候補を更新する。
- Android/iOS署名ブランチは双方 `0271d0f` で、最新版mainから6コミット遅れ・署名差分2コミット先行。旧Android AAB 36・旧iOS承認待ちの再実行は今回の候補として扱わない。署名設定を保持し、正式候補mainを取り込む。Android版番号はFirebase 41とPlay既存最大値を上回ること、iOSはApp Store Connectの既存最大値を上回ることを確認。
- main上の `summer_map_page.dart`（480/980円、購入ボタン）、`settings_page.dart`（デモ購入表示）に未実装決済の表示が残ることを再確認。広告・実課金なしの初版として誤認させないUIにするか、実決済実装後に公開するかを所有者に確認中。費用・公開・mainマージ・署名環境レビュー・ストア提出の個別承認は別。
- 公式資料を再確認：[Playの新規個人アカウント要件](https://support.google.com/googleplay/android-developer/answer/14151465)、[Appleのビルドアップロード](https://developer.apple.com/jp/help/app-store-connect/manage-builds/upload-builds/)、[Eleven Music利用条件](https://elevenlabs.io/music-terms)。8曲の生成時プラン・対象素材の対応、ストアアカウント側の現在の資格・番号・申告、iOS実機確認は残る。未署名/未提出。

- 12/25 23:39 JST：経営者が「無料で先にリリース（おすすめ）」を選択。初版は広告なし・実課金なし。現行mainで全9風景にアクセス可能な仕様と既存記録・音声制御を維持し、画面からデモ購入・価格・仮広告枠と購入画面への導線を除去。
- 12/25 23:41 JST：[focus_app PR #57](https://github.com/shokiogawa/focus_app/pull/57)（head `7344c8d`）を作成。v1.0.0に更新、無料リリースの仕様書を追加、設定のサンプル表記を除去。既存デモ永続化キーは温存。CI [51801264157](https://github.com/shokiogawa/focus_app/actions/runs/51801264157) の結果待ち。mainマージ・Firebaseテスト配信、署名・ストアアップロード・公開は未実施。CI成功後に経営者承認を確認する。 

- 12/26 00:03 JST：所有者が「do it」と回答。PR #57（head `7344c8d`）のCI全成功確認後のmainマージとFirebaseテスト配信を承認。CI初回は解析/テスト・Android・BGM検証が成功、iOSビルドのみcancelled（ログ取得不可、原因未確認）。同じheadのiOSジョブを再実行した。全ジョブ成功確認前のマージ・署名・ストア提出なし。

- 12/26 00:21 JST：同一headの [PR #57 CI再実行](https://github.com/shokiogawa/focus_app/actions/runs/51801264157) が全4ジョブ成功（iOSは未署名）。承認済みhead `7344c8d00c3a29684a3f917ff81702e5c2496d72`・mergeableを確認し、squash merge `21b240aa4b60845ce5aaa78fcc0fed6cb8e7f16c` 成功。main CIおよびAndroid Firebase配信結果を追跡中。本番署名・ストア提出は未実施。

- 12/26 00:51 JST：先ほどマージした無料版1.0.0（main `21b240a`）の [main CI](https://github.com/shokiogawa/focus_app/actions/runs/51806305666) 全4ジョブ成功、[Android Firebaseテスト配信版42](https://github.com/shokiogawa/focus_app/actions/runs/51806305274) もAPKビルド（build-number 42・診断有効）とDistribute Androidステップ成功。実機では起動時無音、背景再生、全9風景、タイマー・記録、仮課金・広告非表示を確認する。次工程は署名用ブランチの最新版取込とバージョン確認、署名環境承認、ストア申告・提出。iOS CIは未署名、本番公開なし。


## 12/26 朝：署名候補の具体化（準備のみ）

- 対象固定：無料版 v1.0.0、ソース `21b240aa4b60845ce5aaa78fcc0fed6cb8e7f16c`、両OS `com.shokiogawa.focusapp`。[CI](https://github.com/shokiogawa/focus_app/actions/runs/51806305666) と [Android版42](https://github.com/shokiogawa/focus_app/actions/runs/51806305274) の成功を照合。
- [Android署名ブランチ比較](https://github.com/shokiogawa/focus_app/compare/main...store-signing/natumori-android)・[iOS署名ブランチ比較](https://github.com/shokiogawa/focus_app/compare/main...ios-signing/natumori-store)：両方ともmainの7コミット遅れ、署名専用2コミット先行。差分は署名workflow 2本と検証・非公開転送script 2本のみ。旧ブランチを直接再ビルドしない。
- 変更案（本体ソースは変更しない）：最新版mainに上記4ファイルを取り込み、Android `STORE_VERSION_CODE` を43以上（Play上の最大値も確認）、バージョン名1.0.0・code一致・API・パッケージを署名後に検証。iOSの `GITHUB_RUN_NUMBER` 依存は明示した `STORE_BUILD_NUMBER` に変更（App Store Connectのアップロード済み番号を確認して確定）。`flutter build ios --config-only` に渡し、署名後Info.plistの `CFBundleShortVersionString`=1.0.0と `CFBundleVersion`=指定番号を照合する。通常CIと同じ環境音準備処理も照合し、必要な `generate_preview_audio.py` を署名workflowに入れる。
- 受入：対象mainとの差分が署名用4ファイルに限定され、既存のprotected Environment・専用ブランチ・所有者レビュー、非公開受取先とSHA256/サイズ検証を維持。旧iOS実行は承認しない。署名対象SHA、番号、受取先を明示し、承認後に専用ブランチを更新・署名。Play/App Storeアプリレコードや使用済み番号、8曲の権利確認と実機検証は残る。署名・アップロード・審査・公開は未実施。


## 12/27 朝：署名検証の具体的な不足と回帰条件

- 最新main `21b240a` を再確認。旧Androidの署名確認は署名の存在・code・package・target API・BGMまでで、版名と想定アップロード証明書の照合がない。旧iOSは署名・プロファイル・bundle ID・BGMまでで、IPAの実際の版名・番号を検査しない。iOS署名workflowでは通常CIの環境音準備処理を省略している。private配布先の可視性だけでは所有者以外のアクセス不可を証明できない。
- [12/27プロジェクト日報](../../../projects/natsumori/reports/2026-12-27.md) に具体的なCodex向け回帰条件・実機確認項目を記録。開発係は通常の非署名作業ブランチで修正候補を作り、版名・番号・証明書・素材の不一致で配布前に停止することを検証する。既存の署名専用ブランチ、保護環境、承認ゲートは変更しない。候補SHA、番号、受取先を経営者に提示して承認後に署名。ストア提出は別途承認。アプリコード・ストア操作は未変更。


## 12/31 朝：旧Store release candidate経路の再点検
- [12/31日報](../../../projects/natsumori/reports/2026-12-31.md) 参照。無料版main 21b240a、CI全4ジョブ、Android42 Firebase配信、Drive同期の成功を照合。新しいストア署名・公開は未確認。
- mainの旧Store release candidate workflowはrun number依存・公開repoのActions artifactへ署名AABを置く構成。所有者限定受け取りを満たさない可能性があるため実行しない。専用署名環境を使い、通常作業ブランチで旧経路の安全な停止案・runbook修正案をレビューしてから、12/27の受入条件を満たす。
- 次：ストア最大番号、素材利用権、版42実機、候補署名の検証・承認。専用branch push・公開・署名は未実施。
