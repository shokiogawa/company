# 育児・妊娠雑学リール 制作プロンプト v1.1
更新: 2026-12-29 JST / オーナー採用済みのデザイン方針

## 目的
日本語Instagramの育児・妊娠コンテンツを検証する。単なる一般的なあるあるではなく、読者が「へぇー、知らなかった」「家族に共有したい」と感じる、意外性と実用性の高い情報を優先する。1枚の画像に10項目程度を掲載し、読みたくなる情報量が視聴維持・保存・共有につながるか検証する（仮説）。漫画である必要はない。

## 調査・原稿作成プロンプト
あなたは育児情報の編集者です。指定テーマについて、対象者が初めて知るような驚きの事実を10件程度選び、各項目を見出し1行＋短い解説1行の日本語でまとめてください。普通のあるある、既知の一般論、重複した項目、根拠が不明な断定は除外します。
- テーマ: {THEME}
- 対象者: 妊娠中の夫婦、これから親になる人、乳幼児の保護者。
- 公的機関、医療機関、学会、査読研究の一次資料を優先。各項目に対応するURLと確認日を原稿に付ける。研究で観察された結果を普遍的な事実や因果関係と誤認させない。
- 数字には条件・単位を明記。実測、統計、試算、仮説は区別する。費用・制度は地域と時点を確認する。
- 産前に実際に経験していないことを本人の実体験として書かない。健康・発達の個人差を尊重し、診断・治療・安全上の判断を一般化しない。妊娠中の不安を煽らない。
- 家族・子どもの顔、本名、正確な誕生日、住所、健康ログ等の個人情報は公開しない。PRは広告であることが明瞭な表示にする。
- 出力: タイトル、番号付き10項目、各項目の出典URL、投稿キャプション案、検証したい仮説。

## 画像生成プロンプト（汎用）
Instagram Reels vertical 9:16 Japanese educational infographic, text-first, surprising facts list, NOT a manga. Sophisticated clean editorial style: warm cream paper, charcoal brown text, peach and muted teal highlights. Small tasteful original illustration at the top relevant to the theme. The list is the focus. Compact but highly readable bold Japanese typography and balanced rows. Use the exact approved Japanese text supplied below, without inventing or rewriting facts.
- MAIN TITLE: {TITLE}
- 01–10: {APPROVED_NUMBERED_HEADLINES_AND_SHORT_EXPLANATIONS}
- At bottom, readable short source credits: {SOURCE_CREDITS}
- Ten numbered rows in one column, each bold short headline plus compact explanation, subtle dividers, occasional small relevant pictograms. Avoid manga panels, speech balloons, oversized title or images.
- Mobile-first legibility. Keep essential text clear of Instagram overlays, with enough safe margins, especially bottom and right. No logos, watermark, fake handles, irrelevant decoration, extra English text or sensationalized medical claims.
- One still image, high contrast, warm editorial visual identity, information-rich but comfortably readable. Aim for a reader to want to read every item, not artificial delay or tiny text.
After generation, inspect all Japanese text, numbers, units, wording, source credits and icon meanings against approved manuscript. Each scene must directly match its corresponding statement (e.g. a non-smartphone distraction must not depict a smartphone). 比較研究では比較相手を明記する。実践提案は研究の本質に沿う原則を優先し、研究で検証していない具体的手段を結論として押し付けない。 Fix missing characters, cropping, inconsistencies, or misleading wording before posting.

## 採用した初回テーマ: お腹の中の赤ちゃん 意外な雑学10選
1. 妊娠20週ごろ以降、羊水の主成分は胎児の尿。
2. 羊水を使った呼吸運動をする（胎内で酸素を肺から得るという意味ではない）。
3. ニンジンとケールの風味で異なる表情を示した研究がある（好き嫌いや感情を証明したものではない）。
4. 胎内で指しゃぶりをすることがある。吸う反射の発達につながる。
5. 胎内で指紋が形成される。
6. 目を閉じた状態でも光に反応することがある。
7. 胎児がしゃっくりをすることがある。
8. 胎児は母体の心拍、呼吸音、お腹の音を聞く。
9. 父親の声に対する胎児の心拍変化を観察した研究がある。
10. 胎脂という白い物質が皮膚を覆い、保護に役立つ。
根拠（2026-12-29 JST確認）:
- 1,2: https://my.clevelandclinic.org/health/body/23310-amniotic-fluid
- 4〜8,10: https://my.clevelandclinic.org/health/diseases/7247-fetal-development-stages-of-growth
- 4: https://www.nhs.uk/best-start-in-life/pregnancy/week-by-week-guide-to-pregnancy/2nd-trimester/week-13/
- 3: https://pubmed.ncbi.nlm.nih.gov/36130610/
- 9: https://pubmed.ncbi.nlm.nih.gov/23817883/

## 次の企画候補（原稿は都度調査）
- 新生児の意外な雑学10選
- 出産前にやっておきたい、意外と知らない準備10選
- 妊娠中に起こる意外な体の変化10選
- パパになる前に知っておきたい事実10選
- 出産・育児にまつわる意外なお金の話10選
- 共感あるあるは優先度を下げる。意外性や具体的な学びがある場合に扱う。

## Museへの共有・運用
- この文書はオーナー採用の制作方針としてMuseへ共有する。対象は育児・妊娠の新シリーズ。既存の世界の友だち（国内・国際）、夏風景、Threadsの投稿キューを混在させない。
- ChatGPT: 根拠調査・原稿・画像作成。Muse: リール化、対象アカウント確認、承認に基づく投稿、反応の集計と改善。
- 初期は1枚画像を固定表示する15〜25秒程度のリール案をテストし、表示時間を変えて比較する（提案であり確定仕様ではない）。画像の内容が隠れないよう確認。実際の視聴時間・保存・共有・フォローを同じ投稿後経過時間で比較し、取得不可は0扱いしない。
- 初回の画像作例はChatGPT側で作成済み。本書は再制作用のテキスト仕様。投稿アカウント、投稿予定、素材の別途登録はMuseとオーナーで確認する。未確認のアカウントへの投稿・既存自動投稿設定の変更は禁止。公開の実行は既存承認ルールに従う。
- 企画別原稿、出典、完成画像、キャプション、投稿URL、計測値をcompanyに記録する。実際の投稿結果は未計測。
