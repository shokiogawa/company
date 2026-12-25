# プロジェクト台帳

## 現在の事業案件

| 案件 | 専任ディレクター | 主担当候補 |
| --- | --- | --- |
| [natumori（focus_app）](natsumori/README.md) | director_natumori | 開発 |
| [Money Grow](money-grow/README.md) | director_money_grow | 開発 |
| [note](note/README.md) | director_note | マーケティング |
| [Threads](threads/README.md) | director_threads | マーケティング |
| [Instagram](instagram/README.md) | 事業統括／マーケティング | マーケティング |

各案件チームに、専任ディレクターと開発・マーケティング・デザイナーを配置する。

## 新規事業部

[新規事業部](new-business/README.md) は既存案件と別に候補の探索、検証、試作を進める。専任ディレクター、事業企画、エンジニア、デザイナー、マーケティングで構成する。

## 共通開発基盤

[mobile-app-platform](mobile-app-platform/README.md) は複数のアプリを支えるCI基盤。主担当は development。

## 別リポジトリで作業する

1. 管理側で案件台帳、組織ルール、担当定義、必要なSkillを読む。依頼票に管理フォルダと対象リポジトリの絶対パス、基点、編集範囲、受入条件、承認状態を記す。
2. 委譲プロンプトに管理ルールとSkillへのパスを渡し、担当に明示的に読ませる。対象側も実際のGitルートから変更先までの `AGENTS.md`／`AGENTS.override.md` を作業前に確認する。別の作業ディレクトリで起動する場合はそのリポジトリのルールが自動探索される。管理側のルールは明示的に引き継ぐ。
3. 対象固有の実装・検証手順と組織の承認条件を適用する。要求が衝突する場合は対象操作を止め、ディレクターに差し戻す。編集権限が必要な場合は対象を開いたセッションで作業するか、現セッションの許可範囲を確認する。
4. 変更パス、コミットまたは差分、検証結果を管理側のタスクに戻す。

## プロジェクト単位の管理

新しい案件固有のタスク・作業領域・日報・ナレッジは各案件の tasks/、workspace/、reports/、knowledge/ に置く。投稿データは Instagram・Threads の posts/ に分離する。既存の中央チケットや報告は内容と参照関係を確認した上で順次移管し、移管前の正本を変更しない。全事業共通のルール、横断日報、組織共通ナレッジはルート側を維持する。
