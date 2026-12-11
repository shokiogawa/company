---
name: ticket-output-management
description: 業務の発行、進捗、成果物、承認を一貫して管理するときに使う。
---
# チケットと成果物管理

入力：案件、目的、担当、期限、受入条件。
1. workspace/tickets/template.md から TODO を発行する。
2. 担当開始時に DOING へ移し、担当メモリと必要な Skills を読ませる。
3. 中間成果物を workspace/output/agent/<ID>/ に保存し、チケットにパスと検証結果を記載する。
4. ディレクターのレビュー後、WAITING へ移す。差し戻しは DOING に戻す。
5. 経営者の対象版承認を記録し、承認版のみ final/<ID>/ にコピーして DONE にする。
6. 学びを担当メモリへ記録し、共有知見は knowledge/ に整理する。

完了条件：チケットと成果物が相互に追跡可能で、未承認品が final に存在しない。外部公開や費用等は別途承認ルールに従う。
