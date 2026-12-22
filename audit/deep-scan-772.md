# Deep scan, batch 772 - assam-police-si time and work, 17 items read one by one

Each item was recomputed with unit rates (work = 1, rate = 1/days), man-days for the men items, and the fill-minus-empty
sign for the pipe items. `audit/scan_quality.py` rejects a missing index, a repeated reasoning cell or a short row.

| # | question | key | the recomputation on this item | options checked | verdict |
|---|---|---|---|---|---|
| 0 | A can complete a work in 10 days and B can complete the same w | 6 days | 1/10 + 1/15 = 1/6 -> 6 days | 7 days, 5 days, 8 days fail the same step | holds |
| 1 | A alone can do a piece of work in 12 days and B alone in 18 da | 7.2 days | 1/12 + 1/18 = 5/36 -> 36/5 = 7.2 days | 8 days, 7 days, 6.5 days fail the same step | holds |
| 2 | A can do a work in 20 days and B in 30 days. They work togethe | 1/2 | 1/12 a day; 6 days = 1/2; left 1/2 | 1/3, 1/4, 3/4 fail the same step | holds |
| 3 | 15 men can complete a work in 20 days. In how many days can 20 | 15 days | 15 x 20 = 300 man-days; 300/20 = 15 days | 16 days, 18 days, 12 days fail the same step | holds |
| 4 | The efficiencies of A and B are in the ratio 3 : 2. Together t | 25 days | 5k = 1/10 -> k = 1/50; B = 2/50 = 1/25 -> 25 days | 20 days, 30 days, 15 days fail the same step | holds |
| 5 | Pipe A can fill a tank in 6 hours and pipe B in 4 hours. If bo | 2 h 24 min | 1/6 + 1/4 = 5/12 -> 12/5 h = 2.4 h = 2 h 24 min | 2 h 30 min, 2 h 12 min, 2 h 20 min fail the same step | holds |
| 6 | A, B and C can do a work in 12, 15 and 20 days respectively. W | 5 days | 1/12 + 1/15 + 1/20 = 1/5 -> 5 days | 6 days, 4 days, 7 days fail the same step | holds |
| 7 | 24 men can complete a work in 16 days. They work for 4 days an | 18 days | 384 - 96 = 288; 288/16 = 18 days | 16 days, 15 days, 20 days fail the same step | holds |
| 8 | Two pipes can fill a tank in 12 minutes and 15 minutes respect | 10 minutes | 1/12 + 1/15 - 1/20 = 1/10 -> 10 min | 8 minutes, 12 minutes, 15 minutes fail the same step | holds |
| 9 | A can do a work in 25 days and B in 20 days. They work togethe | 11 days | 9/100 x 5 = 9/20 done; 11/20 left; (11/20) x 20 = 11 days | 10 days, 12 days, 9 days fail the same step | holds |
| 10 | A and B together can do a work in 8 days, B and C in 12 days,  | 24 days | 1/6 - 1/8 = 1/24 -> 24 days | 20 days, 30 days, 36 days fail the same step | holds |
| 11 | If 20 men can complete a work in 30 days, how many men are req | 50 men | 20 x 30 = 600; 600/12 = 50 men | 45 men, 60 men, 40 men fail the same step | holds |
| 12 | A and B together can do a work in 12 days and A alone in 20 da | 30 days | 1/12 - 1/20 = 1/30 -> 30 days | 36 days, 15 days, 24 days fail the same step | holds |
| 13 | Pipe A can fill a tank in 20 minutes and pipe B in 30 minutes. | 15 minutes | 1/12 x 6 = 1/2; (1/2) x 30 = 15 min | 12 minutes, 18 minutes, 20 minutes fail the same step | holds |
| 14 | A and B together can do a work in 10 days and B alone in 15 da | 18 days | A = 1/30; 4/10 done; (3/5) x 30 = 18 days | 20 days, 15 days, 24 days fail the same step | holds |
| 15 | A can do 2/5 of a work in 8 days. In how many days can A compl | 20 days | 8 x 5/2 = 20 days | 16 days, 25 days, 24 days fail the same step | holds |
| 16 | A can do a work in 12 days, B in 24 days and C in 8 days. A an | 3 days | 1/8 x 2 = 1/4; left 3/4; rate 1/4 -> 3 days | 5 days, 4 days, 6 days fail the same step | holds |
