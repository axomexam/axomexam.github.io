# Deep scan, batch 769 - assam-police-si profit and loss, 15 items read one by one

Every item was recomputed with the standard chain: gain or loss on the cost price, discount on the marked price, and the
weight fraud measured against the goods actually handed over. `audit/scan_quality.py` rejects a missing index, a repeated
reasoning cell or a short row.

| # | question | key | the recomputation on this item | options checked | verdict |
|---|---|---|---|---|---|
| 0 | A man bought a watch for Rs 250 and sold it for Rs 200. Find his los | 20% | loss = 250-200 = 50; 50/250x100 = 20 percent on cost | 25%, 15%, 10% all fail the same check | holds |
| 1 | The marked price of an article is Rs 1200. If a discount of 25% is a | Rs 900 | 1200 x 75/100 = 900; discount Rs 300 | Rs 880, Rs 950, Rs 960 all fail the same check | holds |
| 2 | A man's profit is 25% of the selling price. Find his profit percent  | 33.33% | SP 100, profit 25, CP 75; 25/75x100 = 33.33 on cost | 25%, 30%, 20% all fail the same check | holds |
| 3 | A dishonest dealer sells his goods at cost price but uses a weight o | 25% | gives 800 g, charges 1000 g; 200/800x100 = 25 | 20%, 12.5%, 16.67% all fail the same check | holds |
| 4 | The selling price of 12 articles is equal to the cost price of 15 ar | 25% | CP of 15 = SP of 12; SP/CP = 15/12 = 1.25; gain 25 percent | 20%, 30%, 15% all fail the same check | holds |
| 5 | An article with a cost price of Rs 320 is marked at Rs 500 and sold  | 25% | SP = 500x80/100 = 400; (400-320)/320 = 25 percent | 20%, 15%, 30% all fail the same check | holds |
| 6 | A shopkeeper marks his goods 40% above the cost price and allows a d | 5% | CP 100 -> MP 140 -> SP 105; gain 5 percent | 10%, 15%, No profit no loss all fail the same check | holds |
| 7 | Find the selling price of an article whose cost price is Rs 2000 and | Rs 2250 | 2000 x 112.5/100 = 2250; profit Rs 250 | Rs 2200, Rs 2300, Rs 2500 all fail the same check | holds |
| 8 | A man bought a horse for Rs 5000 and sold it at a loss of 8%. Find t | Rs 4600 | 5000 x 92/100 = 4600; loss Rs 400 | Rs 4500, Rs 4700, Rs 4200 all fail the same check | holds |
| 9 | An article is sold for Rs 1,120 at a profit of 12%. Find the cost pr | Rs 1000 | 1120 x 100/112 = 1000; check 1000 + 120 = 1120 | Rs 1050, Rs 980, Rs 1100 all fail the same check | holds |
| 10 | A dishonest dealer sells his goods at a profit of 10% and also uses  | 22.22% | cost of 900 g = 90, SP = 110; (110-90)/90 = 22.22 percent | 20%, 10%, 25% all fail the same check | holds |
| 11 | By selling 33 metres of cloth, a merchant gains the selling price of | 50% | gain = SP of 11 m, CP = SP of 22 m; 11/22 = 50 percent | 33%, 25%, 45% all fail the same check | holds |
| 12 | A reduction of 20% in the price of sugar enables a person to buy 2 k | Rs 20 | 200/x - 160/x = 40/x = 2 -> x = 20; 8 kg at 20, 10 kg at 16 | Rs 16, Rs 25, Rs 18 all fail the same check | holds |
| 13 | The selling price of an article is 6/5 times its cost price. Find th | 20% | SP/CP = 6/5 -> profit 1 part on 5 parts = 20 percent | 25%, 16.67%, 15% all fail the same check | holds |
| 14 | A trader allows a discount of 10% on the marked price and still gain | Rs 450 | SP = 540; CP = 540/1.2 = 450; check 450 + 90 = 540 | Rs 480, Rs 500, Rs 420 all fail the same check | holds |
