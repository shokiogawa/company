# 育児・妊娠研究リール 制作プロンプト v1.3
更新: 2026-12-29 JST / オーナー採用済みのデザイン方針

## 目的
日本語Instagramの育児・妊娠コンテンツを検証する。単なる一般的なあるあるではなく、読者が「へぇー、知らなかった」「家族に共有したい」と感じる、意外性と実用性の高い情報を優先する。原則として1投稿1テーマ・1つの明確な結論を扱う。根拠と実用性が伝わる情報密度が視聴維持・保存・共有につながるか検証する（仮説）。項目数や形式を固定せず、テーマに最適な構成を選ぶ。

## 最優先ルール：研究を実生活につなげる（2026-12-29 オーナー指示）
研究結果の紹介だけで終わらせない。視聴者が「結局、何がわかったのか？」「自分の育児で何を変えればよいのか？」「何を心配する必要がある／ないのか？」に答えられることを最重要とする。意外性や項目数より、この意味が明確であることを優先する。

### 企画・原稿の必須確認
1. 研究結果（事実）：対象年齢・人数・比較条件・観察された具体的な違いを正確に説明する。
2. 結果の意味：なぜ注目すべきなのか、良い・悪いとは具体的に何を指すのかを日常語で説明する。短期反応と長期影響、関連と因果を分け、測定していない悪影響を補って断定しない。
3. 実生活で使えるか：研究に裏付けられた知見から、親が日々の育児で意識できることを1〜2文で提示する。具体的な介入の効果が未検証なら「提案」と明記し、研究の本質に沿う原則を優先する。単なる豆知識・基礎研究であれば無理に行動を勧めず「実生活への応用はまだ不明」「知識として役立つ点」を明示する。実用性が薄く、驚きも乏しい企画は採用しない。
4. 言えないこと：どこまでが事実で、どこからが推測かを短く提示する。比較研究は差の種類と優劣が確定したかを別々に説明する。差があるだけで一方を悪者にしない。
5. 画像の結論：最も重要な実生活での学びを視覚的に強調する。タイトル、比較・研究結果、意味、結論を一貫させる。結論を小さな注釈やキャプションだけに追いやらない。比較表、左右対比、図解、短い箇条書きなど最も理解しやすい形式を選ぶ。キャプションにも同じ結論・限界・出典を記載する。

### 具体例：PARENTING-002（親のスマホと非デジタル中断）
- 事実：どちらの中断でも短期のストレス関連行動が観察されたが、スマホ条件では自己調整行動、非デジタル条件では否定的感情や親との身体接触がより多かった。一貫した親の応答と中断時のストレス関連行動の少なさが関連していた。
- 意味：親子の関わりが途切れたときの反応の仕方に違いがある。どちらが長期的に悪いかはこの研究では不明。ストレス反応自体を発達への悪影響と同一視しない。
- 実践提案：何をしているかだけでなく、子どもの働きかけにどう応えるかを意識し、関わりが途切れたらまた向き合う。スマホ禁止・通知オフなど研究が検証していない具体策を結論にしない。
- 投稿前チェック：「で、結局どうすればいい？」に画像だけで答えられるか、または今は応用できないことが伝わるか。満たさなければ再構成する。

## 調査・原稿作成プロンプト
あなたは育児情報の編集者です。指定テーマについて、なるべく新しい信頼できる研究を選び、研究の問い、結果、意味、日常での活用可否、限界を日本語でまとめてください。原則として1投稿につき1つの研究または1つの明確な問いを扱い、根拠を理解するのに必要な情報を選んでください。普通のあるある、既知の一般論、重複した項目、根拠が不明な断定は除外します。
- テーマ: {THEME}
- 対象者: 妊娠中の夫婦、これから親になる人、乳幼児の保護者。
- 公的機関、医療機関、学会、査読研究の一次資料を優先。各項目に対応するURLと確認日を原稿に付ける。研究で観察された結果を普遍的な事実や因果関係と誤認させない。
- 数字には条件・単位を明記。実測、統計、試算、仮説は区別する。費用・制度は地域と時点を確認する。
- 産前に実際に経験していないことを本人の実体験として書かない。健康・発達の個人差を尊重し、診断・治療・安全上の判断を一般化しない。妊娠中の不安を煽らない。
- 家族・子どもの顔、本名、正確な誕生日、住所、健康ログ等の個人情報は公開しない。PRは広告であることが明瞭な表示にする。
- 出力: タイトル、研究結果と比較条件、結果の意味、実生活への応用または応用不可の理由、研究の限界、最適な項目数・構成、出典URL・研究年・機関（画像・キャプション両方）、投稿キャプション案、検証したい仮説。

