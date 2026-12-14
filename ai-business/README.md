# AI事業運営

## 始め方

Codexデスクトップではこの `ai-business` 自体をプロジェクトフォルダとして開き、新しいチャットを開始する。CLIでも同じフォルダを作業ディレクトリにする。信頼設定が必要な場合は内容を確認したうえでプロジェクト設定を有効にする。

> AIディレクターとして、Natsumoriの集客課題を一つ選び、担当AIに必要な調査を委譲してください。成果物は施策案と検証指標です。公開や購入はせず、タスクと結果を記録してください。

[案件台帳](projects/README.md)で所属を選び、メインチャットではその案件または新規事業部の専任ディレクターとして指揮を執る。専任定義と各職種の共通定義は `.codex/agents/` に置く。担当は所属のディレクターに報告する。小さな作業はディレクターだけで完結できる。

## 作業の進め方

- 着手前に [案件台帳](projects/README.md)、[チケット](workspace/tickets/README.md)、関連する承認・前回の結果を確認する。未マージの記録がある場合は、開いているPRも見てから既存チケットを引き継ぐ。
- 作業中に方針、確認結果、詰まり、次にやることが変わったら、既存チケットを更新する。日報は要点と根拠へのリンクだけ。アプリ側のコード・CI・配信は各アプリのリポジトリを正とし、ここから参照する。
- 進捗を更新しても、[mainへのマージ・外部公開の承認](organization/approval-rules.md)は別。秘密情報は記録しない。

## 管理資料

- [組織と実行フロー](organization/structure.md)
- [担当・権限](organization/responsibilities.md)
- [承認ルール](organization/approval-rules.md)
- [連携ツール](organization/tools.md)
- [事業方針](strategy/business-policy.md)・[目標](strategy/goals.md)・[KPI](strategy/kpi.md)
- [案件台帳](projects/README.md)・[タスク台帳](tasks/README.md)・[報告様式](reports/README.md)・[ナレッジ](knowledge/README.md)
- [委譲の動作確認](reports/daily/2026-12-11.md)

## Codex仕様

`AGENTS.md`、`.codex/agents/*.toml`、`.agents/skills/*/SKILL.md` を使用する。カスタムエージェントの必須項目は `name`、`description`、`developer_instructions`。モデルの指定を省略してセッション設定を使う。メインチャットの役割は `AGENTS.md` で指示する。サブエージェントはセッションのツール設定を引き継ぐため、役割別の利用範囲は運用上の制約として定義している。

[AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [サブエージェント](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Skills](https://learn.chatgpt.com/docs/build-skills) · [設定リファレンス](https://learn.chatgpt.com/docs/config-file/config-reference)

## 6要素による運用

参考：[AI組織の構築ガイド](https://genai-ai.co.jp/ai-kanri/blog/cc-yt-ai-company-codex-99/)。既存の役割とSkillsを維持し、[担当別メモリ](agents/README.md)、[チケット](workspace/tickets/README.md)、[成果物](workspace/output/README.md) を追加。新規業務は workspace/tickets/ に記録し、経営者は waiting/ を確認、承認後は output/final/ を利用する。旧 tasks/ は履歴として保持する。
