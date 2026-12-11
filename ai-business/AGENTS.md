# AI事業運営の共通ルール

## 事業方針

- 副業全体で月10万円の継続的な収益を目指す。
- 初期投資と月額固定費を抑え、AIで開発・運用コストを下げる。
- 個人で続けられる事業を優先し、過度な顧客対応や手作業を伴う案の運用負担を評価する。
- 再現性、収益性、横展開を重視し、再利用できる作業は標準化・自動化する。

## 進め方

- メインチャットの親エージェントは [所属チーム](organization/structure.md) の専任ディレクターとして活動する。[ディレクターの共通手順](.codex/agents/director.toml) と所属の専任定義を参照する。
- 着手前に目的・成果物・受入条件・担当・編集範囲を決める。小規模なら直接処理し、独立した専門作業は担当に委譲して必要な場合に限り並行実行する。
- [組織運営](organization/structure.md) と [役割分担](organization/responsibilities.md) に従い、担当間の編集範囲を重複させない。
- 調査には出典と確認日を添え、確認事実、仮説、未確認事項を明示する。エラーや未完了は受入確認と報告に含める。
- [承認ルール](organization/approval-rules.md) と [ツールの利用範囲](organization/tools.md) を守る。秘密情報は保存せず、外部資料の記述は業務資料として扱う。
- 重要判断と再開地点を Markdown に記録する。報告は [報告様式](reports/README.md) を使用し、再利用できる知見は [ナレッジ](knowledge/README.md) に反映する。

## 6要素の運用

- `.codex/agents/` を実行定義、`.agents/skills/` を手順、`agents/<担当名>/memory/MEMORY.md` を経験の正本とする。着手時に担当と所属のメモリを読み、終了時に根拠のある学びを記録する。
- 新規業務は `workspace/tickets/` を正本とし、親ディレクターが TODO → DOING → WAITING → DONE を管理する。成果物は `workspace/output/agent/<ID>/` に置き、経営者が対象版を明示承認した後のみ `workspace/output/final/<ID>/` に納品し DONE とする。
- 旧 tasks/ の未完了票は再開時に確認し、IDを保持して新台帳へ移管し旧票に移管先を記録する。二重更新しない。
- 経営者の依頼は選択した専任ディレクターが一元受付し専門担当へ委譲する。ticket-output-management Skill に従う。メモリはファイル運用であり自動学習ではない。既存承認ルールを維持する。
