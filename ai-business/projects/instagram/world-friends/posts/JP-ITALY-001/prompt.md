# JP-ITALY-001 実使用画像生成プロンプト（固定スナップショット）

- 使用日時: 2026-12-30 19:49–19:52 JST
- 入力画像: `ai-business/workspace/output/agent/20261226-designer-world-friends/italy/01-pizza-alina-draft.png` (blob 50318a744df52a88e91d8674ed4c8ef42ae344ec)
- 出力: `ai-business/workspace/output/agent/20261226-designer-world-friends/italy/02-pizza-one-person-final.png` (blob 2dc1c9d70d7d90383a8239e85972efcb34c9dc2c)
- テンプレート: [domestic-price-hook.md](../../prompts/domestic-price-hook.md) / blob 06ae0b95baaf5e3495055ca07bb5a68e50078872
- 方法: built-in image generation, edit reference. プロンプト本文は実際の生成時入力を改変せず保存。再現性のため入力画像も指定する。

```text
Edit this exact four-panel Japanese anime comic from previous draft. Preserve its composition, colors, Naples pizzeria outdoor background, faces and outfits of all four adults, border and proportions, left badge exactly "世界の友だち イタリア編". Alina (blonde braid, blue eyes, flower, blue dress) must stay in the LEFT third across all four panels and be the main character; three friends remain at RIGHT, pizza/price in middle. Change ONLY the storyline and associated text and expressions to a clean individual price question -> surprise -> generosity ending. 
Right title text EXACT "日本で1枚2,650円！
本場のピザ1人前いくら？" with 2,650円 red, no 11,130 anywhere.
Panel 1: Alina looks curious and happy, not blue, pointing towards a pizza menu, says EXACT "本場のピザって
1人前何円？" other three on right. 
Panel 2: same arrangement as reference, delicious whole margherita pizza central, clear price sign "1枚 €6.50", Alina left looking at price, Ana on right responds EXACT "日本では1枚
2,650円だったよ！" bubble tail to Ana. This is an illustrative conversation. 
Panel 3: KEY blue shocked Alina holding calculator left; other three shocked/surprised right; large white spiky centered price bubble text EXACT "ピザ＋席料で
1人約1,300円！" with price red, small clear label "7.50ユーロ". Ensure it says 1人 not 4人. 
Panel 4: Alina smiling generously left says EXACT "じゃあ4人分
おごるよ！" with “4人分” red, all three friends on right cheer "やったー！" and four delicious whole pizzas centered on table; small price card "4人で約5,200円" if legible. No extra orders, no '1人2枚', no old dialogue. 
Footer retain exact prior "旅メモ｜ダ・ミケーレ マルゲリータ：恵比寿2,650円（サービス料5%別）／ナポリ本店€6.50（席料€1/人）｜12/29 1ユーロ約173.49円で試算・飲み物別". Same anime lineart, no duplicate characters, clear bubble tails, big readable Japanese, 4:5 vertical. Make this a polished final draft; don't copy old panel text except unchanged footer and badge.
```
