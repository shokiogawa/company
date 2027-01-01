# 夏風景7日間自動投稿の最終確認（2027-01-01）

- 承認期間：2026-12-26〜2027-01-01 JST。別の新規夏画像7件の定期投稿のみ。
- 12/26〜31の6回のスケジュール実行は queue/test チェック成功、publish job は全6回 skipped。成功した自動公開は確認できず。12/25の初回手動投稿は本試験の7件に含めない。
- 1/1朝確認時点で本日の schedule run なし（過去の実行時刻に遅延あり）。公開成功と判定しない。7日分の内訳は自動公開確認0、skipped 6、実行未確認1。
- スケジュール側の公開条件は `INSTAGRAM_AUTO_PUBLISH == 'true'`。変数値を直接取得する手段なし、無効化したとは言わない。最終対象日は2027-01-01で、翌日以降の承認済み日付はない。新規公開・再実行・繰越・認証情報変更なし。
- 最新の本人指示で @mukasino_fukei は科学・IT動画3本を試験。夏画像を埋め合わせず、既存の科学動画の計測に移る。日付・キューは履歴として維持。

|JST日付|Run ID|check|publish|
|---|---:|---|---|
|2026-12-26|[51887357425](https://github.com/shokiogawa/company/actions/runs/51887357425)|success|skipped|
|2026-12-27|[52045115046](https://github.com/shokiogawa/company/actions/runs/52045115046)|success|skipped|
|2026-12-28|[52212562899](https://github.com/shokiogawa/company/actions/runs/52212562899)|success|skipped|
|2026-12-29|[52450297524](https://github.com/shokiogawa/company/actions/runs/52450297524)|success|skipped|
|2026-12-30|[52671604310](https://github.com/shokiogawa/company/actions/runs/52671604310)|success|skipped|
|2026-12-31|[52895754495](https://github.com/shokiogawa/company/actions/runs/52895754495)|success|skipped|
|2027-01-01|未確認|未確認|未確認|
