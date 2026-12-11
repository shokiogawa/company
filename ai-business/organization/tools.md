# ツールの利用範囲

2026-12-11 JST、このデスクトップチャットで確認。GitHubはリポジトリ一覧とファイル取得、Google DriveとGmailは接続プロフィール、Figmaは認証済みアカウント、ElevenLabsはエージェント一覧の読み取りに成功。Web検索で公式資料を取得した。

CLIの `codex mcp list --json` では `app_store_connect`、`google_play_console`、`cua_repl`、`node_repl` が有効表示。 `codex_app` と `computer-use` は無効表示。CLI側の接続成功と新規デスクトップセッションでの各コネクタの継承は未確認。起動時に必要なツールだけを発見し、利用不可の場合は既存ローカル資料や許可済みの取得経路で代替する。

| 役割 | 必要な場面で使うツール |
| --- | --- |
| director | ローカル台帳、サブエージェント、案件確認用のGitHub・Drive、承認された業務に必要なGmail |
| development | ローカルファイル・Git・テスト、GitHub、公式仕様のWeb検索、設計参照のFigma、該当アプリのストア読み取り |
| marketing | 原稿・素材のローカル作業、Web、承認済み資料のDrive・Figma、素材制作のElevenLabs、ASOのストア読み取り |
| business_research | ローカル資料、Web、対象資料に限ったDrive・GitHubの読み取り |
| designer | ローカルの画像とSVG、案件別ギャラリー。画像生成・Figmaは接続と承認範囲を確認できるセッションで利用 |

ツールの技術的な隔離は親セッション側で行う。自己管理MCPでは親の `mcp_servers.<id>.enabled_tools` で必要な操作に絞れる。デスクトップのコネクタは利用できるセッションとアカウント権限を確認する。トークンやAPIキーは設定済みの認証機構を利用し、台帳やGitに転記しない。
