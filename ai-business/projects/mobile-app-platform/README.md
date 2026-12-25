# mobile-app-platform

確認日 2026年12月11日 JST

## 基盤の目的と利用者

**FlutterとExpo／React Nativeの各アプリで繰り返すコード検証を、GitHub Actionsの共通ワークフローにまとめる開発基盤。**

利用者はアプリの開発・保守担当。新しいアプリを始めたときや既存アプリにCIを導入するときに、依存取得、静的検査、テストの設定を毎回書き直す負担を減らす。呼び出し元ではアプリ固有のSDKや準備手順を指定でき、基盤の変更はレビュー済みのコミットまたはタグを選んで採用する。 [基盤README](https://github.com/shokiogawa/mobile-app-platform/blob/main/README.md)・[統合手順](https://github.com/shokiogawa/mobile-app-platform/blob/main/docs/integration.md)

## 利用場面と対応範囲

| 利用場面 | 現在の共通ワークフロー | 呼び出し側の要件 |
| --- | --- | --- |
| FlutterアプリでPRを検証する | Flutterセットアップ、依存取得、静的解析、テスト | アプリで検証済みのFlutterバージョンまたはバージョンファイルを指定。必要なら準備コマンドを渡す。テストがない場合のスキップは明示設定 |
| Expo／React NativeアプリでPRを検証する | Nodeセットアップ、`npm ci`、lint、型チェック、テスト | `package-lock.json` と対応するnpmスクリプトが必要。基盤側のNode既定値は22 |

両ワークフローは `workflow_call` で利用でき、共通側のGitHub権限は `contents: read`。統合例では読み方を示すために `@main` を使っているが、実運用の参照はレビュー済みSHAまたはタグに固定する。 [Flutter CI](https://github.com/shokiogawa/mobile-app-platform/blob/main/.github/workflows/flutter-ci.yml)・[React Native CI](https://github.com/shokiogawa/mobile-app-platform/blob/main/.github/workflows/react-native-ci.yml)・[統合手順](https://github.com/shokiogawa/mobile-app-platform/blob/main/docs/integration.md)

## 配布との境界と導入状況

- 現在の基盤の範囲はCI。Androidの署名付きAPK／AAB、iOSの署名付きIPA、Firebase・Google Play・TestFlight・App Storeへの配布は別段階のロードマップにある。基盤の公開リポジトリには配布用の認証情報を置かず、署名やAPIの秘密情報は各アプリのSecretsで管理する。
- natumoriとMoney Growは共通化の候補。両案件で基盤を採用済みという証跡は未確認。まず既存CIと共通CIの対象コマンド・SDK・成果物を比較し、同じ条件での実行結果を照合する。
- 開発担当AIが基盤を管理する。ローカル作業場所は未確認。収益化の実績は未確認で、運用効果の候補は採用アプリ数、アプリ追加時のCI整備時間、複数アプリでの設定保守時間。
- 正本は [mobile-app-platformリポジトリ](https://github.com/shokiogawa/mobile-app-platform)。 [配布ロードマップ](https://github.com/shokiogawa/mobile-app-platform/blob/main/docs/integration.md#delivery-roadmap)

## プロジェクト内の管理

- [タスク](tasks/README.md)
- [作業領域](workspace/README.md)
- [レポート](reports/README.md)
- [ナレッジ](knowledge/README.md)