## 画像生成プロンプト（汎用）
Instagram Reels vertical 9:16 Japanese educational infographic, text-first, research-based educational poster, NOT a manga. Sophisticated clean editorial style: warm cream paper, charcoal brown text, peach and muted teal highlights. Small tasteful original illustration at the top relevant to the theme. The evidence and its practical meaning are the focus. Compact but highly readable bold Japanese typography and balanced rows. Use the exact approved Japanese text supplied below, without inventing or rewriting facts.
- MAIN TITLE: {TITLE}
- A QUESTION: {APPROVED_RESEARCH_QUESTION}
- FINDINGS: {APPROVED_FINDINGS_AND_COMPARISON}
- MEANING: {APPROVED_MEANING}
- PRACTICAL TAKEAWAY OR UNKNOWN APPLICABILITY: {APPROVED_TAKEAWAY}
- LIMITATIONS: {APPROVED_LIMITATIONS}
- At bottom, readable short source credits: {SOURCE_CREDITS}
- Use numbered rows, a side-by-side comparison, or another structure appropriate to the study. Make the practical takeaway or explicitly unknown applicability prominent and distinct from the findings. Use bold short headlines plus compact explanations, subtle dividers, and relevant pictograms. Avoid manga panels, speech balloons, oversized title or images.
- Mobile-first legibility. Keep essential text clear of Instagram overlays, with enough safe margins, especially bottom and right. No logos, watermark, fake handles, irrelevant decoration, extra English text or sensationalized medical claims.
- One still image, high contrast, warm editorial visual identity, information-rich but comfortably readable. Aim for a reader to want to read every item, not artificial delay or tiny text.
After generation, inspect all Japanese text, numbers, units, wording, source credits and icon meanings against approved manuscript. Each scene must directly match its corresponding statement (e.g. a non-smartphone distraction must not depict a smartphone). 比較研究では比較相手を明記する。実践提案は研究の本質に沿う原則を優先し、研究で検証していない具体的手段を結論として押し付けない。 Fix missing characters, cropping, inconsistencies, or misleading wording before posting.

## 次の企画候補（原稿は都度調査）
- 新生児の睡眠・泣きへの対応
- 出産前の準備や夫婦の役割分担
- 妊娠中の体の変化と日常の過ごし方
- 親子の関わり、乳幼児の発達や感情調整
- 育児と仕事の両立、お金や時間の使い方（公的統計・制度・実測を区別）
- 実生活への意味が明確な最新研究を優先し、単なる共感あるあるや驚きだけの情報の羅列は優先しない。

## Museへの共有・運用
- この文書はオーナー採用の制作方針としてMuseへ共有する。対象は育児・妊娠の新シリーズ。既存の世界の友だち（国内・国際）、夏風景、Threadsの投稿キューを混在させない。
- ChatGPT: 根拠調査・原稿・画像作成。Muse: リール化、対象アカウント確認、承認に基づく投稿、反応の集計と改善。
- 初期は1枚画像を固定表示する15〜25秒程度のリール案をテストし、表示時間を変えて比較する（提案であり確定仕様ではない）。画像の内容が隠れないよう確認。実際の視聴時間・保存・共有・フォローを同じ投稿後経過時間で比較し、取得不可は0扱いしない。
- 本書は現行の研究中心の制作方針。過去の投稿や実験記録は各企画フォルダに保存し、旧方針を新規企画に適用しない。投稿アカウント、投稿予定、素材の別途登録はMuseとオーナーで確認する。未確認のアカウントへの投稿・既存自動投稿設定の変更は禁止。公開の実行は既存承認ルールに従う。
- 企画別原稿、出典、完成画像、キャプション、投稿URL、計測値をcompanyに記録する。実際の投稿結果は企画別の記録で管理する。
