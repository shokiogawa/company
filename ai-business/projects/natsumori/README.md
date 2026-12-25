# natumori（focus_app）

確認日 2026年12月11日 JST

## プロダクトコンセプト

**懐かしい夏の風景に入り込み、その音を聴きながら勉強や作業を始め、集中した時間をあとで振り返れるアプリ。**

原点は、実際に過ごした夏や、過ごしてみたかった夏を追体験すること。無人駅の夏風、田んぼのひぐらし、縁側の風鈴、秘密基地の焚き火など、風景に固有の音を用意し、作業を始めるきっかけにする。風景と音で選ぶ楽しさがあり、集中タイマーと記録で日常的にも使える。

YouTubeなどで作業用BGMを探してから、タイマーを設定し、必要に応じて作業時間を別の場所に記録する流れを、シーン選択から振り返りまで一つのアプリで完結させる。バックグラウンドで音を流せるため、作業中に画面を見続ける必要はない。BGMと環境音のバランスもその場で変えられる。 [READMEのコンセプト](https://github.com/shokiogawa/focus_app/blob/main/README.md#コンセプト)

## 想定ユーザー

READMEでは、懐かしい夏の音を聴きたい人と、その音を流しながら勉強・作業をしたい学生や会社員を対象仮説としている。以下の具体的な利用場面は、その仮説と現行機能から整理した例。

| 想定ユーザー | 利用場面 | natumoriで得られること |
| --- | --- | --- |
| 勉強を始める学生 | 自宅で宿題、試験勉強、資格の学習をする。何を流すか決めるところから始まる | 好きな夏のシーンを開き、勉強時間を設定して始められる。あとで科目や目的ごとの集中時間を振り返れる |
| 一人で作業する会社員 | 在宅勤務、資料作成、読書、副業などで、一定時間だけ手元の作業に集中する | 画面を切り替えても音を聴き続けられる。作業内容をタイトルやタグで区別し、複数日の記録を確認できる |
| 夏の環境音が好きな人 | ひぐらしや川の流れなど、特定の場所を思わせる音を聴きたい | 聴きたい風景を選び、BGMを下げて環境音だけでも楽しめる。無人駅、縁側、夜の自習など気分で場所を選べる |

**優先して確かめたい利用者像**は、普段から勉強・仕事の際に音を流し、シーンを気に入れば同じ手順で日常的に使いそうな人。利用者の年齢分布、利用頻度、有料で使う意向の実測は未確認。 [READMEの対象仮説](https://github.com/shokiogawa/focus_app/blob/main/README.md#仮説)

## 体験と機能

1. **風景を選ぶ** — ホームまたは「夏めぐり」から夏の場所を選ぶ。無人駅、田んぼのあぜ道、川辺、縁側、秘密基地、夜の自習、勉強会、夏祭り、花火の9シーンに、それぞれBGMと環境音の組み合わせがある。没入モードでは操作表示を隠して風景を楽しめる。 [アプリの画面構成](https://github.com/shokiogawa/focus_app/blob/main/lib/app_shell.dart)・[シーン音声仕様](https://github.com/shokiogawa/focus_app/blob/main/docs/features/scene-audio.md)
2. **音を合わせて集中する** — BGMと環境音は別々にループし、0〜100%で調整できる。仕様書上の初期値はBGM 35%、環境音80%。BGMを0%にすると環境音だけを聴ける。集中時間を設定してタイマーを開始でき、途中の一時停止・再開やポモドーロの休憩にも対応する。 [ホーム画面](https://github.com/shokiogawa/focus_app/blob/main/lib/features/home/presentation/home_page.dart)・[タイマーの実装](https://github.com/shokiogawa/focus_app/blob/main/lib/features/focus_timer/application/focus_timer_controller.dart)
3. **終わった時間を振り返る** — 集中記録に付けたタイトルや複数タグで、何に時間を使ったかを後から確認する。日付範囲・タイトル・タグで絞り込み、タイトル別・タグ別の集中時間を見る。複数タグを付けた時間は各タグに計上される。 [集中記録の画面](https://github.com/shokiogawa/focus_app/blob/main/lib/features/focus_records/presentation/focus_records_page.dart)

利用例は、夜の自習シーンでBGMを小さくし、試験勉強のタイマーを始め、あとで科目タグから今週の勉強時間を確認する流れ。風景を気に入って開くこと、すぐに集中を始められること、使った時間が蓄積されることが、同じ体験としてつながる。

## リリース・収益・計測

- Androidはビルド30のFirebaseテスト配信を確認。実機での音・ループ・バックグラウンド再生の確認と、本番署名・提出・公開は未確認。iOSは2026年12月11日の確認時点で1.0が提出準備中。GitHubのmainにある機能と、初回ストア公開に含める範囲は、候補ビルド単位で確認する。 [ビルド30の配信](https://github.com/shokiogawa/focus_app/actions/runs/48747091882)・[App Store Connect](https://appstoreconnect.apple.com/apps/6845930071/distribution/ios/version/inflight)
- 本番の収益化方式、売上、利用者数は未確認。ローカルの初回公開準備資料では広告を見送る方針が記載されていた。リポジトリの開発規約ではデモ課金と本番課金を区別する。 [開発規約](https://github.com/shokiogawa/focus_app/blob/main/AGENTS.md)
- KPI候補は、初回起動者の集中開始率、開始したセッションの完了率、初回利用の翌週に再び集中を開始した人の割合。現時点の実績と計測手段は未確認。初期の実機テストでは「好みの音にすぐたどり着けるか」「画面ロック中も聴けるか」「終わった時間を後から確認できるか」を利用者の流れに沿って確かめる。

## 開発・運用

- **主担当**　開発担当AI。アイコン、風景、ストア素材の制作・レビューはデザイナーAI、掲載文と導線はマーケティング担当AIが支援。
- **リポジトリ**　[shokiogawa/focus_app](https://github.com/shokiogawa/focus_app)。ローカル候補は `/Users/ogawashoki/repository/natu-fcus/focus_app` と `/Users/ogawashoki/Documents/ChatGPT/focus app 作成/focus_app`。前者のローカルmainと追跡参照には差分があるため、作業前に基準ブランチとコミットを確認する。
- **開発規約**　Flutter 3.50.1、FVM、Riverpod 3、Feature First。機能を追加・変更するときは対応する `docs/features/` の仕様書を同じPRで更新する。 [開発規約](https://github.com/shokiogawa/focus_app/blob/main/AGENTS.md)・[ストア公開手順](https://github.com/shokiogawa/focus_app/blob/main/docs/store-release.md)

## プロジェクト内の管理

- [タスク](tasks/README.md)
- [作業領域](workspace/README.md)
- [レポート](reports/README.md)
- [ナレッジ](knowledge/README.md)
