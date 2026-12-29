# Post-mortems

Every graded loss is examined here, including passes and Low-confidence legs. `python -m edge review` writes the diagnosis; `python -m edge tag ID "tag" --lesson "..."` confirms the cause. Tags: `variance`, `opportunity`, `correlated`, `role/lineup`, `model bias`, `market info`, `stale line`, `data error`, `format misread`.

## 2026-12-27: 53 losses from 17 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 6341 | Klay Thompson pra under 16.5 | 17.0 | 0.5442 (Medium) | pass | model 53%, market 52% | variance | variance | root leg of a 4-leg script loss: #6341, #6342, #6418, #6426; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6342 | Pelle Larsson pra under 15.5 | 19.0 | 0.543 (Medium) | pass | model 58%, market 51% | correlated | variance | same game script as #6341 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6346 | Julius Randle pts under 20.5 | 23.0 | 0.5595 (Medium) | pass | model 61%, market 54% | variance | variance | root leg of a 3-leg script loss: #6346, #6349, #6350; logged as a PASS: no money on it; reviewed for calibration |
| 6349 | Day'Ron Sharpe pr under 16.5 | 19.0 | 0.5676 (Medium) | pass | model 56%, market 53% | correlated | variance | same game script as #6346 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6350 | Egor Dëmin pa under 12.5 | 13.0 | 0.5484 (Medium) | pass | model 52%, market 60% | correlated | variance | same game script as #6346 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6355 | James Harden pr under 23.5 | 34.0 | 0.5642 (Medium) | pass | model 54%, market 53% | variance | variance | root leg of a 4-leg script loss: #6355, #6356, #6357, #6358; logged as a PASS: no money on it; reviewed for calibration |
| 6356 | Trae Young pr under 20.5 | 29.0 | 0.5686 (Medium) | pass | model 54%, market 54% | correlated | variance | same game script as #6355 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6357 | Alex Sarr pr over 17.5 | 10.0 | 0.5483 (Medium) | pass | model 55%, market 50% | correlated | variance | same game script as #6355 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6358 | Peyton Watson pr over 14.5 | 6.0 | 0.5596 (Medium) | pass | model 58%, market 51% | correlated | variance | same game script as #6355 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6363 | Jalen Suggs pr over 21.5 | 11.0 | 0.564 (Medium) | pass | model 56%, market 52% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 6366 | Domantas Sabonis pra under 31.5 | 44.0 | 0.5409 (Medium) | pass | model 56%, market 51% | variance | variance | root leg of a 6-leg script loss: #6366, #6368, #6370, #6371, #6373, #6374; logged as a PASS: no money on it; reviewed for calibration |
| 6368 | Zach LaVine pr under 21.5 | 24.0 | 0.5824 (Medium) | pass | model 53%, market 56% | correlated | role/lineup | same game script as #6366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6370 | Jaren Jackson Jr. pr over 17.5 | 14.0 | 0.5527 (Medium) | pass | model 54%, market 51% | correlated | variance | same game script as #6366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6371 | Jaren Jackson Jr. pa over 15.5 | 12.0 | 0.5462 (Medium) | pass | model 51%, market 59% | correlated | correlated | same game script as #6366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6373 | Malik Monk pr over 9.5 | 9.0 | 0.5502 (Medium) | pass | model 54%, market 51% | correlated | variance | same game script as #6366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6374 | Lauri Markkanen ra over 8.0 | 7.0 | 0.5845 (Medium) | lean | model 63%, market 61% | correlated | variance | same game script as #6366 (variance); own read: variance |
| 6375 | Nickeil Alexander-Walker pr over 25.5 | 8.0 | 0.5662 (Medium) | pass | model 56%, market 52% | variance | variance | root leg of a 2-leg script loss: #6375, #6429; logged as a PASS: no money on it; reviewed for calibration |
| 6381 | Deni Avdija pr over 30.5 | 22.0 | 0.5505 (Medium) | pass | model 55%, market 51% | variance | variance | root leg of a 5-leg script loss: #6381, #6382, #6383, #6386, #6424; logged as a PASS: no money on it; reviewed for calibration |
| 6382 | Donovan Clingan pr over 22.5 | 20.0 | 0.561 (Medium) | pass | model 55%, market 52% | correlated | role/lineup | same game script as #6381 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6383 | Ausar Thompson pr under 20.5 | 25.0 | 0.5526 (Medium) | pass | model 56%, market 51% | correlated | role/lineup | same game script as #6381 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6386 | Isaiah Joe pr over 18.5 | 18.0 | 0.5489 (Medium) | pass | model 51%, market 52% | correlated | variance | same game script as #6381 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6391 | Ivica Zubac pr over 26.5 | 24.0 | 0.5489 (Medium) | pass | model 49% (against), market 52% | variance | role/lineup | logged as a PASS: no money on it; reviewed for calibration |
| 6393 | Yaxel Lendeborg pr under 24.5 | 39.0 | 0.5502 (Medium) | pass | model 55%, market 51% | variance | variance | root leg of a 4-leg script loss: #6393, #6395, #6396, #6434; logged as a PASS: no money on it; reviewed for calibration |
| 6395 | Ayo Dosunmu pr over 22.5 | 10.0 | 0.5642 (Medium) | pass | model 57%, market 52% | correlated | variance | same game script as #6393 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6396 | Yaxel Lendeborg pts under 17.5 | 28.0 | 0.5409 (Medium) | pass | model 53%, market 53% | correlated | correlated | same game script as #6393 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6402 | Jake LaRavia pra under 14.5 | 15.0 | 0.549 (Medium) | pass | model 56%, market 52% | variance | variance | root leg of a 4-leg script loss: #6402, #6404, #6419, #6432; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6404 | Ziaire Williams pra under 12.5 | 16.0 | 0.5625 (Medium) | pass | model 60%, market 53% | correlated | variance | same game script as #6402 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6408 | VJ Edgecombe pr under 19.5 | 21.0 | 0.5544 (Medium) | pass | model 56%, market 52% | variance | role/lineup | root leg of a 8-leg script loss: #6408, #6410, #6411, #6412, #6414, #6416, #6421, #6431; logged as a PASS: no money on it; reviewed for calibration |
| 6410 | Brook Lopez pra under 16.5 | 32.0 | 0.5463 (Medium) | pass | model 55%, market 52% | correlated | role/lineup | same game script as #6408 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6411 | Brook Lopez pr under 14.5 | 30.0 | 0.5409 (Medium) | pass | model 52%, market 51% | correlated | correlated | same game script as #6408 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6412 | Max Strus pr under 13.5 | 20.0 | 0.5637 (Medium) | pass | model 55%, market 53% | correlated | role/lineup | same game script as #6408 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6414 | Anfernee Simons pr under 9.5 | 21.0 | 0.541 (Medium) | pass | model 49% (against), market 52% | correlated | variance | same game script as #6408 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6416 | Yanic Konan Niederhäuser pts under 6.5 | 9.0 | 0.5429 (Medium) | pass | model 59%, market 52% | correlated | variance | same game script as #6408 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6418 | Grant Williams ra under 5.5 | 6.0 | 0.4871 (Low) | pass | model 58%, market 49% (against) | correlated | role/lineup | same game script as #6341 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6419 | Cameron Boozer ra over 9.5 | 5.0 | 0.408 (Low) | pass | model 46% (against), market 44% (against) | correlated | variance | same game script as #6402 (variance); own read: variance; we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 6421 | Keaton Wagler pra under 23.0 | 29.0 | 0.5142 (Low) | pass | model 75%, market 51% | correlated | variance | same game script as #6408 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6424 | Paul Reed pra under 23.5 | 27.0 | 0.4797 (Low) | pass | model 74%, market 48% (against) | correlated | role/lineup | same game script as #6381 (variance); own read: model bias; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6426 | Davion Mitchell pa over 19.5 | 17.0 | 0.4591 (Low) | pass | model 43% (against), market 51% | correlated | variance | same game script as #6341 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 6429 | Julian Champagnie pra under 20.5 | 21.0 | 0.5106 (Low) | pass | model 47% (against), market 50% (against) | correlated | variance | same game script as #6375 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6431 | Aaron Gordon pr under 18.0 | 20.0 | 0.5416 (Low) | pass | model 52%, market 51% | correlated | role/lineup | same game script as #6408 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6432 | Austin Reaves ra under 11.0 | 12.0 | 0.5269 (Low) | pass | model 80%, market 53% | correlated | role/lineup | same game script as #6402 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6434 | Jonathan Kuminga ra over 7.5 | 7.0 | 0.5244 (Low) | pass | model 56%, market 56% | correlated | role/lineup | same game script as #6393 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6441 | Artturi Lehkonen nhl_points over 0.5 | 0.0 | 0.591 (Medium) | lean | model 51%, market 51% | variance | model bias | root leg of a 2-leg script loss: #6441, #6452; closest possible loss (missed by the minimum) |
| 6452 | Jackson LaCombe nhl_points over 0.5 | 0.0 | 0.5863 (Low) | pass | model 44% (against), market 52% | correlated | model bias | same game script as #6441 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6453 | Justin Hryckowian nhl_sog under 1.5 | 2.0 | 0.5573 (Low) | pass | model 62%, market 51% | variance | variance | root leg of a 2-leg script loss: #6453, #6469; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6456 | Kent Johnson nhl_points over 0.5 | 0.0 | 0.604 (Low) | pass | model 46% (against), market 54% | variance | model bias | root leg of a 3-leg script loss: #6456, #6465, #6468; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6460 | Matthew Schaefer nhl_toi under 27.5 | 31.28 | 0.5209 (Low) | pass | model 41% (against) | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 6461 | David Pastrnak nhl_assists over 0.5 | 0.0 | 0.4738 (Low) | pass | model 44% (against), market 48% (against) | variance | variance | root leg of a 2-leg script loss: #6461, #6462; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6462 | Jack Hughes nhl_toi under 21.25 | 22.63 | 0.5358 (Low) | pass | model 48% (against) | correlated | variance | same game script as #6461 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6465 | Leon Draisaitl nhl_goals over 0.5 | 0.0 | 0.5477 (Low) | pass | model 53%, market 53% | correlated | variance | same game script as #6456 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6468 | Luca Del Bel Belluz nhl_hits over 0.5 | 0.0 | 0.5336 (Low) | pass | model 61% | correlated | variance | same game script as #6456 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6469 | Mike Matheson nhl_hits over 0.5 | 0.0 | 0.5146 (Low) | pass | model 52% | correlated | variance | same game script as #6453 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6471 | Alexey Toropchenko nhl_blocks over 0.5 | 0.0 | 0.47 (Low) | pass | model 51% | variance | variance | we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #6341: Klay Thompson 17 pra (16 pts) in 22 min vs 22.7: half a point over on projected minutes; no change.
- #6342: Larsson 19 pra in 25 min vs 23.6; scaled 17.9 still over 15.5: rate; no change.
- #6346: Randle 23 pts in 30 min vs 31.3: rate; no change.
- #6349: Sharpe 19 pts+reb in 28 min vs 24.7; scaled 16.8 a coin-flip over 16.5: minutes under the 5-minute bar plus rate; no change.
- #6350: Demin 13 pts+ast in 19 min vs 21.8: rate (3-9 from three); no change.
- #6355: Harden 34 pts+reb (29 pts) in 36 min vs 32.6; scaled 30.8 far over 23.5: rate; no change.
- #6356: Trae Young 29 pts+reb in 34 min vs 32.9: rate (5-11 from three); no change.
- #6357: Sarr 10 pts+reb in 31 min vs 28.6 in a 19-point loss: rate; no change.
- #6358: Peyton Watson 6 pts+reb in 23 min vs 25.5: rate; no change.
- #6363: Suggs 11 pts+reb in 31 min vs 31.7: rate (1-6 from three); no change.
- #6366: Sabonis 44 pra in 29 min vs 30.2: rate; no change.
- #6368: LaVine played 36 min vs 27.9 projected in a 5-point game; scaled 18.6 flips the leg: coach's minutes, no absence behind it. Change: none automatic.
- #6370: Jaren Jackson Jr. 14 pts+reb in 21 min vs 22.7: rate; no change.
- #6371: Same box as #6370 (Jackson 7 pts, 5 ast in 21 min).
- #6373: Monk 9 pts+reb in 13 min vs 17.0 (4 short, under the 5-minute bar); scaled 11.8 would have won; no change.
- #6374: Markkanen 7 reb+ast in 38 min vs 34.0 (25 pts): rebound and assist rate; no change.
- #6375: Alexander-Walker 8 pts+reb in 26 min as Atlanta lost by 36; scaled 10.6 still far under: blowout and rate; no change.
- #6381: Avdija 22 pts+reb in 35 min vs 35.1: rate (0-4 from three); no change.
- #6382: Clingan left with a right ankle injury and did not return (18 min vs 27.6); scaled 30.7 flips the leg: injury exit.
- #6383: Ausar Thompson played 37 min vs 27.9 (Tolu Smith, 14 projected, ruled out with a knee injury after pricing); scaled 18.9 flips the leg: late scratch.
- #6386: Isaiah Joe 18 pts+reb in 32 min vs 29.3: half a point short; no change.
- #6391: Zubac played 25 min vs 33.2 as Indiana lost by 23; scaled 31.9 flips the leg: blowout minutes.
- #6393: Lendeborg 39 pts+reb (28 pts) in 34 min vs 31.0; scaled 35.6 far over: rate; no change.
- #6395: Dosunmu 10 pts+reb in 34 min vs 36.4: rate; no change.
- #6396: Same box as #6393 (Lendeborg 28 pts).
- #6402: LaRavia 15 pra in 24 min vs 26.4: rate. Priced with Doncic in the rotation (he sat), yet LaRavia's minutes fell; no change.
- #6404: Ziaire Williams 16 pra in 18 min vs 21.2: rate; same Doncic pricing note; no change.
- #6408: Edgecombe played 37 min vs 30.5: LeBron James (32 projected) was ruled out with back soreness after pricing; scaled 17.3 flips the leg: late scratch.
- #6410: Brook Lopez played 35 min vs 21.1: the Clippers ruled out Ingram, Garland and Baba Miller (73 projected minutes) after pricing. Rate also high (scaled 19.3). Late scratches.
- #6411: Same box as #6410 (Lopez 21 pts, 9 reb in 35 min).
- #6412: Strus played 33 min vs 24.3 after the same three Clippers scratches; scaled 14.7 a point over: the minutes came from the late scratches.
- #6414: Simons 21 pts+reb in 20 min vs 18.0: rate (5-11 from three); no change.
- #6416: Konan Niederhauser 9 pts in 13 min vs 15.2: rate; no change.
- #6418: Grant Williams played 31 min vs 24.5 (McNeeley, 11 projected, did not play); scaled 4.7 flips the leg: minutes.
- #6419: Boozer 5 reb+ast in 27 min vs 21.4 (Kris Murray scratched): rate; no change.
- #6421: Wagler 29 pra in 24 min vs 23.7 despite three Clippers scratches: rate; no change.
- #6424: Paul Reed played 26 min vs 20.7 after Tolu Smith (14 projected) was ruled out after pricing; scaled 21.5 flips the leg: late scratch.
- #6426: Davion Mitchell 17 pts+ast in 37 min vs 27.6; scaled 12.7 far under 19.5: rate; no change.
- #6429: Withdrawn by the back-check (More-only line). Champagnie 21 pra in 23 min of a 36-point win; scaled 30.2: blowout minutes, rate over; no change.
- #6431: Gordon played 30 min vs 22.7 after the Clippers ruled out Ingram, Garland and Baba Miller post-pricing; scaled 15.1 flips the leg: late scratches.
- #6432: Withdrawn before tip (Doncic Doubtful, priced at 30.9; he sat). Reaves played 36 min vs 30.9; scaled 10.3 flips the leg: the withdrawal reason.
- #6434: Kuminga left with a shoulder injury (17 min vs 32.4; out for Monday); scaled 13.3 flips the leg: injury exit.
- #6441: L40 shape: priced 59.1% above both the simulation (50.7%) and DraftKings (51.3%); Lehkonen 2 shots, no point. Counts toward L40.
- #6452: L40 shape: priced 58.6% above both the simulation (44.5%) and DraftKings (52.3%); LaCombe no shot, no point. Counts toward L40.
- #6453: Hryckowian 2 shots in 21.7 min vs 17.4; no change.
- #6456: L40 shape: priced 60.4% above both the simulation (46.1%) and DraftKings (54.2%); Kent Johnson 3 shots, no point. Counts toward L40.
- #6460: Schaefer 31.28 min vs 27.5 (lifted 11.3 above the simulation's 40.8%, under L46's bar); no change.
- #6461: Pastrnak scored but had no assist; no change.
- #6462: Jack Hughes 22.63 min in a 4-1 loss; no change.
- #6465: Draisaitl 4 shots, 3 assists, no goal; no change.
- #6468: Del Bel Belluz no hits in 17.4 min; no change.
- #6469: Matheson no hits (5 shots, a goal) in 24.4 min; no change.
- #6471: Toropchenko no blocked shots in 12.2 min; no change.

Detail from the feeds:
- #6441 Artturi Lehkonen: error=HTTPError
- #6452 Jackson LaCombe: error=HTTPError
- #6453 Justin Hryckowian: error=HTTPError
- #6456 Kent Johnson: error=HTTPError
- #6460 Matthew Schaefer: error=HTTPError
- #6461 David Pastrnak: error=HTTPError
- #6462 Jack Hughes: error=HTTPError
- #6465 Leon Draisaitl: error=HTTPError
- #6468 Luca Del Bel Belluz: error=HTTPError
- #6469 Mike Matheson: error=HTTPError
- #6471 Alexey Toropchenko: error=HTTPError

## 2026-12-26: 35 losses from 8 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 6254 | Kelly Oubre Jr. pr under 17.5 | 26.0 | 0.5464 (Medium) | pass | model 58%, market 51% | variance | variance | root leg of a 6-leg script loss: #6254, #6313, #6314, #6316, #6317, #6319; logged as a PASS: no money on it; reviewed for calibration |
| 6259 | Zion Williamson pts under 22.5 | 29.0 | 0.5409 (Medium) | pass | model 65%, market 54% | variance | variance | root leg of a 4-leg script loss: #6259, #6263, #6264, #6266; logged as a PASS: no money on it; reviewed for calibration |
| 6263 | Saddiq Bey pr under 14.5 | 25.0 | 0.5473 (Medium) | pass | model 53%, market 52% | correlated | variance | same game script as #6259 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6264 | Egor Dëmin pr over 12.5 | 9.0 | 0.5646 (Medium) | lean | model 53%, market 52% | correlated | variance | same game script as #6259 (variance); own read: variance |
| 6266 | Mikel Brown Jr. ra under 7.5 | 10.0 | 0.5512 (Medium) | pass | model 61%, market 55% | correlated | variance | same game script as #6259 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6268 | Desmond Bane pr under 23.5 | 31.0 | 0.5415 (Medium) | pass | model 53%, market 52% | variance | variance | root leg of a 7-leg script loss: #6268, #6269, #6271, #6273, #6301, #6306, #6322; logged as a PASS: no money on it; reviewed for calibration |
| 6269 | Collin Murray-Boyles pr under 20.5 | 21.0 | 0.5444 (Medium) | pass | model 50%, market 53% | correlated | variance | same game script as #6268 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6271 | Ja'Kobe Walter pr over 13.5 | 6.0 | 0.5492 (Medium) | pass | model 55%, market 50% (against) | correlated | variance | same game script as #6268 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6273 | Jamal Shead pr over 11.5 | 2.0 | 0.5404 (Medium) | pass | model 52%, market 50% (against) | correlated | variance | same game script as #6268 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6275 | Duncan Robinson pra under 18.5 | 20.0 | 0.548 (Medium) | pass | model 53%, market 53% | variance | variance | root leg of a 6-leg script loss: #6275, #6277, #6280, #6281, #6282, #6318; logged as a PASS: no money on it; reviewed for calibration |
| 6277 | Duncan Robinson pts under 13.5 | 16.0 | 0.5413 (Medium) | pass | model 52%, market 54% | correlated | correlated | same game script as #6275 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6280 | Nic Claxton pts under 8.5 | 18.0 | 0.5409 (Medium) | pass | model 59%, market 52% | correlated | role/lineup | same game script as #6275 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6281 | Josh Giddey ast under 8.0 | 9.0 | 0.5739 (Medium) | lean | model 62%, market 55% | correlated | role/lineup | same game script as #6275 (variance); own read: variance |
| 6282 | Daniss Jenkins ast under 5.0 | 13.0 | 0.5412 (Medium) | pass | model 52%, market 54% | correlated | variance | same game script as #6275 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6287 | Zaccharie Risacher pr over 16.5 | 5.0 | 0.5582 (Medium) | pass | model 53%, market 52% | variance | variance | root leg of a 6-leg script loss: #6287, #6289, #6291, #6292, #6303, #6309; logged as a PASS: no money on it; reviewed for calibration |
| 6289 | Oso Ighodaro pr over 10.5 | 5.0 | 0.5412 (Medium) | pass | model 52%, market 50% (against) | correlated | variance | same game script as #6287 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6291 | Devin Booker ra under 8.5 | 9.0 | 0.5464 (Medium) | pass | model 58%, market 56% | correlated | variance | same game script as #6287 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6292 | Cooper Flagg tpm over 1.5 | 0.0 | 0.5504 (Medium) | pass | model 55%, market 54% | correlated | variance | same game script as #6287 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6297 | Kobe Sanders pr over 10.5 | 6.0 | 0.5691 (Medium) | lean | model 58%, market 52% | variance | variance | root leg of a 4-leg script loss: #6297, #6298, #6299, #6304 |
| 6298 | Yanic Konan Niederhäuser ra under 5.5 | 7.0 | 0.5456 (Medium) | pass | model 58%, market 55% | correlated | variance | same game script as #6297 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6299 | Cameron Boozer ra over 9.5 | 7.0 | 0.4708 (Low) | pass | model 53%, market 49% (against) | correlated | variance | same game script as #6297 (variance); own read: model bias; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6301 | Nikola Vučević ra under 10.5 | 16.0 | 0.4807 (Low) | pass | model 42% (against), market 51% | correlated | variance | same game script as #6268 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 6303 | Santi Aldama pa under 11.5 | 20.0 | 0.4439 (Low) | pass | model 41% (against), market 50% | correlated | variance | same game script as #6287 (variance); own read: variance; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 6304 | Baba Miller pr under 13.5 | 20.0 | 0.5087 (Low) | pass | model 45% (against), market 50% (against) | correlated | variance | same game script as #6297 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6306 | Allen Graves pra under 14.5 | 16.0 | 0.5187 (Low) | pass | model 43% (against), market 52% | correlated | variance | same game script as #6268 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6309 | Devin Booker pra under 38.5 | 40.0 | 0.5214 (Low) | pass | model 66%, market 52% | correlated | correlated | same game script as #6287 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6313 | Pascal Siakam pra under 31.5 | 33.0 | 0.5354 (Low) | pass | model 57%, market 50% | correlated | variance | same game script as #6254 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6314 | Kelly Oubre Jr. reb under 4.0 | 8.0 | 0.5322 (Low) | pass | model 70%, market 55% | correlated | correlated | same game script as #6254 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6316 | T.J. McConnell pra under 16.5 | 17.0 | 0.5274 (Low) | pass | model 66%, market 53% | correlated | variance | same game script as #6254 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6317 | Ivica Zubac pts under 13.5 | 14.0 | 0.5239 (Low) | pass | model 61%, market 52% | correlated | role/lineup | same game script as #6254 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6318 | Josh Giddey pra under 26.5 | 27.0 | 0.5224 (Low) | pass | model 62%, market 52% | correlated | correlated | same game script as #6275 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6319 | Obi Toppin pa over 12.5 | 7.0 | 0.5153 (Low) | pass | model 62%, market 53% | correlated | variance | same game script as #6254 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6322 | Kevin Porter Jr. pr over 13.5 | 5.0 | 0.501 (Low) | pass | model 67%, market 50% | correlated | role/lineup | same game script as #6268 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6325 | Luke Hughes nhl_sog over 2.0 | 1.0 | 0.6232 (Medium) | lean | model 63%, market 63% | variance | variance |  |
| 6337 | Dylan Larkin nhl_sog over 2.5 | 1.0 | 0.5067 (Low) | pass | model 56%, market 50% (against) | model bias | variance | logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |

Lessons:
- #6254: Oubre 26 pts+reb (18 pts, 8 reb) in 30 min vs 25.2 projected; scaled 21.8 still over 17.5: rate; no change.
- #6259: Zion 29 pts in 39 min vs 31.3 in a 3-point game; scaled 23.3 still over 22.5: rate plus late-game minutes; no change.
- #6263: Bey 25 pts+reb in 25 min vs 22.2; scaled 22.2 far over 14.5: rate; no change.
- #6264: Demin 9 pts+reb (0 reb) in 17 min vs 21.4; scaled 11.3 still under 12.5: rate; no change.
- #6266: Mikel Brown 10 reb+ast in 31 min vs 28.5 (hand L28 note: 32.4 over his last five); scaled 9.2 still over 7.5: rate, with the minutes the note flagged; no change.
- #6268: Bane 31 pts+reb (29 pts) in 38 min vs 34.9; scaled 28.5 still over 23.5: rate; no change.
- #6269: Murray-Boyles 21 pts+reb in 27 min vs 28.1: half a point over on projected minutes; no change.
- #6271: Walter 6 pts+reb (1-8 from three) in 37 min vs 28.4; scaled 4.6: rate; no change.
- #6273: Shead 2 pts+reb (0 pts) in 17 min vs 28.2; scaled 3.3 still far under 11.5: rate. Toronto was not as priced (Poeltl, priced Out, played 24; Battle, 16 projected, a late scratch) but that does not explain a guard's lost minutes; no change.
- #6275: Robinson 20 pra in 31 min vs 26.7 (4.3 over, under the 5-minute bar); scaled 17.2 would have won: minutes in a 9-point game plus 4-8 from three; no change.
- #6277: Same box as #6275 (Robinson 16 pts in 31 min).
- #6280: Claxton 18 pts in 35 min vs 20.8 projected: Chicago was missing about 47 projected minutes (Hawkins, Sellers and Awaka not in the box, Leonard Miller a coach's DNP) and the center minutes went to him. Rate was also high (scaled 10.7). Change: Chicago's two-way and fringe players were priced into the rotation without being active; noted under L43.
- #6281: Withdrawn before tip (Caleb Wilson feed error; Wilson played 22). Giddey 9 assists in 32 min vs 25.5; scaled 7.2 would have won: Chicago's missing 47 projected minutes (Hawkins, Sellers, Awaka, Miller) went to the starters. Change: none beyond the L43 checks.
- #6282: Jenkins 13 assists in 37 min vs 27.7; scaled 9.7 still far over 5: rate; no change.
- #6287: Risacher 5 pts+reb in 20 min vs 28.7; scaled 7.2 still under 16.5: rate; no change.
- #6289: Ighodaro 5 pts+reb in 29 min vs 23.3; scaled 4.0: rate (Gillespie, priced Out, played 27 and Bouyea, 22 projected, sat); no change.
- #6291: Booker 9 reb+ast in 38 min vs 34.2 (3.8 over); scaled 8.1 would have won: minutes under the 5-minute bar; no change.
- #6292: Flagg 0-4 from three (41 pts, 15 ast); no change.
- #6297: Kobe Sanders 6 pts+reb in 18 min vs 26.5 as the Clippers lost by 22; scaled 8.8 still under 10.5: blowout and rate; no change.
- #6298: Konan Niederhauser 7 reb+ast in 14 min vs 18.1; scaled 9.1: rate; no change.
- #6299: Boozer 7 reb+ast in 20 min vs 21.4: rate; no change.
- #6301: Vucevic 16 reb+ast (12 reb) in 28 min vs 29.7: rate; no change.
- #6303: Aldama 20 pts+ast in 26 min vs 24.9: rate (3-4 from three); no change.
- #6304: Baba Miller 20 pts+reb in 30 min vs 24.6; scaled 16.4 still over 13.5: rate in a blowout; no change.
- #6306: Graves 16 pra in 29 min vs 27.2: rate; no change.
- #6309: Same box as #6291 (Booker 31-5-4 in 38 min).
- #6313: Siakam 33 pra in 34 min vs 29.3 (4.7 over, just under the 5-minute bar); scaled 28.4 would have won: minutes in a 4-point game; no change.
- #6314: Same box as #6254 (Oubre 8 reb in 30 min).
- #6316: McConnell 17 pra in 17 min vs 14.1; scaled 14.1 would have won. Verify's L28 WARN was on this leg (14 projected vs 17 over his last five) and he played exactly 17: the WARN was right; no new change.
- #6317: Zubac played 34 min vs 25.0 projected (6 fouls) in a 4-point game with Utah's Nurkic (21 projected) out; scaled 10.3 flips the leg. Change: none automatic.
- #6318: Same box as #6281 (Giddey 11-7-9 in 32 min).
- #6319: Toppin 7 pts+ast in 17 min vs 21.0; scaled 8.6 still under 12.5: rate; no change.
- #6322: Kevin Porter Jr. left after 5 minutes with a hip injury (questionable for Sunday): injury exit.
- #6325: Luke Hughes 1 shot in 22.9 min vs 26.4 as New Jersey lost 5-1; no change.
- #6337: Larkin 1 shot (1 assist) in 18.5 min; no change.

Detail from the feeds:
- #6325 Luke Hughes: error=HTTPError
- #6337 Dylan Larkin: error=HTTPError

## 2026-12-25: 28 losses from 9 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 6203 | Walker Kessler pr over 24.5 | 22.0 | 0.5594 (Medium) | pass | model 57%, market 50% (against) | variance | variance | root leg of a 6-leg script loss: #6203, #6204, #6206, #6207, #6224, #6229; logged as a PASS: no money on it; reviewed for calibration |
| 6204 | Jake LaRavia pr over 13.0 | 10.0 | 0.5853 (Medium) | pass | model 57%, market 53% | correlated | variance | same game script as #6203 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6206 | Ziaire Williams pr over 11.5 | 6.0 | 0.5546 (Medium) | pass | model 55%, market 50% (against) | correlated | variance | same game script as #6203 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6207 | Quentin Grimes ast under 4.0 | 5.0 | 0.599 (Medium) | lean | model 63%, market 58% | correlated | variance | same game script as #6203 (variance); own read: variance |
| 6208 | Aday Mara pr under 21.5 | 23.0 | 0.5474 (Medium) | pass | model 55%, market 51% | variance | variance | root leg of a 6-leg script loss: #6208, #6209, #6210, #6225, #6230, #6231; logged as a PASS: no money on it; reviewed for calibration |
| 6209 | Kenrich Williams pr over 13.5 | 8.0 | 0.5729 (Medium) | lean | model 55%, market 52% | correlated | variance | same game script as #6208 (variance); own read: variance |
| 6210 | Shai Gilgeous-Alexander ra under 9.5 | 11.0 | 0.543 (Medium) | pass | model 60%, market 55% | correlated | role/lineup | same game script as #6208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6213 | Nikola Jokić pr under 35.5 | 36.0 | 0.5503 (Medium) | pass | model 54%, market 52% | variance | variance | root leg of a 8-leg script loss: #6213, #6215, #6216, #6217, #6226, #6227, #6228, #6232; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6215 | Cameron Johnson pra under 19.5 | 22.0 | 0.5405 (Medium) | pass | model 55%, market 51% | correlated | variance | same game script as #6213 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6216 | Derrick Jones Jr. pr under 16.5 | 18.0 | 0.5734 (Low) | pass | model 69%, market 57% | correlated | role/lineup | same game script as #6213 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6217 | Christian Braun pr under 15.5 | 16.0 | 0.5404 (Medium) | pass | model 54%, market 50% | correlated | variance | same game script as #6213 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6224 | Collin Sexton pra under 19.0 | 23.0 | 0.5282 (Low) | pass | model 61%, market 53% | correlated | variance | same game script as #6203 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6225 | Jaden McDaniels pr under 25.5 | 27.0 | 0.5337 (Low) | pass | model 45% (against), market 52% | correlated | variance | same game script as #6208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6226 | Cameron Johnson pa under 15.5 | 17.0 | 0.4521 (Low) | pass | model 52%, market 49% (against) | correlated | correlated | same game script as #6213 (variance); own read: model bias; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6227 | Nikola Jokić pra under 44.5 | 50.0 | 0.5366 (Low) | pass | model 53%, market 51% | correlated | correlated | same game script as #6213 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6228 | Yaxel Lendeborg ra under 11.5 | 15.0 | 0.4956 (Low) | pass | model 48% (against), market 52% | correlated | variance | same game script as #6213 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 6229 | Matisse Thybulle pra under 10.5 | 15.0 | 0.524 (Low) | pass | model 51%, market 50% | correlated | variance | same game script as #6203 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6230 | Shai Gilgeous-Alexander pts under 32.0 | 38.0 | 0.5086 (Low) | pass | model 62%, market 51% | correlated | correlated | same game script as #6208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6231 | Jaden McDaniels reb over 6.0 | 5.0 | 0.5028 (Low) | pass | model 61%, market 50% | correlated | variance | same game script as #6208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6232 | Nikola Jokić reb under 11.0 | 14.0 | 0.5004 (Low) | pass | model 65%, market 52% | correlated | correlated | same game script as #6213 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6239 | Ben Kindel nhl_sog over 1.5 | 1.0 | 0.5203 (Low) | pass | model 59%, market 51% | variance | variance | root leg of a 2-leg script loss: #6239, #6250; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6241 | Artemi Panarin nhl_sog over 2.5 | 0.0 | 0.4956 (Low) | pass | model 45% (against), market 51% | variance | variance | we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 6243 | Marco Rossi nhl_points under 0.5 | 1.0 | 0.4395 (Low) | pass | model 52%, market 46% (against) | model bias | variance | we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6245 | Zach Werenski nhl_toi over 26.75 | 25.72 | 0.4112 (Low) | pass | model 26% (against) | variance | model bias | we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 6246 | Kiefer Sherwood nhl_hits under 5.0 | 7.0 | 0.6003 (Low) | pass | model 68% | variance | variance | root leg of a 2-leg script loss: #6246, #6247; logged as a PASS: no money on it; reviewed for calibration |
| 6247 | Mitch Marner nhl_pm under 0.5 | 1.0 | 0.5828 (Low) | pass | model 65% | correlated | variance | same game script as #6246 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6250 | Sean Walker nhl_sog over 1.5 | 1.0 | 0.5387 (Low) | pass | model 63%, market 52% | correlated | variance | same game script as #6239 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6251 | Dougie Hamilton nhl_hits over 0.5 | 0.0 | 0.5382 (Low) | pass | model 66% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #6203: Kessler 22 pts+reb (7 pts, 15 reb) in 28 min vs 31.7 projected, as the Lakers lost by 22; minutes 3.7 short (under the 5-minute bar) and scaled 24.9 is a coin-flip over 24.5: blowout script and a cold scoring night; no change.
- #6204: LaRavia 10 pts+reb in 28 min vs 30.5 in the 22-point Lakers loss; scaled 10.9 still under 13: rate (1-5 from three); no change.
- #6206: Ziaire Williams 6 pts+reb in 19 min vs 23.5 in the 22-point Lakers loss; scaled 7.4 still far under 11.5: rate; no change.
- #6207: Grimes 5 assists in 32 min vs 29.5; scaled 4.6 still over 4: one extra assist in a blowout; no change.
- #6208: Mara 23 pts+reb (13 pts, 10 reb) in 25 min vs 26.1; rate, minutes on projection; no change.
- #6209: Kenrich Williams 8 pts+reb (2 pts, 0-3 from three) in 28 min vs 26.4; minutes above projection, scoring rate failed; no change.
- #6210: SGA played 38 min vs 32.1 projected in a 7-point game; Oklahoma City was without five rotation players and Josh Dix (10 projected) did not play (coach's decision). Scaled 9.3 reb+ast flips the leg: the sim's minutes for SGA were low for a thin rotation (last five avg 34.8). Change: read a star's under against his last-five minutes when his team is missing several rotation players.
- #6213: Jokic 36 pts+reb in 36 min vs 35.7: one point over on projected minutes; no change.
- #6215: Cameron Johnson 22 pra in 32 min vs 28.8; scaled 19.8 is a coin-flip over 19.5 after Ryan Nembhard (20 projected) did not play (coach's decision) and Denver's minutes spread; rate plus a small minutes bump; no change.
- #6216: Derrick Jones Jr. played 33 min vs 22.2 projected: Ryan Nembhard (20 projected min) did not play (coach's decision, not on the injury report) and his minutes went largely to Jones. Scaled 12.1 flips the leg. Change: none automatic (a coach's DNP was not knowable before tip); noted under L43's late-change record.
- #6217: Braun 16 pts+reb in 30 min vs 29.2: half a point over on projected minutes; no change.
- #6224: Sexton 23 pra in 20 min vs 18.0; scaled 20.7 still over 19: rate in a blowout loss; no change.
- #6225: McDaniels 27 pts+reb (22 pts) in 36 min vs 38.6 projected; fewer minutes and still over: scoring rate. DiVincenzo played 24 min though the pricer's feed had him Out; no change.
- #6226: Same box as #6215 (Cameron Johnson 15 pts, 2 ast in 32 min).
- #6227: Same box as #6213 (Jokic 22-14-14 in 36 min).
- #6228: Withdrawn before tip on the Draymond Green feed error (Green played 20 min). Lendeborg 15 reb+ast (8 ast) in 36 min vs 31.3; scaled 13.0 still over 11.5: assist rate; no change.
- #6229: Thybulle 15 pra (13 pts, 3-6 from three) in 27 min vs 21.9; scaled 12.2 still over 10.5: shooting rate in a 22-point loss; no change.
- #6230: Same box as #6210 (SGA 38 pts in 38 min vs 32.1 projected).
- #6231: McDaniels 5 rebounds in 36 min vs 38.6; scaled 5.4 still under 6. Same box as #6225 but the opposite failure (points high, rebounds low), so its own read: rebound rate, with DiVincenzo (24 min, priced Out) taking some minutes; no change.
- #6232: Same box as #6213 (Jokic 14 rebounds in 36 min).
- #6239: Kindel 1 shot in 17.9 min in an 8-2 loss; no change.
- #6241: Panarin no shots (2 assists) in 18.4 min; no change.
- #6243: Rossi 1 assist; the label was 44.0% (DraftKings 45.8%), so the published number expected this; no change.
- #6245: L46 shape: no book, label lifted 15.1 points above the simulation's 26.0%; Werenski played 25.72 min. Shown as a pass at 26.0%; counts toward L46.
- #6246: Sherwood 7 hits in 18.9 min vs 15.7; no change.
- #6247: Marner +1 (an assist) in 24.9 min; no change.
- #6250: Walker 1 shot in 19.9 min; no change.
- #6251: Hamilton no hits (4 shots) in 18.8 min; no change.

Detail from the feeds:
- #6239 Ben Kindel: error=HTTPError
- #6241 Artemi Panarin: error=HTTPError
- #6243 Marco Rossi: error=HTTPError
- #6245 Zach Werenski: error=HTTPError
- #6246 Kiefer Sherwood: error=HTTPError
- #6247 Mitch Marner: error=HTTPError
- #6250 Sean Walker: error=HTTPError
- #6251 Dougie Hamilton: error=HTTPError

## 2026-12-24: 3 losses from 3 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 6195 | Cole Caufield nhl_pm under 0.5 | 1.0 | 0.581 (Low) | pass | model 64% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6197 | Anthony Cirelli nhl_fow over 7.5 | 6.0 | 0.4767 (Low) | pass | model 58% | variance | variance | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 6201 | Jaccob Slavin nhl_toi over 20.5 | 20.22 | 0.5088 (Low) | pass | model 72% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #6195: Caufield +1 on an assist in a 3-2 game; no change.
- #6197: Cirelli 6 faceoffs won in 16.4 min; no change.
- #6201: Slavin 20.22 min in Carolina's 8-2 win (blowout minutes); no change.

Detail from the feeds:
- #6195 Cole Caufield: error=HTTPError
- #6197 Anthony Cirelli: error=HTTPError
- #6201 Jaccob Slavin: error=HTTPError

## 2026-12-23: 88 losses from 21 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 6007 | Desmond Bane pra under 26.5 | 35.0 | 0.5531 (Medium) | pass | model 58%, market 52% | variance | variance | root leg of a 11-leg script loss: #6007, #6008, #6009, #6010, #6011, #6012, #6014, #6015, #6017, #6139, #6161; logged as a PASS: no money on it; reviewed for calibration |
| 6008 | Brandon Miller pr under 23.5 | 38.0 | 0.5427 (Medium) | pass | model 57%, market 50% (against) | correlated | variance | same game script as #6007 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6009 | Desmond Bane pr under 22.5 | 31.0 | 0.5478 (Medium) | pass | model 56%, market 51% | correlated | correlated | same game script as #6007 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6010 | Coby White pr over 22.5 | 9.0 | 0.5438 (Medium) | pass | model 48% (against), market 50% | correlated | role/lineup | same game script as #6007 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6011 | Wendell Carter Jr. pr over 19.5 | 13.0 | 0.5506 (Medium) | pass | model 53%, market 50% (against) | correlated | variance | same game script as #6007 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6012 | Grayson Allen pr over 17.5 | 1.0 | 0.5614 (Medium) | pass | model 55%, market 51% | correlated | role/lineup | same game script as #6007 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6014 | Grant Williams pr under 9.5 | 21.0 | 0.5455 (Medium) | pass | model 50%, market 52% | correlated | variance | same game script as #6007 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6015 | Christian Anderson Jr. pr over 8.5 | 4.0 | 0.5679 (Low) | pass | model 61% | correlated | variance | same game script as #6007 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6017 | Wendell Carter Jr. reb over 7.5 | 3.0 | 0.5408 (Medium) | pass | model 55%, market 55% | correlated | correlated | same game script as #6007 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6018 | Nickeil Alexander-Walker pr over 26.5 | 21.0 | 0.5639 (Medium) | pass | model 51%, market 52% | variance | variance | root leg of a 3-leg script loss: #6018, #6020, #6021; logged as a PASS: no money on it; reviewed for calibration |
| 6020 | Dyson Daniels pr over 19.5 | 8.0 | 0.5487 (Medium) | pass | model 51%, market 50% | correlated | variance | same game script as #6018 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6021 | Kingston Flemings pr over 16.5 | 13.0 | 0.5803 (Medium) | lean | model 59%, market 52% | correlated | role/lineup | same game script as #6018 (variance); own read: variance |
| 6029 | James Harden pr under 23.5 | 28.0 | 0.554 (Medium) | pass | model 56%, market 52% | variance | variance | root leg of a 4-leg script loss: #6029, #6030, #6031, #6034; logged as a PASS: no money on it; reviewed for calibration |
| 6030 | Jarrett Allen pra under 23.5 | 32.0 | 0.5435 (Medium) | pass | model 52%, market 52% | correlated | variance | same game script as #6029 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6031 | Kyshawn George pr under 22.5 | 28.0 | 0.5857 (Medium) | pass | model 60%, market 55% | correlated | role/lineup | same game script as #6029 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6034 | Sam Merrill pr over 12.5 | 9.0 | 0.6063 (Medium) | lean | model 58%, market 56% | correlated | variance | same game script as #6029 (variance); own read: variance |
| 6037 | Day'Ron Sharpe pr over 16.5 | 14.0 | 0.5456 (Medium) | pass | model 48% (against), market 51% | variance | variance | root leg of a 3-leg script loss: #6037, #6040, #6043; logged as a PASS: no money on it; reviewed for calibration |
| 6040 | Egor Dëmin pr under 12.5 | 13.0 | 0.5438 (Medium) | pass | model 57%, market 50% (against) | correlated | variance | same game script as #6037 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6043 | Carter Bryant pts under 6.5 | 8.0 | 0.5413 (Medium) | pass | model 52%, market 54% | correlated | variance | same game script as #6037 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6046 | VJ Edgecombe pr over 20.5 | 8.0 | 0.5713 (Medium) | pass | model 52%, market 53% | variance | variance | root leg of a 4-leg script loss: #6046, #6047, #6049, #6163; logged as a PASS: no money on it; reviewed for calibration |
| 6047 | Dominick Barlow pr over 11.5 | 5.0 | 0.5473 (Medium) | pass | model 52%, market 50% (against) | correlated | variance | same game script as #6046 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6049 | Anfernee Simons pts under 10.5 | 12.0 | 0.5681 (Medium) | pass | model 61%, market 55% | correlated | role/lineup | same game script as #6046 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6054 | Donovan Clingan pr over 20.5 | 15.0 | 0.5481 (Medium) | pass | model 52%, market 50% (against) | variance | variance | root leg of a 4-leg script loss: #6054, #6056, #6059, #6060; logged as a PASS: no money on it; reviewed for calibration |
| 6056 | Toumani Camara pr under 18.5 | 32.0 | 0.555 (Medium) | pass | model 51%, market 53% | correlated | variance | same game script as #6054 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6059 | Baylor Scheierman pr over 10.5 | 10.0 | 0.5506 (Medium) | pass | model 55%, market 50% (against) | correlated | variance | same game script as #6054 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6060 | Sam Hauser pr over 8.5 | 2.0 | 0.5753 (Medium) | pass | model 59%, market 52% | correlated | variance | same game script as #6054 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6065 | Davion Mitchell pr over 15.5 | 14.0 | 0.5748 (Medium) | pass | model 52%, market 53% | variance | variance | root leg of a 7-leg script loss: #6065, #6067, #6069, #6070, #6072, #6075, #6134; logged as a PASS: no money on it; reviewed for calibration |
| 6067 | Pelle Larsson pr over 14.5 | 11.0 | 0.5405 (Medium) | pass | model 48% (against), market 50% (against) | correlated | variance | same game script as #6065 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6069 | Bobby Portis Jr. pr over 12.5 | 6.0 | 0.5609 (Medium) | pass | model 52%, market 52% | correlated | variance | same game script as #6065 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6070 | Tre Jones pts under 12.5 | 15.0 | 0.5428 (Medium) | pass | model 57%, market 52% | correlated | variance | same game script as #6065 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6072 | Buddy Hield pr under 11.5 | 29.0 | 0.5433 (Medium) | pass | model 54%, market 51% | correlated | variance | same game script as #6065 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6075 | Davion Mitchell ast under 8.5 | 9.0 | 0.5503 (Medium) | pass | model 56%, market 54% | correlated | correlated | same game script as #6065 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6078 | Josh Hart pra under 23.5 | 27.0 | 0.577 (Medium) | pass | model 60%, market 55% | variance | role/lineup | root leg of a 10-leg script loss: #6078, #6079, #6080, #6081, #6083, #6085, #6086, #6088, #6142, #6153; logged as a PASS: no money on it; reviewed for calibration |
| 6079 | Mikal Bridges pra under 22.5 | 32.0 | 0.5433 (Medium) | pass | model 54%, market 52% | correlated | variance | same game script as #6078 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6080 | Ace Bailey pra under 20.5 | 26.0 | 0.5579 (Medium) | pass | model 57%, market 53% | correlated | variance | same game script as #6078 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6081 | Ace Bailey pr under 18.5 | 25.0 | 0.5677 (Medium) | pass | model 58%, market 53% | correlated | correlated | same game script as #6078 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6083 | Josh Hart pr under 17.5 | 18.0 | 0.5587 (Medium) | pass | model 56%, market 52% | correlated | correlated | same game script as #6078 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6085 | Jaxson Hayes pra under 15.5 | 18.0 | 0.5596 (Medium) | pass | model 57%, market 53% | correlated | variance | same game script as #6078 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6086 | Brice Sensabaugh pr over 14.5 | 10.0 | 0.5507 (Medium) | pass | model 53%, market 50% (against) | correlated | variance | same game script as #6078 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6088 | Josh Hart ra under 12.5 | 16.0 | 0.5578 (Medium) | pass | model 63%, market 56% | correlated | correlated | same game script as #6078 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6091 | Cameron Boozer pr over 19.5 | 14.0 | 0.5457 (Medium) | pass | model 47% (against), market 51% | variance | variance | root leg of a 4-leg script loss: #6091, #6092, #6094, #6095; logged as a PASS: no money on it; reviewed for calibration |
| 6092 | Jamal Shead pra under 17.5 | 20.0 | 0.5447 (Medium) | pass | model 58%, market 51% | correlated | variance | same game script as #6091 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6094 | Cameron Boozer ra under 10.0 | 11.0 | 0.566 (Medium) | pass | model 51%, market 60% | correlated | correlated | same game script as #6091 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6095 | Kris Murray pr over 9.5 | 7.0 | 0.547 (Medium) | pass | model 47% (against), market 51% | correlated | variance | same game script as #6091 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6096 | Jalen Green pr over 21.5 | 19.0 | 0.5575 (Medium) | pass | model 57%, market 50% (against) | model bias | variance | root leg of a 2-leg script loss: #6096, #6098; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6098 | Saddiq Bey pr under 18.5 | 22.0 | 0.5517 (Medium) | pass | model 58%, market 51% | correlated | role/lineup | same game script as #6096 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6104 | Rudy Gobert pra under 24.5 | 44.0 | 0.5501 (Medium) | pass | model 52%, market 53% | variance | variance | root leg of a 8-leg script loss: #6104, #6108, #6109, #6110, #6111, #6112, #6141, #6145; logged as a PASS: no money on it; reviewed for calibration |
| 6108 | Rudy Gobert pr under 22.5 | 41.0 | 0.5691 (Medium) | pass | model 55%, market 54% | correlated | correlated | same game script as #6104 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6109 | Jonathan Kuminga pr under 21.5 | 31.0 | 0.5551 (Medium) | pass | model 59%, market 51% | correlated | variance | same game script as #6104 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6110 | Kyle Kuzma pts under 13.5 | 23.0 | 0.5567 (Medium) | pass | model 61%, market 53% | correlated | role/lineup | same game script as #6104 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6111 | AJ Green pra under 12.5 | 19.0 | 0.5622 (Medium) | pass | model 53%, market 54% | correlated | role/lineup | same game script as #6104 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6112 | AJ Green pr under 10.5 | 17.0 | 0.5621 (Medium) | pass | model 53%, market 53% | correlated | correlated | same game script as #6104 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6115 | Aaron Nesmith pra under 21.5 | 29.0 | 0.5452 (Medium) | pass | model 65%, market 55% | variance | variance | root leg of a 7-leg script loss: #6115, #6118, #6119, #6120, #6121, #6122, #6151; logged as a PASS: no money on it; reviewed for calibration |
| 6118 | Obi Toppin pr under 15.5 | 30.0 | 0.542 (Medium) | pass | model 56%, market 50% (against) | correlated | variance | same game script as #6115 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6119 | Aaron Nesmith pts under 14.5 | 24.0 | 0.5726 (Medium) | pass | model 62%, market 55% | correlated | correlated | same game script as #6115 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6120 | Jordan Goodwin pr over 13.5 | 9.0 | 0.5477 (Medium) | pass | model 54%, market 49% (against) | correlated | variance | same game script as #6115 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6121 | Jordan Goodwin reb over 4.5 | 3.0 | 0.5507 (Medium) | pass | model 51%, market 57% | correlated | correlated | same game script as #6115 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6122 | Andrew Nembhard reb under 3.0 | 5.0 | 0.5418 (Medium) | pass | model 70%, market 55% | correlated | variance | same game script as #6115 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6123 | Cooper Flagg pr under 36.5 | 46.0 | 0.5495 (Medium) | pass | model 54%, market 52% | variance | variance | root leg of a 4-leg script loss: #6123, #6124, #6138, #6160; logged as a PASS: no money on it; reviewed for calibration |
| 6124 | Morez Johnson Jr. pra under 20.5 | 21.0 | 0.5452 (Medium) | pass | model 51%, market 53% | correlated | role/lineup | same game script as #6123 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6129 | DeMar DeRozan pr over 8.5 | 1.0 | 0.5791 (Low) | pass | model 67% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 6130 | Brandin Podziemski pr under 20.5 | 29.0 | 0.5479 (Medium) | pass | model 54%, market 51% | variance | variance | root leg of a 3-leg script loss: #6130, #6131, #6132; logged as a PASS: no money on it; reviewed for calibration |
| 6131 | Gui Santos pr over 13.5 | 3.0 | 0.578 (Medium) | pass | model 51%, market 54% | correlated | variance | same game script as #6130 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6132 | Kobe Sanders pr under 11.5 | 20.0 | 0.5447 (Medium) | pass | model 52%, market 52% | correlated | variance | same game script as #6130 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6134 | Nic Claxton reb under 6.5 | 9.0 | 0.4709 (Low) | pass | model 64%, market 48% (against) | correlated | variance | same game script as #6065 (variance); own read: model bias; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6138 | Morez Johnson Jr. pa under 13.5 | 16.0 | 0.4665 (Low) | pass | model 47% (against), market 52% | correlated | correlated | same game script as #6123 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 6139 | Ryan Kalkbrenner ra under 8.5 | 15.0 | 0.48 (Low) | pass | model 51%, market 49% (against) | correlated | variance | same game script as #6007 (variance); own read: model bias; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6141 | LaMelo Ball ra under 12.5 | 13.0 | 0.5037 (Low) | pass | model 61%, market 50% | correlated | variance | same game script as #6104 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6142 | Jusuf Nurkić ra over 13.5 | 8.0 | 0.4802 (Low) | pass | model 48% (against), market 52% | correlated | variance | same game script as #6078 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 6145 | Ryan Rollins pra under 27.5 | 30.0 | 0.5225 (Low) | pass | model 64%, market 52% | correlated | role/lineup | same game script as #6104 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6151 | Kelly Oubre Jr. ra under 5.5 | 7.0 | 0.5335 (Low) | pass | model 67%, market 53% | correlated | variance | same game script as #6115 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6153 | Lauri Markkanen pra under 27.5 | 36.0 | 0.5213 (Low) | pass | model 63%, market 52% | correlated | role/lineup | same game script as #6078 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6160 | De'Andre Hunter ast over 1.5 | 1.0 | 0.5027 (Low) | pass | model 65% | correlated | variance | same game script as #6123 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6161 | Tristan da Silva pa over 14.5 | 13.0 | 0.5023 (Low) | pass | model 57%, market 52% | correlated | variance | same game script as #6007 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6163 | Anfernee Simons pra under 13.5 | 16.0 | 0.5 (Low) | pass | model 59%, market 50% (against) | correlated | correlated | same game script as #6046 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6165 | Rasmus Sandin nhl_points under 0.5 | 3.0 | 0.5902 (Medium) | pass | model 70%, market 60% | variance | variance | root leg of a 3-leg script loss: #6165, #6168, #6190; logged as a PASS: no money on it; reviewed for calibration |
| 6168 | Alex Ovechkin nhl_points under 0.5 | 1.0 | 0.5935 (Medium) | pass | model 68%, market 61% | correlated | variance | same game script as #6165 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6169 | Jack Quinn nhl_points over 0.5 | 0.0 | 0.6483 (Medium) | lean | model 50% (against), market 61% | variance | model bias | root leg of a 3-leg script loss: #6169, #6178, #6188; closest possible loss (missed by the minimum) |
| 6172 | Joel Farabee nhl_points over 0.5 | 0.0 | 0.6136 (Medium) | lean | model 55%, market 55% | variance | model bias | root leg of a 2-leg script loss: #6172, #6173; closest possible loss (missed by the minimum) |
| 6173 | Simon Nemec nhl_pm under 0.5 | 1.0 | 0.5742 (Low) | pass | model 61% | correlated | variance | same game script as #6172 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6178 | Luke Evangelista nhl_sog over 1.5 | 1.0 | 0.5302 (Low) | pass | model 66% | correlated | variance | same game script as #6169 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6183 | Alexander Wennberg nhl_points under 0.5 | 2.0 | 0.5129 (Low) | pass | model 65%, market 52% | variance | variance | root leg of a 2-leg script loss: #6183, #6184; logged as a PASS: no money on it; reviewed for calibration |
| 6184 | Trevor Connelly nhl_sog under 2.5 | 3.0 | 0.5588 (Low) | pass | model 56%, market 53% | correlated | variance | same game script as #6183 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6185 | Quinton Byfield nhl_points under 0.5 | 1.0 | 0.4517 (Low) | pass | model 61%, market 45% (against) | model bias | variance | we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6188 | Tage Thompson nhl_sog under 3.5 | 6.0 | 0.5358 (Low) | pass | model 57% | correlated | variance | same game script as #6169 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6190 | Alex Tuch nhl_sog under 2.5 | 6.0 | 0.5215 (Low) | pass | model 53%, market 49% (against) | correlated | variance | same game script as #6165 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6192 | Emmitt Finnie nhl_sog over 1.5 | 1.0 | 0.5075 (Low) | pass | model 55% | variance | variance | root leg of a 2-leg script loss: #6192, #6193; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6193 | Michael Brandsegg-Nygård nhl_sog over 1.5 | 1.0 | 0.4931 (Low) | pass | model 50%, market 49% (against) | correlated | variance | same game script as #6192 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |

Lessons:
- #6007: Bane 35 pra in 39 min vs 33.3 projected; scaled 29.9 still over 26.5: rate, in a 15-point loss; no change.
- #6008: Miller 38 pts+reb (35 pts) in 39 min vs 30.7; his minutes rose after Coby White and Grayson Allen left injured, but scaled 29.9 is still far over 23.5: rate; no change.
- #6009: Same box as #6007 (Bane 31 pts+reb in 39 min).
- #6010: Coby White left with a left groin injury and did not return (ESPN): 13 min vs 30.2 projected, 9 pts+reb.
- #6011: Carter Jr. 13 pts+reb in 35 min vs 31.0 (5 fouls); more minutes, lower rate; no change.
- #6012: Grayson Allen left with a right knee injury and did not return (ESPN): 8 min vs 34.3 projected, 1 pts+reb.
- #6014: Grant Williams 21 pts+reb in 26 min vs 20.7; scaled 16.7 still over 9.5: rate (3-4 from three); no change.
- #6015: Christian Anderson Jr. 4 pts+reb in 23 min vs 20.5 (6 assists); no change.
- #6017: Same box as #6011 (Carter Jr. 3 rebounds in 35 min).
- #6018: Alexander-Walker 21 pts+reb in 32 min vs 33.7 in a 27-point Atlanta win; no change.
- #6020: Daniels 8 pts+reb in 31 min vs 33.2; no change.
- #6021: Flemings 26 min vs 35.4 projected in a 27-point Atlanta win: blowout minutes; scaled to projected minutes 17.7 would have cleared 16.5.
- #6029: Harden 28 pts+reb in 36 min vs 32.6; scaled 25.4 still over 23.5; no change.
- #6030: Jarrett Allen 32 pra in 26 min vs 27.5; rate; no change.
- #6031: Anthony Davis (34 projected min, day-to-day at pricing) was downgraded shortly before tip-off and ruled out with back soreness (ESPN); George took the load: 28 pts+reb (26 pts) in 35 min vs 31.6.
- #6034: Merrill 9 pts+reb in 30 min vs 27.7 (2-6 from three); minutes on projection; L45 leg; no change.
- #6037: Sharpe 14 pts+reb in 24 min, on projection; no change.
- #6040: Demin 13 pts+reb in 21 min, on projection (3-13 from three); lost by half a point; no change.
- #6043: Carter Bryant 8 pts in 17 min vs 24.5 (fouled out); fewer minutes, still over 6.5; no change.
- #6046: Edgecombe 8 pts+reb in 29 min vs 35.6 in a 27-point Philadelphia loss; scaled 9.8 still far under 20.5: rate; no change.
- #6047: Barlow 5 pts+reb in 13 min vs 18.0 in a 27-point loss; scaled 6.9 still under 11.5; no change.
- #6049: Simons 26 min vs 20.0 projected in a 27-point Philadelphia loss: garbage-time minutes; scaled to projected minutes 9.2 would have stayed under 10.5.
- #6054: Clingan 15 pts+reb in 31 min vs 27.5 (5 fouls); rate; no change.
- #6056: Camara 32 pts+reb (6-11 from three) in 41 min vs 34.7; scaled 27.1 still over 18.5: rate; no change.
- #6059: Scheierman 10 pts+reb in 28 min vs 19.7 (Garza and Harper Jr. did not play); more minutes, lower rate; no change.
- #6060: Hauser 2 pts+reb in 16 min vs 19.6 (0-2 from three); scaled 2.5; no change.
- #6065: Davion Mitchell 14 pts+reb in 32 min, on projection, in a 33-point Miami loss; no change.
- #6067: Larsson 11 pts+reb in 24 min vs 26.8 in a 33-point loss; no change.
- #6069: Portis 6 pts+reb in 16 min, on projection; no change.
- #6070: Tre Jones 15 pts in 22 min vs 19.7 (Patrick Williams and Essengue ruled out); scaled 13.4 still over 12.5; no change.
- #6072: Hield 29 pts+reb (7-11 from three) in 20 min vs 16.3; scaled 23.6: rate; no change.
- #6075: Same box as #6065 (Mitchell 9 assists in 32 min).
- #6078: Hart 41 min vs 31.9 projected (last five 27-35); scaled to projected minutes 21.0 would have stayed under 23.5; New York lost by 13.
- #6079: Bridges 32 pra in 40 min vs 35.0 (7-14 from three); scaled 28.0 still over 22.5; no change.
- #6080: Ace Bailey 26 pra in 31 min vs 28.7; scaled 24.1 still over 20.5; no change.
- #6081: Same box as #6080 (Bailey 25 pts+reb).
- #6083: Same box as #6078 (Hart 41 min).
- #6085: Hayes 18 pra in 20 min vs 21.6; rate; no change.
- #6086: Sensabaugh 10 pts+reb in 24 min vs 21.7; no change.
- #6088: Same box as #6078 (Hart 41 min).
- #6091: Boozer 14 pts+reb in 21 min vs 22.8 in a 37-point Memphis win; no change.
- #6092: Shead 20 pra in 23 min vs 24.3 (Poeltl and Battle out); rate; no change.
- #6094: Same box as #6091 (Boozer 11 reb+ast).
- #6095: Kris Murray 7 pts+reb in 22 min vs 24.2; no change.
- #6096: Jalen Green 19 pts+reb in 35 min vs 32.7; the under on the same line (#6148, history list) won. The two sides were priced 55.8% and 51.7%, more than 100% between them; the under was the L45 leg; no change.
- #6098: Bey 31 min vs 25.2 projected; scaled to projected minutes 17.9 would have stayed under 18.5.
- #6104: Gobert 44 pra (18 reb) in 40 min vs 30.5; scaled 33.5 still far over 24.5: minutes and rate; no change.
- #6108: Same box as #6104 (Gobert 41 pts+reb).
- #6109: Kuminga 31 pts+reb in 37 min vs 29.9; scaled 25.1 still over 21.5; no change.
- #6110: Nate Ament (22 projected min, day-to-day at pricing) was ruled out and Gary Trent Jr. (16) did not play; Kuzma played 31 min vs 24.2 and scored 23.
- #6111: With Ament ruled out and Trent Jr. not playing, AJ Green played 32 min vs 22.3 projected: 19 pra.
- #6112: Same box as #6111 (AJ Green 17 pts+reb in 32 min).
- #6115: Nesmith 29 pra in 26 min vs 27.1; rate; no change.
- #6118: Toppin 30 pts+reb (5-9 from three) in 23 min vs 18.5; scaled 24.1 still over 15.5; no change.
- #6119: Same box as #6115 (Nesmith 24 pts).
- #6120: Goodwin 9 pts+reb in 24 min, on projection, in a 29-point Phoenix loss; no change.
- #6121: Same box as #6120 (Goodwin 3 rebounds).
- #6122: Nembhard 5 rebounds in 27 min vs 30.6; no change.
- #6123: Flagg 46 pts+reb (39 pts) in 38 min vs 36.4; rate; no change.
- #6124: Naji Marshall (22 projected min) was ruled out after pricing; Morez Johnson Jr. played 33 min vs 26.3, and scaled to projected minutes 16.7 would have stayed under 20.5.
- #6129: DeRozan 1 pts+reb in 6 min vs 18.0 in a 22-point Denver win (13 and 17 min in his two before); no injury reported; scaled 3.0 still under 8.5; no change.
- #6130: Podziemski 29 pts+reb in 37 min vs 32.3; scaled 25.3 still over 20.5; no change.
- #6131: Santos 3 pts+reb in 23 min vs 24.4; no change.
- #6132: Kobe Sanders 20 pts+reb in 26 min vs 24.0; rate; no change.
- #6134: Claxton 9 rebounds in 20 min vs 22.7; priced 47% (the model leaned to the over); no change.
- #6138: Same box as #6124 (Marshall out; Morez Johnson Jr. 33 min vs 26.3).
- #6139: Kalkbrenner 15 reb+ast in 31 min vs 22.2 after Coby White and Grayson Allen left injured; scaled 10.7 still over 8.5 (withdrawn: More-only line); no change.
- #6141: LaMelo Ball 13 reb+ast in 31 min, on projection; lost by half a point; no change.
- #6142: Nurkic 8 reb+ast in 17 min vs 21.8; scaled 10.3 still under 13.5; no change.
- #6145: With Ament ruled out and Trent Jr. not playing, Rollins played 37 min vs 27.3; scaled to projected minutes 22.1 would have stayed under 27.5 (withdrawn: line moved).
- #6151: Oubre 7 reb+ast in 26 min vs 24.2 (it carried the L28 hand note, last five 28.0); scaled 6.5 still over 5.5; no change.
- #6153: Markkanen 40 min vs 28.4 projected; scaled to projected minutes 25.6 would have stayed under 27.5 (withdrawn: line moved).
- #6160: Hunter 1 assist in 25 min vs 32.1 (5 fouls); scaled 1.3 still under 1.5; no change.
- #6161: da Silva 13 pts+ast in 39 min vs 33.1; more minutes, lower rate, in a 15-point Orlando loss; no change.
- #6163: Same box as #6049: Simons 26 min vs 20.0 in a 27-point loss; 16 pra.
- #6165: Sandin 2 goals and an assist in 22.6 min; no change.
- #6168: Ovechkin 1 assist in 11.5 min as Washington scored 6; no change.
- #6169: L40 shape: priced 64.8% above both the simulation (49.5%) and DraftKings (60.8%); Quinn had 1 shot and no point in 17.8 min. Counts toward L40.
- #6172: L40 shape: priced 61.4% above both the simulation (55.4%) and DraftKings (54.8%); Farabee had no shot and no point in 15.7 min. Counts toward L40.
- #6173: Nemec a goal and an assist, +1, in 22.1 min; no change.
- #6178: Evangelista 1 shot in 17.5 min (on projection); no change.
- #6183: Wennberg 2 assists in 23.6 min (5:19 on the power play); no change.
- #6184: Connelly 3 shots in 20.8 min vs 17.5; no change.
- #6185: Byfield 1 assist; the label (45.2%) followed DraftKings (44.9%), not the simulation's 61% under, so the published number expected this; no change.
- #6188: Thompson 6 shots, 2 goals and 2 assists in 16.5 min; no change.
- #6190: Tuch 6 shots and a hat trick in 20.8 min; no change.
- #6192: Finnie 1 shot in 18.8 min; no change.
- #6193: Brandsegg-Nygard 1 shot (5 hits) in 13.0 min; no change.

Detail from the feeds:
- #6165 Rasmus Sandin: error=HTTPError
- #6168 Alex Ovechkin: error=HTTPError
- #6169 Jack Quinn: error=HTTPError
- #6172 Joel Farabee: error=HTTPError
- #6173 Simon Nemec: error=HTTPError
- #6178 Luke Evangelista: error=HTTPError
- #6183 Alexander Wennberg: error=HTTPError
- #6184 Trevor Connelly: error=HTTPError
- #6185 Quinton Byfield: error=HTTPError
- #6188 Tage Thompson: error=HTTPError
- #6190 Alex Tuch: error=HTTPError
- #6192 Emmitt Finnie: error=HTTPError
- #6193 Michael Brandsegg-Nygård: error=HTTPError

## 2026-12-22: 28 losses from 13 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 5946 | Ja'Kobe Walter tpm over 1.5 | 1.0 | 0.6092 (Medium) | lean | model 60%, market 60% | variance | variance | root leg of a 4-leg script loss: #5946, #5948, #5963, #5970; closest possible loss (missed by the minimum) |
| 5948 | Trae Young tpm over 2.0 | 1.0 | 0.5429 (Medium) | pass | model 50%, market 54% | correlated | variance | same game script as #5946 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5951 | Isaiah Joe pr over 17.5 | 14.0 | 0.5435 (Medium) | pass | model 51%, market 50% (against) | variance | variance | root leg of a 3-leg script loss: #5951, #5953, #5954; logged as a PASS: no money on it; reviewed for calibration |
| 5953 | Bennett Stirtz pr over 12.5 | 7.0 | 0.544 (Medium) | pass | model 55%, market 49% (against) | correlated | variance | same game script as #5951 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5954 | Paul Reed ra under 9.0 | 10.0 | 0.6852 (Medium) | lean | model 70%, market 70% | correlated | variance | same game script as #5951 (variance); own read: variance |
| 5956 | Yaxel Lendeborg pr over 26.5 | 17.0 | 0.5534 (Medium) | pass | model 54%, market 51% | variance | variance | root leg of a 3-leg script loss: #5956, #5962, #5964; logged as a PASS: no money on it; reviewed for calibration |
| 5962 | Morez Johnson Jr. pr under 16.5 | 29.0 | 0.5263 (Low) | pass | model 50% (against), market 50% (against) | correlated | variance | same game script as #5956 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5963 | Will Riley pts under 7.5 | 13.0 | 0.515 (Low) | pass | model 44% (against), market 52% | correlated | variance | same game script as #5946 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5964 | Gui Santos pa under 14.5 | 21.0 | 0.4619 (Low) | pass | model 50%, market 51% | correlated | variance | same game script as #5956 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5970 | AJ Dybantsa pr under 24.5 | 29.0 | 0.5327 (Low) | pass | model 53%, market 50% (against) | correlated | variance | same game script as #5946 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5972 | Morgan Geekie nhl_points over 0.5 | 0.0 | 0.6068 (Medium) | pass | model 51%, market 53% | variance | model bias | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5974 | Juraj Slafkovský nhl_sog over 2.0 | 1.0 | 0.6004 (Medium) | lean | model 55%, market 62% | variance | variance | root leg of a 2-leg script loss: #5974, #5989 |
| 5975 | Connor Brown nhl_points over 0.5 | 0.0 | 0.597 (Medium) | lean | model 49% (against), market 52% | variance | model bias | root leg of a 3-leg script loss: #5975, #5988, #6001; closest possible loss (missed by the minimum) |
| 5977 | William Karlsson nhl_sog under 2.0 | 4.0 | 0.5812 (Medium) | pass | model 57%, market 56% | variance | variance | root leg of a 2-leg script loss: #5977, #5991; logged as a PASS: no money on it; reviewed for calibration |
| 5981 | Miro Heiskanen nhl_assists under 0.5 | 1.0 | 0.4426 (Low) | pass | model 58%, market 47% (against) | model bias | variance | root leg of a 2-leg script loss: #5981, #5996; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5982 | John Carlson nhl_assists under 0.5 | 1.0 | 0.4629 (Low) | pass | model 64%, market 48% (against) | model bias | variance | root leg of a 2-leg script loss: #5982, #6003; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5983 | Quinton Byfield nhl_points under 0.5 | 1.0 | 0.4747 (Low) | pass | model 60%, market 50% (against) | model bias | variance | root leg of a 3-leg script loss: #5983, #5984, #5998; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5984 | Artemi Panarin nhl_sog over 2.5 | 1.0 | 0.47 (Low) | pass | model 48% (against), market 48% (against) | correlated | variance | same game script as #5983 (model bias); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5986 | Jacob Trouba nhl_sog under 1.5 | 2.0 | 0.5218 (Low) | pass | model 48% (against), market 51% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5988 | Adam Fox nhl_assists over 0.5 | 0.0 | 0.5031 (Low) | pass | model 49% (against), market 48% (against) | correlated | variance | same game script as #5975 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5989 | Zach Werenski nhl_toi over 26.75 | 25.02 | 0.4355 (Low) | pass | model 36% (against) | correlated | variance | same game script as #5974 (variance); own read: variance; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5991 | Jackson LaCombe nhl_assists over 0.5 | 0.0 | 0.5436 (Low) | pass | model 46% (against), market 54% | correlated | variance | same game script as #5977 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5993 | Ryan O'Reilly nhl_pm under 0.5 | 1.0 | 0.582 (Low) | pass | model 65% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5996 | Jason Robertson nhl_pm under 0.5 | 1.0 | 0.5759 (Low) | pass | model 62% | correlated | role/lineup | same game script as #5981 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5998 | Quinn Hughes nhl_toi over 28.0 | 25.75 | 0.5364 (Low) | pass | model 81% | correlated | role/lineup | same game script as #5983 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 6001 | Nico Hischier nhl_hits over 0.5 | 0.0 | 0.5145 (Low) | pass | model 59% | correlated | variance | same game script as #5975 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 6002 | Zach Benson nhl_assists over 0.5 | 0.0 | 0.5142 (Low) | pass | model 51%, market 49% (against) | model bias | variance | logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6003 | Justin Barron nhl_hits over 0.5 | 0.0 | 0.5107 (Low) | pass | model 57% | correlated | variance | same game script as #5982 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #5946: Walter 1-2 from three in 31 min vs 30 projected; minutes on projection; no change.
- #5948: Young 1-5 from three in 34 min, on projection; no change.
- #5951: Joe 14 pts+reb (0 rebounds) in 30 min vs 26.9; no change.
- #5953: Stirtz 7 pts+reb in 25 min vs 27.2; scaled 7.6 still under 12.5; no change.
- #5954: Reed 10 reb+ast in 21 min vs 18.8 (withdrawn on the second-book FAIL: PrizePicks 9.0 vs Dabble 6.5); gap under the 5-minute bar; no change.
- #5956: Lendeborg 17 pts+reb in 33 min vs 36 projected; scaled 18.5 still under 26.5; no change.
- #5962: Morez Johnson Jr. 29 pts+reb (13 reb) in 31 min vs 27; scaled 25.3 still over 16.5: rate, not minutes. L45 leg; no new change.
- #5963: Riley 13 pts in 26 min vs 24.1; scaled 12.1 still over 7.5; no change.
- #5964: Santos 21 pts+ast in 27 min, on projection (4-6 from three); no change.
- #5970: Dybantsa 29 pts+reb in 35 min vs 33.5; scaled 27.8 still over 24.5. L45 leg; no new change.
- #5972: L40 shape: points over priced 61% above the simulation (51%) and DraftKings (53%); 0 points in 16 min on projection. Keep reporting L40 legs at the market's price.
- #5974: Slafkovsky 1 shot in 19.5 min vs 18.0 (3:18 PP); minutes on projection; no change.
- #5975: L40 shape (flagged on the page): points over priced 60% above the simulation (49%) and DraftKings (52%); 0 points in 21.8 min. Quoted at DraftKings' 52%, kept out of entries.
- #5977: Karlsson 4 shots in 15.8 min vs 17.9; fewer minutes, more shots; no change.
- #5981: Heiskanen 1 assist in 22.9 min vs 27.1; the leg was priced at 44% (history list), so the model already leaned to the over; no change.
- #5982: Carlson 1 assist in 20.8 min, on projection; priced at 46% (history list), the model leaned to the over; no change.
- #5983: Byfield 1 goal in 18.4 min vs 22.2 in a 6-goal LA win; priced at 47%, the model leaned to the over; no change.
- #5984: Panarin 1 shot (1 goal, 3 assists) in 16.3 min vs 20.2 in a 6-goal LA win; scaled 1.2 still under 2.5; no change.
- #5986: Trouba 2 shots in 21.2 min, near projection; no change.
- #5988: Fox 0 assists in 23.4 min, on projection; no change.
- #5989: Werenski 25:01 vs 26.0 projected, line 26.75; the simulation was against the over (36%); no change.
- #5991: LaCombe 0 assists in 23.8 min vs 26.3 (4:00 PP); no change.
- #5993: O'Reilly +1 (1 goal) in 21.4 min vs 18.9; no change.
- #5996: Robertson left late in the first period with a lower-body injury (ESPN) after scoring; 5:42 played vs 19.4 projected, finishing +1 for a plus/minus under.
- #5998: Quinn Hughes 25:45 vs 30.0 projected in a 6-goal Minnesota loss: blowout minutes, not a projection miss on a normal night.
- #6001: Hischier 0 hits in 20.7 min, on projection; no change.
- #6002: Benson 0 assists (1 goal) in 21.2 min vs 23.3; no change.
- #6003: Barron 0 hits in 18.5 min vs 17.5; no change.

Detail from the feeds:
- #5972 Morgan Geekie: error=HTTPError
- #5974 Juraj Slafkovský: error=HTTPError
- #5975 Connor Brown: error=HTTPError
- #5977 William Karlsson: error=HTTPError
- #5981 Miro Heiskanen: error=HTTPError
- #5982 John Carlson: error=HTTPError
- #5983 Quinton Byfield: error=HTTPError
- #5984 Artemi Panarin: error=HTTPError
- #5986 Jacob Trouba: error=HTTPError
- #5988 Adam Fox: error=HTTPError
- #5989 Zach Werenski: error=HTTPError
- #5991 Jackson LaCombe: error=HTTPError
- #5993 Ryan O'Reilly: error=HTTPError
- #5996 Jason Robertson: error=HTTPError
- #5998 Quinn Hughes: error=HTTPError
- #6001 Nico Hischier: error=HTTPError
- #6002 Zach Benson: error=HTTPError
- #6003 Justin Barron: error=HTTPError

## 2026-12-21: 46 losses from 18 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 5820 | Jalen Suggs pr under 23.5 | 24.0 | 0.5424 (Medium) | pass | model 51%, market 52% | variance | variance | root leg of a 9-leg script loss: #5820, #5822, #5823, #5826, #5827, #5828, #5829, #5883, #5894; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5822 | Anthony Black pr over 18.5 | 16.0 | 0.5614 (Medium) | pass | model 57%, market 51% | correlated | variance | same game script as #5820 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5823 | Tristan da Silva pr over 18.0 | 17.0 | 0.5624 (Medium) | pass | model 56%, market 51% | correlated | variance | same game script as #5820 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5826 | Wendell Carter Jr. reb over 8.5 | 7.0 | 0.5427 (Medium) | pass | model 56%, market 52% | correlated | role/lineup | same game script as #5820 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5827 | Jalen Suggs reb over 5.0 | 2.0 | 0.5653 (Medium) | pass | model 67%, market 56% | correlated | correlated | same game script as #5820 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5828 | Kevin Porter Jr. reb over 4.0 | 3.0 | 0.5432 (Medium) | pass | model 57%, market 52% | correlated | variance | same game script as #5820 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5829 | Desmond Bane reb over 3.5 | 2.0 | 0.5412 (Medium) | pass | model 54%, market 53% | correlated | variance | same game script as #5820 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5835 | Meleek Thomas pr over 11.5 | 9.0 | 0.5484 (Medium) | pass | model 54%, market 50% (against) | model bias | variance | root leg of a 3-leg script loss: #5835, #5836, #5882; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5836 | James Wiseman pr over 9.5 | 4.0 | 0.55 (Medium) | pass | model 51%, market 51% | correlated | variance | same game script as #5835 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5841 | Dean Wade pr over 7.5 | 7.0 | 0.5864 (Medium) | lean | model 60%, market 53% | variance | variance | closest possible loss (missed by the minimum) |
| 5848 | Donovan Clingan tpm over 0.5 | 0.0 | 0.5467 (Medium) | pass | model 55%, market 54% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5850 | Norman Powell pra under 27.5 | 45.0 | 0.5446 (Medium) | pass | model 59%, market 51% | variance | variance | root leg of a 7-leg script loss: #5850, #5851, #5852, #5855, #5899, #5903, #5905; logged as a PASS: no money on it; reviewed for calibration |
| 5851 | Tre Jones pra under 19.5 | 21.0 | 0.5429 (Medium) | pass | model 50% (against), market 53% | correlated | variance | same game script as #5850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5852 | Josh Giddey pr under 18.5 | 24.0 | 0.5452 (Medium) | pass | model 53%, market 52% | correlated | role/lineup | same game script as #5850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5855 | Ryan Conwell pr over 10.5 | 4.0 | 0.5401 (Medium) | pass | model 53%, market 49% (against) | correlated | variance | same game script as #5850 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5858 | Dejounte Murray pra under 22.5 | 28.0 | 0.5401 (Medium) | pass | model 52%, market 52% | variance | variance | root leg of a 5-leg script loss: #5858, #5860, #5861, #5863, #5864; logged as a PASS: no money on it; reviewed for calibration |
| 5860 | Dejounte Murray pr under 18.5 | 23.0 | 0.5601 (Medium) | pass | model 54%, market 54% | correlated | correlated | same game script as #5858 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5861 | Khaman Maluach pr over 15.5 | 9.0 | 0.5467 (Medium) | pass | model 54%, market 50% (against) | correlated | variance | same game script as #5858 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5863 | LaMelo Ball reb over 4.5 | 4.0 | 0.5414 (Medium) | pass | model 53%, market 53% | correlated | variance | same game script as #5858 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5864 | Ayo Dosunmu reb over 4.0 | 2.0 | 0.5484 (Medium) | pass | model 60%, market 52% | correlated | variance | same game script as #5858 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5866 | Kel'el Ware pr over 24.5 | 22.0 | 0.5444 (Medium) | pass | model 67%, market 54% | variance | role/lineup | root leg of a 4-leg script loss: #5866, #5868, #5890, #5901; logged as a PASS: no money on it; reviewed for calibration |
| 5868 | Julian Champagnie pr over 19.5 | 15.0 | 0.5639 (Medium) | pass | model 55%, market 52% | correlated | variance | same game script as #5866 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5871 | Cam Spencer pr over 20.5 | 17.0 | 0.5625 (Medium) | pass | model 55%, market 51% | variance | variance | root leg of a 2-leg script loss: #5871, #5873; logged as a PASS: no money on it; reviewed for calibration |
| 5873 | Zion Williamson reb over 5.0 | 3.0 | 0.5671 (Medium) | pass | model 54%, market 56% | correlated | variance | same game script as #5871 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5874 | Luka Dončić pr under 40.5 | 45.0 | 0.5428 (Medium) | pass | model 58%, market 50% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 5879 | Brook Lopez ra over 5.5 | 1.0 | 0.5772 (Medium) | lean | model 58%, market 61% | variance | variance |  |
| 5882 | Jose Alvarado ra under 5.5 | 8.0 | 0.4519 (Low) | pass | model 78%, market 45% (against) | correlated | role/lineup | same game script as #5835 (model bias); own read: model bias; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5883 | Nikola Vučević pra under 22.5 | 28.0 | 0.4965 (Low) | pass | model 40% (against), market 50% (against) | correlated | variance | same game script as #5820 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5890 | Dylan Harper pra under 34.5 | 42.0 | 0.4968 (Low) | pass | model 49% (against), market 48% (against) | correlated | variance | same game script as #5866 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5894 | Jalen Suggs pa under 23.5 | 33.0 | 0.458 (Low) | pass | model 53%, market 50% | correlated | correlated | same game script as #5820 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5899 | Matas Buzelis pra under 22.5 | 26.0 | 0.5288 (Low) | pass | model 56%, market 50% (against) | correlated | role/lineup | same game script as #5850 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5901 | Tobias Harris reb over 5.5 | 3.0 | 0.5165 (Low) | pass | model 54%, market 50% (against) | correlated | variance | same game script as #5866 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5903 | Isaac Okoro ast over 1.5 | 1.0 | 0.5156 (Low) | pass | model 60%, market 53% | correlated | variance | same game script as #5850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5905 | Klay Thompson pra under 18.5 | 21.0 | 0.5092 (Low) | pass | model 62%, market 51% | correlated | role/lineup | same game script as #5850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5912 | Simon Nemec nhl_sog under 1.5 | 2.0 | 0.5254 (Low) | pass | model 54% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5913 | Quinn Hughes nhl_sog under 2.5 | 3.0 | 0.5122 (Low) | pass | model 48% (against) | variance | variance | root leg of a 2-leg script loss: #5913, #5937; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5914 | Dylan Larkin nhl_sog under 2.5 | 4.0 | 0.5115 (Low) | pass | model 47% (against) | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 5918 | Nick Schmaltz nhl_sog over 2.0 | 1.0 | 0.588 (Medium) | lean | model 63%, market 58% | variance | variance | root leg of a 2-leg script loss: #5918, #5923 |
| 5919 | Mitch Marner nhl_assists over 0.5 | 0.0 | 0.523 (Low) | pass | model 49% (against), market 50% | variance | variance | root leg of a 2-leg script loss: #5919, #5921; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5921 | Taylor Hall nhl_sog over 1.5 | 0.0 | 0.4938 (Low) | pass | model 59%, market 48% (against) | correlated | variance | same game script as #5919 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5923 | Mikhail Sergachev nhl_toi over 23.5 | 20.73 | 0.4221 (Low) | pass | model 31% (against) | correlated | variance | same game script as #5918 (variance); own read: variance; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5925 | Adam Fantilli nhl_points under 0.5 | 2.0 | 0.4987 (Low) | pass | model 62%, market 52% | variance | variance | root leg of a 2-leg script loss: #5925, #5928; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5928 | Zach Werenski nhl_toi over 27.5 | 27.15 | 0.3883 (Low) | pass | model 18% (against) | correlated | model bias | same game script as #5925 (variance); own read: variance; we priced this side at 39%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5929 | Aleksander Barkov nhl_assists over 0.5 | 0.0 | 0.5285 (Low) | pass | model 40% (against), market 53% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5936 | Rasmus Dahlin nhl_sog over 2.5 | 1.0 | 0.4945 (Low) | pass | model 49% (against) | variance | variance | we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5937 | Brandt Clarke nhl_sog under 1.5 | 3.0 | 0.5107 (Low) | pass | model 47% (against) | correlated | variance | same game script as #5913 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #5820: Suggs 24 pts+reb in 25 min vs 32.8 projected in a 33-point Orlando win; fewer minutes and still over (scaled 31.5); no change.
- #5822: Black 16 pts+reb in 28 min vs 31.1 projected in the 33-point blowout; scaled 17.8 still under 18.5; no change.
- #5823: Da Silva 17 pts+reb in 31 min vs 33.5; gap 2.5 is under the 5-minute bar (scaled 18.4 would have won); no change.
- #5826: Carter Jr. 26 min vs 32.4 projected in a 33-point Orlando win (bench minutes late); scaled to projected minutes 8.7 rebounds would have won.
- #5827: Same player as #5820 (Suggs): 2 rebounds in the same 25-minute blowout box.
- #5828: Porter Jr. 3 rebounds in 19 min vs 25.1; scaled 4.0 only reaches the line; no change.
- #5829: Bane 2 rebounds in 27 min vs 34.8 in the blowout; scaled 2.6 still under 3.5; no change.
- #5835: Meleek Thomas 9 pts+reb in 18 min vs 20.5; scaled 10.2 still under 11.5; priced at the market's level, not above both; no change.
- #5836: Wiseman 4 pts+reb in 12 min vs 14.5; scaled 4.8 still under; no change.
- #5841: Wade 7 pts+reb in 21 min vs 24.2 in an 11-point loss; gap 3.2 is under the 5-minute bar (scaled 8.1 would have won); no change.
- #5848: Clingan 0 threes on 0 attempts in 21 min vs 25.1 in a 17-point loss; no change.
- #5850: Powell 40 points in 36 min vs 27.2; scaled 34.0 still over 27.5: rate, not minutes; no change.
- #5851: Tre Jones 21 pra in 20 min vs 20.6, on projection; no change.
- #5852: Giddey 35 min vs 26.7 projected in a 6-point loss at Miami (14 assists); scaled to projected minutes 18.3 pts+reb would have won.
- #5855: Conwell 4 pts+reb in 15 min vs 22.4 (Klay Thompson took his minutes); scaled 6.0 still under 10.5; no change.
- #5858: Murray 28 pra in 31 min vs 26.3; gap 4.7 is under the 5-minute bar and scaled 23.8 still over; no change.
- #5860: Same box as #5858 (Murray pra under).
- #5861: Maluach 9 pts+reb in 23 min vs 24.7, on projection; no change.
- #5863: Ball 4 rebounds in 35 min vs 32.3 (39 points); no change.
- #5864: Dosunmu 2 rebounds in 24 min vs 37.1 projected; scaled 3.1 still under 4.0; no change.
- #5866: Ware 25 min vs 32.9 projected in a 15-point Milwaukee loss (Nance 30, Sims 20); scaled to projected minutes 29.0 pts+reb would have won.
- #5868: Champagnie 15 pts+reb in 35 min vs 32.9 (2-10 from three); no change.
- #5871: Spencer 17 pts+reb in 34 min vs 31.2; more minutes, still under; no change.
- #5873: Zion 3 rebounds in 29 min vs 34.9; scaled 3.6 still under 5.0; no change.
- #5874: Doncic played (the team layer had him out) and scored 45 pts+reb in 36 min vs 32; gap 4.0 is under the 5-minute bar; no change.
- #5879: Lopez 1 reb+ast (0 rebounds) in 20 min vs 22.7 in a 38-point Clippers loss; L42 leg (Denver by 11.5), kept out of entries; no new change.
- #5882: Alvarado 29 min vs 14.0 projected with Brunson, McBride and Clarkson all out: the minutes sharing spread the missing guards' minutes over 11 players instead of the backup point guard; scaled 4.1 would have won.
- #5883: Vucevic 28 pra in 26 min vs 30.3; fewer minutes, still over; no change.
- #5890: Harper 42 pra in 32 min vs 31.8, on projection (30 points); no change.
- #5894: Same player as #5820 (Suggs): 33 pts+ast with 11 assists in the same box.
- #5899: Buzelis 31 min vs 25.7 projected in a 6-point loss at Miami; scaled to projected minutes 21.6 pra would have won.
- #5901: Harris 3 rebounds in 26 min vs 21.8; more minutes, fewer rebounds; thin-sample leg (3 games with the Spurs); no change.
- #5903: Okoro 1 assist in 25 min vs 26.7, on projection; no change.
- #5905: Klay Thompson 30 min vs 22.6 projected (Conwell 15 vs 22.4: Miami's rotation shifted); scaled to projected minutes 15.8 pra would have won.
- #5912: Nemec 2 shots in 23.9 min, on projection (4:17 PP); no change.
- #5913: Quinn Hughes 3 shots in 25.8 min vs 30.0 projected in a 6-goal loss; fewer minutes, more shots; no change.
- #5914: Larkin 4 shots in 19.2 min vs 16.9; the over on the same line (#5935) was also listed and won: both sides priced at 50-51%, no edge either way; no change.
- #5918: Schmaltz 1 shot in 18.4 min, exactly on projection, with 5:21 on the power play; no change.
- #5919: Marner scored 2 goals but no assists in 21.3 min, on projection; no change.
- #5921: Hall 0 shots in 15.2 min, on projection; no change.
- #5923: Sergachev 20.7 min vs 20.8 projected; the simulation was against the over (31%); no change.
- #5925: Fantilli 2 goals in 17.4 min vs 20.0; no change.
- #5928: No-book leg lifted 21 points above the simulation (18%): Werenski played 27:09 vs the 27.5 line; flagged as a pass. Keep treating lifted no-book legs as passes.
- #5929: Barkov 0 assists (1 goal) in 21.9 min with 7:17 on the power play; the simulation was against (40%); no change.
- #5936: Dahlin 1 shot in 21.2 min vs 25.3; scaled 1.2 still under 2.5; the under on the same line (#5909) was listed and won; no change.
- #5937: Clarke 3 shots in 19.7 min vs 21.7; fewer minutes, more shots; no change.

Detail from the feeds:
- #5912 Simon Nemec: error=HTTPError
- #5913 Quinn Hughes: error=HTTPError
- #5914 Dylan Larkin: error=HTTPError
- #5918 Nick Schmaltz: error=HTTPError
- #5919 Mitch Marner: error=HTTPError
- #5921 Taylor Hall: error=HTTPError
- #5923 Mikhail Sergachev: error=HTTPError
- #5925 Adam Fantilli: error=HTTPError
- #5928 Zach Werenski: error=HTTPError
- #5929 Aleksander Barkov: error=HTTPError
- #5936 Rasmus Dahlin: error=HTTPError
- #5937 Brandt Clarke: error=HTTPError

## 2026-12-20: 55 losses from 15 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 5697 | Cedric Coward pra under 32.5 | 40.0 | 0.554 (Medium) | pass | model 59%, market 52% | variance | variance | root leg of a 5-leg script loss: #5697, #5698, #5701, #5704, #5711; logged as a PASS: no money on it; reviewed for calibration |
| 5698 | Cedric Coward pr under 28.5 | 37.0 | 0.5561 (Medium) | pass | model 59%, market 52% | correlated | correlated | same game script as #5697 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5701 | Dejounte Murray pr over 18.5 | 18.0 | 0.5641 (Medium) | pass | model 52%, market 54% | correlated | variance | same game script as #5697 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5704 | Jaylen Wells pr over 12.5 | 11.0 | 0.5638 (Medium) | pass | model 50% (against), market 55% | correlated | variance | same game script as #5697 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5711 | Jordan Goodwin ast over 2.5 | 2.0 | 0.5904 (Medium) | pass | model 63%, market 59% | correlated | role/lineup | same game script as #5697 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5714 | James Harden pra under 31.5 | 34.0 | 0.5513 (Medium) | pass | model 56%, market 52% | variance | variance | root leg of a 7-leg script loss: #5714, #5716, #5717, #5718, #5719, #5765, #5784; logged as a PASS: no money on it; reviewed for calibration |
| 5716 | Keyonte George pts under 19.5 | 21.0 | 0.5417 (Medium) | pass | model 59%, market 52% | correlated | role/lineup | same game script as #5714 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5717 | Brice Sensabaugh pr over 14.5 | 11.0 | 0.5579 (Medium) | pass | model 58%, market 52% | correlated | variance | same game script as #5714 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5718 | Jaxson Hayes pr under 12.5 | 26.0 | 0.5653 (Medium) | pass | model 52%, market 55% | correlated | variance | same game script as #5714 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5719 | Meleek Thomas pr over 11.5 | 7.0 | 0.5408 (Medium) | pass | model 57%, market 50% (against) | correlated | variance | same game script as #5714 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5720 | Giannis Antetokounmpo pra under 45.5 | 49.0 | 0.5437 (Medium) | pass | model 58%, market 51% | variance | variance | root leg of a 6-leg script loss: #5720, #5721, #5722, #5725, #5727, #5728; logged as a PASS: no money on it; reviewed for calibration |
| 5721 | Bam Adebayo pra under 32.5 | 47.0 | 0.5762 (Medium) | pass | model 61%, market 54% | correlated | variance | same game script as #5720 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5722 | Giannis Antetokounmpo pts under 28.5 | 33.0 | 0.5528 (Medium) | pass | model 60%, market 54% | correlated | correlated | same game script as #5720 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5725 | Ryan Conwell pra over 11.5 | 3.0 | 0.578 (Medium) | lean | model 62%, market 66% | correlated | variance | same game script as #5720 (variance); own read: variance |
| 5727 | Bobby Portis Jr. ra under 6.5 | 10.0 | 0.5408 (Medium) | pass | model 62%, market 55% | correlated | variance | same game script as #5720 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5728 | Pelle Larsson ast over 2.5 | 0.0 | 0.5565 (Medium) | pass | model 59%, market 56% | correlated | variance | same game script as #5720 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5729 | Nickeil Alexander-Walker pr over 26.5 | 25.0 | 0.5497 (Medium) | pass | model 56%, market 51% | variance | variance | root leg of a 2-leg script loss: #5729, #5766; logged as a PASS: no money on it; reviewed for calibration |
| 5736 | Stephon Castle pr over 22.5 | 20.0 | 0.5463 (Medium) | pass | model 56%, market 51% | variance | variance | root leg of a 7-leg script loss: #5736, #5737, #5738, #5740, #5743, #5744, #5771; logged as a PASS: no money on it; reviewed for calibration |
| 5737 | Devin Vassell pra under 19.5 | 32.0 | 0.5402 (Medium) | pass | model 50%, market 52% | correlated | variance | same game script as #5736 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5738 | Julian Champagnie pr under 16.5 | 33.0 | 0.5456 (Medium) | pass | model 58%, market 51% | correlated | variance | same game script as #5736 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5740 | Yves Missi pra under 12.5 | 19.0 | 0.5423 (Medium) | pass | model 50% (against), market 53% | correlated | variance | same game script as #5736 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5743 | Yves Missi pts under 4.5 | 9.0 | 0.541 (Medium) | pass | model 51%, market 54% | correlated | correlated | same game script as #5736 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5744 | Jalen Green ast under 3.5 | 5.0 | 0.5443 (Medium) | pass | model 52%, market 54% | correlated | variance | same game script as #5736 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5745 | Ausar Thompson pra under 25.5 | 27.0 | 0.5519 (Medium) | pass | model 56%, market 52% | variance | variance | root leg of a 4-leg script loss: #5745, #5747, #5752, #5785; logged as a PASS: no money on it; reviewed for calibration |
| 5747 | Ausar Thompson pr under 19.5 | 20.0 | 0.5418 (Medium) | pass | model 55%, market 51% | correlated | correlated | same game script as #5745 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5752 | Ausar Thompson pts under 11.5 | 12.0 | 0.5748 (Medium) | lean | model 58%, market 57% | correlated | correlated | same game script as #5745 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 5755 | Kel'el Ware reb over 9.5 | 6.0 | 0.5432 (Medium) | pass | model 56%, market 53% | variance | variance | root leg of a 5-leg script loss: #5755, #5756, #5772, #5774, #5776; logged as a PASS: no money on it; reviewed for calibration |
| 5756 | Brandin Podziemski ast over 4.0 | 3.0 | 0.5467 (Medium) | pass | model 54%, market 56% | correlated | variance | same game script as #5755 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5757 | Aaron Nesmith pr under 18.5 | 20.0 | 0.5495 (Medium) | pass | model 58%, market 51% | variance | variance | root leg of a 5-leg script loss: #5757, #5761, #5763, #5780, #5783; logged as a PASS: no money on it; reviewed for calibration |
| 5761 | Darius Garland ast under 7.0 | 13.0 | 0.5794 (Medium) | pass | model 62%, market 56% | correlated | role/lineup | same game script as #5757 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5763 | T.J. McConnell ast under 5.0 | 6.0 | 0.5451 (Medium) | pass | model 53%, market 54% | correlated | variance | same game script as #5757 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5765 | Jaren Jackson Jr. pts over 11.5 | 10.0 | 0.4744 (Low) | pass | model 46% (against), market 52% | correlated | variance | same game script as #5714 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5766 | Kingston Flemings pra under 23.5 | 28.0 | 0.5183 (Low) | pass | model 44% (against), market 51% | correlated | variance | same game script as #5729 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5771 | Carter Bryant pra under 12.5 | 14.0 | 0.5324 (Low) | pass | model 47% (against), market 52% | correlated | variance | same game script as #5736 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5772 | Kel'el Ware pa under 16.5 | 22.0 | 0.4347 (Low) | pass | model 43% (against), market 51% | correlated | correlated | same game script as #5755 (variance); own read: variance; we priced this side at 43%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5774 | Ousmane Dieng pra under 15.5 | 23.0 | 0.4797 (Low) | pass | model 60%, market 48% (against) | correlated | variance | same game script as #5755 (variance); own read: model bias; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5776 | Ryan Rollins pra under 24.5 | 36.0 | 0.5335 (Low) | pass | model 57%, market 50% (against) | correlated | variance | same game script as #5755 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5780 | Andrew Nembhard pra under 24.5 | 36.0 | 0.5271 (Low) | pass | model 56%, market 49% (against) | correlated | variance | same game script as #5757 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5783 | Max Strus pr under 14.5 | 30.0 | 0.5051 (Low) | pass | model 69%, market 50% | correlated | role/lineup | same game script as #5757 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5784 | Jusuf Nurkić pts over 6.5 | 4.0 | 0.5045 (Low) | pass | model 56%, market 53% | correlated | variance | same game script as #5714 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5785 | Kevin Huerter tpm under 1.5 | 3.0 | 0.5045 (Low) | pass | model 58%, market 54% | correlated | variance | same game script as #5745 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5789 | Mavrik Bourque nhl_sog under 2.0 | 3.0 | 0.6008 (Medium) | lean | model 58%, market 57% | variance | variance | root leg of a 3-leg script loss: #5789, #5790, #5808 |
| 5790 | Nico Hischier nhl_sog over 2.0 | 1.0 | 0.5819 (Medium) | pass | model 61%, market 58% | correlated | variance | same game script as #5789 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5793 | Brandon Montour nhl_sog under 2.0 | 3.0 | 0.6155 (Medium) | pass | model 57%, market 59% | variance | variance | root leg of a 2-leg script loss: #5793, #5796; logged as a PASS: no money on it; reviewed for calibration |
| 5796 | Bobby McMann nhl_sog under 2.0 | 4.0 | 0.6016 (Medium) | pass | model 50% (against), market 59% | correlated | variance | same game script as #5793 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5799 | Artemi Panarin nhl_sog over 2.5 | 1.0 | 0.5081 (Low) | pass | model 56%, market 50% (against) | model bias | variance | root leg of a 2-leg script loss: #5799, #5809; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5803 | Jean-Gabriel Pageau nhl_blocks over 0.5 | 0.0 | 0.4798 (Low) | pass | model 52% | variance | variance | root leg of a 2-leg script loss: #5803, #5818; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5804 | Jamie Benn nhl_points under 0.5 | 3.0 | 0.5142 (Low) | pass | model 64%, market 53% | variance | variance | root leg of a 3-leg script loss: #5804, #5812, #5814; logged as a PASS: no money on it; reviewed for calibration |
| 5808 | Arseny Gritsyuk nhl_points over 0.5 | 0.0 | 0.5439 (Low) | pass | model 48% (against), market 47% (against) | correlated | model bias | same game script as #5789 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5809 | Josh Doan nhl_points under 0.5 | 2.0 | 0.4859 (Low) | pass | model 58%, market 51% | correlated | variance | same game script as #5799 (model bias); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5810 | A.J. Greer nhl_hits under 3.5 | 4.0 | 0.5856 (Low) | pass | model 63% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5812 | Josh Morrissey nhl_toi under 24.0 | 29.95 | 0.5942 (Low) | pass | model 77% | correlated | role/lineup | same game script as #5804 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5814 | Kyle Connor nhl_toi under 22.0 | 22.23 | 0.556 (Low) | pass | model 61% | correlated | variance | same game script as #5804 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5816 | Zemgus Girgensons nhl_hits over 3.0 | 2.0 | 0.5241 (Low) | pass | model 62% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 5818 | Mika Zibanejad nhl_blocks over 0.5 | 0.0 | 0.486 (Low) | pass | model 55% | correlated | variance | same game script as #5803 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #5697: Coward 31 pts in 36 min vs 29.8 projected (7-14 from three); scaled to projected minutes 33.1 still over 32.5; no change.
- #5698: Same box as #5697 (Coward pra under): the 31-point night broke both.
- #5701: Murray 18 pts+reb in 32 min vs 27.1 projected; more minutes and still under; no change.
- #5704: Wells 11 pts+reb in 23 min vs 22.7 projected; minutes on projection; no change.
- #5711: Goodwin 20 min vs 27 projected in a ten-man Phoenix rotation (Bouyea 16, Kennard 14, Fleming 14); scaled to projected minutes 2.7 assists would have won.
- #5714: Harden 34 pra in 34 min vs 32.2 projected; minutes near projection; no change.
- #5716: George 36 min vs 30.1 projected in a 4-point loss at Cleveland; scaled to projected minutes 17.6 points would have won.
- #5717: Sensabaugh 11 pts+reb in 19 min vs 22.9 projected; scaled 13.3 still under 14.5; no change.
- #5718: Hayes 26 pts+reb in 28 min vs 20 projected; scaled to projected minutes 18.6 still over 12.5: rate, not minutes; no change.
- #5719: Meleek Thomas 7 pts+reb in 20 min, exactly on projection; no change.
- #5720: Giannis 49 pra in 33 min vs 28.7 projected; gap 4.3 is under the 5-minute bar (scaled 42.6 would have won); no change.
- #5721: Adebayo 47 pra (15 reb) in 34 min vs 29.9; scaled 41.3 still over 32.5: rate, not minutes; no change.
- #5722: Same box as #5720 (Giannis pra under): 33 points broke both.
- #5725: Conwell 3 pra in 24 min vs 22.6 projected (1-7 shooting) in a 12-point Miami win; minutes were there. L42 leg (over with a 13.5 spread), kept out of entries; no new change.
- #5727: Portis 10 reb+ast in 19 min vs 15.8; scaled 8.3 still over 6.5; no change.
- #5728: Larsson 0 assists in 30 min vs 24.2 projected; more minutes, no assists; no change.
- #5729: Alexander-Walker 25 pts+reb in 36 min vs 33.9 projected; minutes on projection; no change.
- #5736: Castle 20 pts+reb in 32 min vs 33.1 (9 assists instead); no change.
- #5737: Vassell 32 pra in 31 min vs 31.8 projected; minutes on projection; no change.
- #5738: Champagnie 33 pts+reb in 33 min vs 29.3; scaled 29.3 still over 16.5: rate, not minutes; no change.
- #5740: Missi 19 pra in 19 min vs 20 projected; minutes on projection; no change.
- #5743: Same box as #5740 (Missi pra under).
- #5744: Green 5 assists in 32 min vs 29; scaled 4.5 still over 3.5; no change.
- #5745: Ausar Thompson 27 pra in 30 min vs 28.8 projected; minutes on projection; no change.
- #5747: Same box as #5745 (Thompson pra under).
- #5752: Same box as #5745 (Thompson pra under): 12 points vs 11.5.
- #5755: Ware 6 reb in 32 min vs 30.4 projected; minutes on projection; no change.
- #5756: Podziemski 3 assists in 34 min vs 31.6; no change.
- #5757: Nesmith 20 pts+reb in 31 min vs 29; scaled 18.7 still over 18.5; no change.
- #5761: L43 roster error: Garland 37 min vs 27.5 projected; the Clippers' minutes still included three players traded to Denver, so the guards' minutes came out low. Same cause as the withdrawn Clippers legs.
- #5763: McConnell 6 assists in 16 min vs 16.8 projected; minutes on projection; no change.
- #5765: Jackson Jr. 10 pts in 21 min vs 18.2; more minutes, fewer points; the simulation was against (46%); no change.
- #5766: Flemings 28 pra in 36 min vs 35 projected; minutes on projection. L45 leg (above both sim and DraftKings); no new change.
- #5771: Bryant 14 pra in 30 min vs 26.5; gap 3.5 is under the 5-minute bar (scaled 12.4 would have won). L45 leg; no new change.
- #5772: Same player as #5755 (Ware): pts+ast under and reb over both lost in the same box.
- #5774: Dieng 23 pra in 24 min vs 20.3; scaled 19.5 still over 15.5; no change.
- #5776: Rollins 36 pra in 29 min vs 26.3; scaled 32.6 still over 24.5: rate, not minutes; no change.
- #5780: Nembhard 36 pra (10 ast) in 33 min vs 30.9; scaled 33.7 still over 24.5; no change.
- #5783: L43 roster error (withdrawn by hand): Strus 36 min vs 21.1 projected once the traded players' 68 minutes were redistributed; the withdrawal was right.
- #5784: Nurkic 4 pts in 20 min vs 22.4 projected (8 reb, 6 ast); scaled 4.5 still under; no change.
- #5785: Huerter 3 threes in 29 min vs 28 projected; minutes on projection; no change.
- #5789: Bourque 3 shots in 14.4 min vs 16.2 projected; fewer minutes, more shots; no change.
- #5790: Hischier 1 shot in 19.5 min vs 20.3 projected; minutes on projection; no change.
- #5793: Montour 3 shots in 21.5 min vs 24.4 projected; fewer minutes, more shots; no change.
- #5796: McMann 4 shots in 13.5 min vs 15.2 projected; no change.
- #5799: Panarin 1 shot in 19 min vs 20.6 projected; not L40 or no-book shape (simulation 56% for the over); no change.
- #5803: Pageau 0 blocks in 15.1 min, on projection; no change.
- #5804: Benn 3 points in 19.2 min vs 13.8 (4:46 PP); scaled 2.2 still over 0.5; no change.
- #5808: L40 shape: points over priced 54% above the simulation (48%) and DraftKings (47%); went 0 in 16.1 min on projection. Keep reporting L40 legs at the market's price and out of entries.
- #5809: Doan 2 goals in 19.9 min on projection; no change.
- #5810: Greer 4 hits in 10.4 min vs 11.4 projected; missed by one; no change.
- #5812: Morrissey 29:57 vs 22.6 projected (line 24.0) while Winnipeg trailed; all six defencemen played, so it was usage while chasing, not an injury. No-book leg cut from the simulation's 77%: the projection sat below the line with no book to check it.
- #5814: Connor 22.2 min vs 21.5 projected, line 22.0: lost by 14 seconds; no change.
- #5816: Girgensons 2 hits in 13.4 min vs 17.4; scaled 2.6 still under 3.0; no change.
- #5818: Zibanejad 0 blocks in 22.7 min vs 21.2 projected; no change.

Detail from the feeds:
- #5789 Mavrik Bourque: error=HTTPError
- #5790 Nico Hischier: error=HTTPError
- #5793 Brandon Montour: error=HTTPError
- #5796 Bobby McMann: error=HTTPError
- #5799 Artemi Panarin: error=HTTPError
- #5803 Jean-Gabriel Pageau: error=HTTPError
- #5804 Jamie Benn: error=HTTPError
- #5808 Arseny Gritsyuk: error=HTTPError
- #5809 Josh Doan: error=HTTPError
- #5810 A.J. Greer: error=HTTPError
- #5812 Josh Morrissey: error=HTTPError
- #5814 Kyle Connor: error=HTTPError
- #5816 Zemgus Girgensons: error=HTTPError
- #5818 Mika Zibanejad: error=HTTPError

## 2026-12-19: 35 losses from 11 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 5627 | Ja Morant pr under 23.5 | 34.0 | 0.5549 (Medium) | pass | model 58%, market 52% | variance | variance | root leg of a 8-leg script loss: #5627, #5628, #5629, #5630, #5633, #5634, #5659, #5660; logged as a PASS: no money on it; reviewed for calibration |
| 5628 | Donovan Clingan pr over 20.5 | 14.0 | 0.5872 (Medium) | pass | model 50%, market 55% | correlated | variance | same game script as #5627 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5629 | Toumani Camara pr under 18.5 | 26.0 | 0.5407 (Medium) | pass | model 50% (against), market 52% | correlated | variance | same game script as #5627 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5630 | Grayson Allen pr over 16.5 | 12.0 | 0.5559 (Medium) | pass | model 54%, market 50% | correlated | variance | same game script as #5627 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5633 | Christian Anderson Jr. pr over 9.5 | 5.0 | 0.5463 (Medium) | pass | model 53%, market 49% (against) | correlated | variance | same game script as #5627 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5634 | Sidy Cissoko pr over 9.5 | 4.0 | 0.5568 (Medium) | pass | model 55%, market 50% (against) | correlated | variance | same game script as #5627 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5637 | Onyeka Okongwu pr over 22.5 | 17.0 | 0.564 (Medium) | pass | model 58%, market 50% | variance | variance | root leg of a 7-leg script loss: #5637, #5638, #5639, #5640, #5643, #5656, #5663; logged as a PASS: no money on it; reviewed for calibration |
| 5638 | Dyson Daniels pr over 19.5 | 17.0 | 0.5547 (Medium) | pass | model 54%, market 50% (against) | correlated | variance | same game script as #5637 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5639 | Anthony Black pr over 18.5 | 9.0 | 0.5431 (Medium) | pass | model 48% (against), market 50% (against) | correlated | variance | same game script as #5637 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5640 | Goga Bitadze pr over 18.5 | 16.0 | 0.5522 (Medium) | pass | model 56%, market 49% (against) | correlated | role/lineup | same game script as #5637 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5643 | Kingston Flemings pr over 16.5 | 14.0 | 0.5575 (Medium) | pass | model 56%, market 50% (against) | correlated | variance | same game script as #5637 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5644 | Daniel Gafford pr over 21.5 | 12.0 | 0.5543 (Low) | pass | model 51%, market 51% | variance | variance | root leg of a 2-leg script loss: #5644, #5646; logged as a PASS: no money on it; reviewed for calibration |
| 5646 | Zaccharie Risacher pr under 15.5 | 20.0 | 0.5475 (Medium) | pass | model 53%, market 52% | correlated | role/lineup | same game script as #5644 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5647 | Austin Reaves pr over 32.5 | 31.0 | 0.5628 (Medium) | lean | model 49% (against), market 52% | variance | variance | root leg of a 2-leg script loss: #5647, #5658; closest possible loss (missed by the minimum) |
| 5656 | Nickeil Alexander-Walker pra under 30.5 | 37.0 | 0.5098 (Low) | pass | model 45% (against), market 50% | correlated | variance | same game script as #5637 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5658 | Quentin Grimes pra under 25.5 | 35.0 | 0.4899 (Low) | pass | model 58%, market 49% (against) | correlated | variance | same game script as #5647 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5659 | Grant Williams pts over 6.5 | 5.0 | 0.4656 (Low) | pass | model 57%, market 48% (against) | correlated | role/lineup | same game script as #5627 (variance); own read: model bias; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5660 | Jayson Kent pra under 9.5 | 10.0 | 0.4847 (Low) | pass | model 33% (against) | correlated | variance | same game script as #5627 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5663 | Desmond Bane ast under 3.5 | 4.0 | 0.5148 (Low) | pass | model 57%, market 49% (against) | correlated | variance | same game script as #5637 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5667 | Jason Robertson nhl_sog under 3.0 | 6.0 | 0.5875 (Low) | pass | model 46% (against), market 58% | variance | variance | root leg of a 4-leg script loss: #5667, #5669, #5695, #5696; logged as a PASS: no money on it; reviewed for calibration |
| 5669 | Miro Heiskanen nhl_points over 0.5 | 0.0 | 0.6003 (Low) | pass | model 45% (against), market 55% | correlated | model bias | same game script as #5667 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5672 | Ryan Hartman nhl_sog under 2.0 | 8.0 | 0.6385 (Medium) | lean | model 59%, market 62% | variance | variance | root leg of a 4-leg script loss: #5672, #5679, #5689, #5693 |
| 5673 | Roman Josi nhl_sog under 2.5 | 3.0 | 0.5373 (Low) | pass | model 55% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5676 | John Tavares nhl_sog under 2.0 | 4.0 | 0.6038 (Medium) | lean | model 62%, market 57% | variance | variance | root leg of a 4-leg script loss: #5676, #5677, #5678, #5691 |
| 5677 | William Nylander nhl_points over 0.5 | 0.0 | 0.5804 (Medium) | pass | model 50% (against), market 51% | correlated | model bias | same game script as #5676 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5678 | J.J. Moser nhl_pm under 0.5 | 1.0 | 0.5732 (Low) | pass | model 65% | correlated | variance | same game script as #5676 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5679 | Nick Suzuki nhl_toi over 19.75 | 17.52 | 0.4497 (Low) | pass | model 43% (against) | correlated | variance | same game script as #5672 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5682 | Adam Fantilli nhl_points under 0.5 | 1.0 | 0.496 (Low) | pass | model 65%, market 51% | variance | correlated | we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5688 | Filip Hronek nhl_toi under 27.75 | 30.78 | 0.5602 (Low) | pass | model 55% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 5689 | Lane Hutson nhl_sog over 1.5 | 1.0 | 0.537 (Low) | pass | model 52%, market 54% | correlated | variance | same game script as #5672 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5691 | Anthony Cirelli nhl_sog under 1.5 | 2.0 | 0.5454 (Low) | pass | model 52%, market 52% | correlated | variance | same game script as #5676 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5693 | Matt Boldy nhl_toi under 21.5 | 23.1 | 0.5686 (Low) | pass | model 59% | correlated | variance | same game script as #5672 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5694 | Jonatan Berggren nhl_hits over 0.5 | 0.0 | 0.5064 (Low) | pass | model 50% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5695 | Gabriel Vilardi nhl_sog over 1.5 | 1.0 | 0.5159 (Low) | pass | model 41% (against), market 54% | correlated | variance | same game script as #5667 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5696 | Thomas Harley nhl_toi over 24.25 | 23.53 | 0.4725 (Low) | pass | model 55% | correlated | variance | same game script as #5667 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #5627: 39 min vs 33.8 (+5.2) but scaled 29.5 still far over 23.5; 31 pts. No change.
- #5628: 31 min vs 27.7; 4 pts and 10 reb. No change.
- #5629: 39 min vs 34.5 (+4.5); 23 pts on 7-of-14 threes. No change.
- #5630: 39 min vs 30.3 (+8.7) and still under: 0-of-7 threes. No change.
- #5633: 14 min vs 19.5 (-5.5); scaled 7.0 still under 9.5. No change.
- #5634: Published (likely). 14 min vs 24.9 (-10.9) in an 11-point POR win, but scaled 7.1 still under 9.5: rate as well as minutes. No change.
- #5637: 26 min vs 33.0 (-7.0); scaled 21.6 still under 22.5. No change.
- #5638: 33 min vs 35.9; 17 pts+reb. No change.
- #5639: 26 min vs 30.4; 9 pts+reb. No change.
- #5640: 23 min vs 29.8 projected (-6.8); at projected minutes he finishes at 20.7 and the over wins (12 rebounds).
- #5643: 33 min vs 35.9; 14 pts+reb. No change.
- #5644: 20 min vs 29.9 (-9.9) in a 21-point DAL win; scaled 17.9 still under 21.5. No change.
- #5646: 33 min vs 24.4 projected (+8.6) in a 21-point DAL win; at projected minutes he finishes at 14.8 and the under wins.
- #5647: Published (model). 36 min vs 37.7; 31 pts+reb vs 32.5. Priced at 56% above both the sim (49%) and DraftKings (52%). No change by hand.
- #5656: Published (history). 32 min vs 34.7; 37 pts+reb+ast. No change.
- #5658: Published (history, Low 49%). 37 min vs 34.4; 35 pts+reb+ast. No change.
- #5659: Published (history, Low 47%). 13 min vs 23.6 projected; at projected minutes he finishes at 9.1 and the over wins.
- #5660: Published (history, Low 48%; the sim was against it at 33%). Missed by 0.5 in 18 min vs 23.3. No change.
- #5663: Published (likely). 35 min vs 33.1; 4 assists vs 3.5. No change.
- #5667: Robertson took 6 shots in 18.8 min vs 18.5 projected (5:37 PP); minutes on projection; the simulation was against the under (46%); no change.
- #5669: L40 shape: points over priced 60% above the simulation (45%) and Dabble (55%); went 0 in 25.5 min on projection. Keep reporting L40 legs at the market's price and out of entries.
- #5672: Published (model, lean). 8 shots in 18.9 TOI, with 8:35 on the power play as Montreal took penalties. No change.
- #5673: Josi 3 shots in 27.6 min vs 23.3 (8:34 PP); scaled to projected minutes 2.5 still loses; missed by one; no change.
- #5676: Published (model, lean). 4 shots in 13.8 TOI vs 16.3. No change.
- #5677: L40 shape: priced 58% above both the sim (50%) and DraftKings (51%). No points.
- #5678: Published (history). +1 in 21.6 TOI vs 20.5. No change.
- #5679: Published (history, Low 45%). 17.5 TOI vs 19.5. No change.
- #5682: Published (likely and history). Same box score as #5592 (Fantilli).
- #5688: Published (history). 30.8 TOI vs 27.5 (+3.3, under the 4-min mark). No change.
- #5689: Published (history). One shot in 24.6 TOI. No change.
- #5691: Published (history). 2 shots in 16.8 TOI. No change.
- #5693: Published (likely). 23.1 TOI vs 21.1, with 9:06 on the power play as Montreal took penalties. No change.
- #5694: Published (likely). No hits in 14.3 TOI. No change.
- #5695: Vilardi 1 shot in 19.2 min vs 16.2 projected; more minutes, fewer shots; the simulation was against (41%); no change.
- #5696: Harley 23.5 min vs 24.5 projected, line 24.25: within a minute of projection; no change.

Detail from the feeds:
- #5667 Jason Robertson: error=HTTPError
- #5669 Miro Heiskanen: error=HTTPError
- #5672 Ryan Hartman: error=HTTPError
- #5673 Roman Josi: error=HTTPError
- #5676 John Tavares: error=HTTPError
- #5677 William Nylander: error=HTTPError
- #5678 J.J. Moser: error=HTTPError
- #5679 Nick Suzuki: error=HTTPError
- #5682 Adam Fantilli: error=HTTPError
- #5688 Filip Hronek: error=HTTPError
- #5689 Lane Hutson: error=HTTPError
- #5691 Anthony Cirelli: error=HTTPError
- #5693 Matt Boldy: error=HTTPError
- #5694 Jonatan Berggren: error=HTTPError
- #5695 Gabriel Vilardi: error=HTTPError
- #5696 Thomas Harley: error=HTTPError

## 2026-12-18: 53 losses from 22 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 5492 | Brandon Miller pr over 26.5 | 12.0 | 0.5788 (Medium) | pass | model 53%, market 55% | variance | variance | root leg of a 6-leg script loss: #5492, #5493, #5495, #5570, #5582, #5584; logged as a PASS: no money on it; reviewed for calibration |
| 5493 | Naz Reid pr over 25.5 | 22.0 | 0.5528 (Medium) | pass | model 58%, market 50% (against) | correlated | variance | same game script as #5492 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5495 | Christian Anderson Jr. pr under 11.5 | 19.0 | 0.5401 (Medium) | pass | model 53%, market 52% | correlated | variance | same game script as #5492 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5503 | AJ Dybantsa pts under 17.5 | 18.0 | 0.5624 (Medium) | pass | model 60%, market 54% | variance | variance | root leg of a 3-leg script loss: #5503, #5504, #5515; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5504 | Josh Hart pr over 15.5 | 12.0 | 0.5638 (Medium) | pass | model 59%, market 51% | correlated | variance | same game script as #5503 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5508 | Immanuel Quickley pr under 23.5 | 31.0 | 0.5468 (Medium) | pass | model 55%, market 52% | variance | variance | root leg of a 4-leg script loss: #5508, #5510, #5513, #5514; logged as a PASS: no money on it; reviewed for calibration |
| 5510 | Allen Graves pra under 16.5 | 22.0 | 0.5574 (Medium) | pass | model 59%, market 53% | correlated | variance | same game script as #5508 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5513 | Brandin Podziemski ra under 9.5 | 10.0 | 0.5546 (Medium) | pass | model 59%, market 57% | correlated | variance | same game script as #5508 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5514 | Yaxel Lendeborg ast under 5.0 | 6.0 | 0.5728 (Medium) | pass | model 66%, market 57% | correlated | variance | same game script as #5508 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5515 | Kyshawn George ast under 4.0 | 6.0 | 0.5443 (Medium) | pass | model 53%, market 53% | correlated | variance | same game script as #5503 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5521 | Goga Bitadze pr under 18.5 | 23.0 | 0.5919 (Medium) | lean | model 50% (against), market 59% | variance | variance | root leg of a 5-leg script loss: #5521, #5522, #5523, #5563, #5567 |
| 5522 | Anthony Black ra under 9.5 | 10.0 | 0.5442 (Medium) | pass | model 54%, market 57% | correlated | variance | same game script as #5521 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5523 | Jalen Suggs ast under 5.5 | 7.0 | 0.5581 (Medium) | pass | model 61%, market 53% | correlated | role/lineup | same game script as #5521 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5527 | Jaxson Hayes pr over 12.0 | 6.0 | 0.5463 (Medium) | pass | model 49% (against), market 51% | variance | variance | root leg of a 2-leg script loss: #5527, #5528; logged as a PASS: no money on it; reviewed for calibration |
| 5528 | Ace Bailey ra under 6.5 | 8.0 | 0.5463 (Medium) | pass | model 59%, market 56% | correlated | variance | same game script as #5527 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5529 | James Harden ast under 6.0 | 7.0 | 0.5458 (Medium) | pass | model 57%, market 52% | variance | role/lineup | logged as a PASS: no money on it; reviewed for calibration |
| 5533 | Jerami Grant pts under 10.5 | 12.0 | 0.5499 (Medium) | pass | model 60%, market 52% | variance | variance | root leg of a 2-leg script loss: #5533, #5576; logged as a PASS: no money on it; reviewed for calibration |
| 5535 | LaMelo Ball pr under 26.5 | 31.0 | 0.5622 (Medium) | pass | model 61%, market 53% | variance | variance | root leg of a 3-leg script loss: #5535, #5537, #5538; logged as a PASS: no money on it; reviewed for calibration |
| 5537 | LaMelo Ball pts under 21.5 | 28.0 | 0.5401 (Medium) | pass | model 59%, market 52% | correlated | correlated | same game script as #5535 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5538 | Jonathan Kuminga pts under 15.5 | 20.0 | 0.5446 (Medium) | pass | model 59%, market 52% | correlated | variance | same game script as #5535 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5541 | Derik Queen pr over 18.5 | 9.0 | 0.5448 (Medium) | pass | model 54%, market 50% (against) | variance | variance | root leg of a 3-leg script loss: #5541, #5542, #5544; logged as a PASS: no money on it; reviewed for calibration |
| 5542 | Maxime Raynaud pr over 14.5 | 10.0 | 0.5402 (Medium) | pass | model 52%, market 50% (against) | correlated | role/lineup | same game script as #5541 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5544 | De'Andre Hunter ra under 6.5 | 9.0 | 0.5468 (Medium) | pass | model 51%, market 58% | correlated | variance | same game script as #5541 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5546 | Devin Booker pr under 30.5 | 41.0 | 0.541 (Medium) | pass | model 54%, market 52% | variance | variance | root leg of a 5-leg script loss: #5546, #5550, #5551, #5568, #5573; logged as a PASS: no money on it; reviewed for calibration |
| 5550 | Khaman Maluach pts under 9.5 | 14.0 | 0.5727 (Medium) | pass | model 56%, market 56% | correlated | variance | same game script as #5546 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5551 | Oso Ighodaro reb over 4.5 | 3.0 | 0.547 (Medium) | pass | model 61%, market 53% | correlated | role/lineup | same game script as #5546 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5554 | Brook Lopez pr over 14.5 | 11.0 | 0.5662 (Medium) | pass | model 54%, market 53% | variance | variance | root leg of a 4-leg script loss: #5554, #5555, #5579, #5581; logged as a PASS: no money on it; reviewed for calibration |
| 5555 | Isaiah Jackson pr over 11.5 | 2.0 | 0.5822 (Medium) | lean | model 57%, market 54% | correlated | role/lineup | same game script as #5554 (variance); own read: variance |
| 5558 | Tre Jones pra under 17.5 | 22.0 | 0.5485 (Medium) | pass | model 53%, market 53% | variance | variance | root leg of a 3-leg script loss: #5558, #5561, #5562; logged as a PASS: no money on it; reviewed for calibration |
| 5561 | Carter Bryant pr over 8.5 | 3.0 | 0.5613 (Low) | pass | model 62% | correlated | variance | same game script as #5558 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5562 | Isaac Okoro ra under 4.5 | 6.0 | 0.5496 (Medium) | pass | model 53%, market 58% | correlated | role/lineup | same game script as #5558 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5563 | Goga Bitadze pra under 20.5 | 24.0 | 0.5175 (Low) | pass | model 49% (against), market 50% | correlated | correlated | same game script as #5521 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5567 | Jalen Suggs pts under 14.5 | 45.0 | 0.4979 (Low) | pass | model 63%, market 50% (against) | correlated | correlated | same game script as #5521 (variance); own read: model bias; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5568 | Ryan Rollins pra under 24.5 | 31.0 | 0.5164 (Low) | pass | model 52%, market 49% (against) | correlated | variance | same game script as #5546 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5570 | Christian Anderson Jr. ra under 5.5 | 7.0 | 0.485 (Low) | pass | model 54%, market 50% (against) | correlated | correlated | same game script as #5492 (variance); own read: model bias; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5573 | Kel'el Ware pts under 14.5 | 27.0 | 0.4885 (Low) | pass | model 45% (against), market 48% (against) | correlated | variance | same game script as #5546 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5576 | Jerami Grant pra under 14.5 | 15.0 | 0.5353 (Low) | pass | model 63%, market 54% | correlated | correlated | same game script as #5533 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5579 | Pelle Larsson pts under 11.5 | 18.0 | 0.526 (Low) | pass | model 63%, market 53% | correlated | variance | same game script as #5554 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5581 | Klay Thompson pr under 17.5 | 18.0 | 0.5224 (Low) | pass | model 63%, market 52% | correlated | variance | same game script as #5554 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5582 | Isaiah Hartenstein pts under 8.0 | 11.0 | 0.5158 (Low) | pass | model 63%, market 52% | correlated | variance | same game script as #5492 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5584 | Moussa Diabaté ra over 12.0 | 4.0 | 0.5093 (Low) | pass | model 64%, market 53% | correlated | variance | same game script as #5492 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5590 | Sebastian Aho nhl_toi under 19.5 | 22.95 | 0.6232 (Low) | pass | model 80% | variance | role/lineup | logged as a PASS: no money on it; reviewed for calibration |
| 5591 | Wyatt Johnston nhl_sog under 2.5 | 3.0 | 0.5187 (Low) | pass | model 48% (against) | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5592 | Adam Fantilli nhl_sog under 2.5 | 5.0 | 0.5294 (Low) | pass | model 53% | variance | variance | root leg of a 2-leg script loss: #5592, #5593; logged as a PASS: no money on it; reviewed for calibration |
| 5593 | Brandt Clarke nhl_sog over 1.5 | 1.0 | 0.5213 (Low) | pass | model 63% | correlated | variance | same game script as #5592 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5609 | Josh Doan nhl_points under 0.5 | 1.0 | 0.4924 (Low) | pass | model 63%, market 50% (against) | model bias | variance | root leg of a 2-leg script loss: #5609, #5617; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5612 | Ivan Barbashev nhl_sog under 1.5 | 3.0 | 0.5463 (Low) | pass | model 55%, market 52% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 5617 | Dylan Larkin nhl_sog over 2.5 | 0.0 | 0.4963 (Low) | pass | model 54%, market 49% (against) | correlated | variance | same game script as #5609 (model bias); own read: model bias; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5618 | Brandon Montour nhl_toi over 24.25 | 23.18 | 0.4936 (Low) | pass | model 63% | variance | variance | we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5619 | Trevor Zegras nhl_points under 0.5 | 1.0 | 0.4866 (Low) | pass | model 64%, market 49% (against) | model bias | variance | we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5620 | Roman Josi nhl_toi over 24.5 | 22.13 | 0.4679 (Low) | pass | model 50% | variance | variance | we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5623 | Mason Marchment nhl_sog over 1.5 | 1.0 | 0.5074 (Low) | pass | model 56% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5626 | Greet Minnen tennis_first_set under 9.5 | 12.0 | 0.5436 (Low) | pass | model 54% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #5492: Left early: 17 min as a starter vs 33.2 projected (no reason in the box score); scaled 23.4 still under 26.5. No change.
- #5493: 36 min vs 34.9; 14 pts and 8 reb. No change.
- #5495: 25 min vs 20.0 (+5.0) but scaled 15.2 still over 11.5. No change.
- #5503: Missed by 0.5 in 36 min vs 33.3 (+2.7, under the 5-min mark). No change.
- #5504: 32 min vs 32.9; 5 pts, 7 reb, 8 ast. No change.
- #5508: Published (history). 38 min vs 32.5 (+5.5) but scaled 26.5 still over 23.5; 30 pts on 4-of-12 threes. No change.
- #5510: 27 min vs 24.4; 12 pts, 9 reb. No change.
- #5513: 37 min vs 32.4 (+4.6, under the 5-min mark); missed by 0.5. No change.
- #5514: 29 min vs 30.9; 6 assists. No change.
- #5515: 34 min vs 32.0; 6 assists. No change.
- #5521: Published (model, lean). 34 min vs 27.8 (+6.2); scaled 18.8 is still 0.3 over 18.5, so not a minutes flip by the rule, though minutes did most of it (12 rebounds). His pra leg #5563 does flip.
- #5522: 33 min vs 29.0 (+4.0, under the 5-min mark); missed by 0.5. No change.
- #5523: 36 min vs 28.0 (+8.0); at projected minutes he finishes at 5.4 and the under wins. Scored 45. ORL starters ran long with Banchero and Franz Wagner out.
- #5527: 18 min vs 21.0 in a 15-point UTAH loss; 1 pt, 5 reb. No change.
- #5528: 30 min vs 27.1; 8 reb+ast. No change.
- #5529: 36 min vs 30.4 (+5.6); scaled 5.9 wins the under at 6.0. 7 assists.
- #5533: 21 min vs 18.4 in a 27-point MEM loss; 12 pts. No change.
- #5535: 32 min vs 30.4; 28 pts and 3 reb. No change.
- #5537: Same box score as #5535 (Ball).
- #5538: 37 min vs 30.6 (+6.4) but scaled 16.5 still over 15.5. No change.
- #5541: 16 min vs 24.9 in an 11-point NO loss; scaled 14.0 still under 18.5. No change.
- #5542: 11 min off the bench vs 20.5 projected; at projected minutes he finishes at 18.6 and the over wins.
- #5544: 36 min vs 33.7; 9 reb+ast. No change.
- #5546: 36 min as projected; 34 pts and 7 reb on 6-of-9 threes. No change.
- #5550: 31 min vs 24.4 (+6.6) but scaled 11.0 still over 9.5. No change.
- #5551: 16 min vs 25.8 projected; at projected minutes he finishes at 4.8 and the over wins.
- #5554: 18 min vs 22.7 with 5 fouls; scaled 13.9 still under 14.5. LAC was the L43 team (passes). No change.
- #5555: Withdrawn by hand (L43). Played 3 min as a starter vs 17.8 projected (no reason in the box score); a scaled 11.9 would have won.
- #5558: 19 min as projected; 22 pts+reb+ast. No change.
- #5561: 20 min vs 24.3; scaled 3.6 still far under. No change.
- #5562: 35 min vs 23.0 projected (+12.0); at projected minutes he finishes at 3.9 and the under wins. CHI won outright as a 12.5-point underdog.
- #5563: Published (history). Same box score as #5521 (Bitadze); this leg flips at projected minutes.
- #5567: Published (history, Low 50%). Same box score as #5523 (Suggs scored 45).
- #5568: Published (history). 33 min vs 28.0 (+5.0) but scaled 26.3 still over 24.5. No change.
- #5570: Published (history). Same box score as #5495 (Anderson Jr.).
- #5573: Published (history, Low 49%; the sim was against it). 36 min vs 29.8 (+6.2), scaled 22.4 still over; 27 pts. No change.
- #5576: Published (likely). Same box score as #5533 (Grant); missed by 0.5.
- #5579: Published (likely). 26 min vs 25.6; 18 pts. No change.
- #5581: Published (likely). 27 min vs 23.0 (+4.0, under the 5-min mark); missed by 0.5. No change.
- #5582: Published (likely) with the L28 WARN showing: projected 23 min vs 30 over his last 5, and he played 30. Scaled 8.7 still over 8.0, so not a flip by the rule. The WARN was right.
- #5584: Published (likely). 16 min vs 30.9 with 5 fouls; scaled 7.7 still under 12.0. Foul trouble. No change.
- #5590: Published (model). 22:57 vs 17.6 projected (+5.3) with 5:21 on the power play. No-book leg cut 17 below an 80% sim; here the sim was further off.
- #5591: Published (model). 21.6 TOI vs 17.8 (+3.8, under the 4-min mark); 3 shots, 2 goals. No change.
- #5592: Published (history and model). 23.7 TOI vs 18.4 (+5.3) but scaled 3.9 still over 2.5; 5 shots. No change.
- #5593: Published (model). 20.4 TOI vs 22.7; one shot. No change.
- #5609: Published (history). One assist in 18.8 TOI vs 19.5. No change.
- #5612: Published (history). 3 shots in 17.7 TOI vs 16.4. No change.
- #5617: Published (likely). Zero shots in 16.9 TOI as projected. No change.
- #5618: Published (likely). 23:11 vs 24.9 projected. No change.
- #5619: Published (likely). A goal in 16.2 TOI as projected. No change.
- #5620: Published (likely). 22:08 vs 24.5 projected. No change.
- #5623: Published (likely and history). 19.1 TOI vs 16.2; one shot. No change.
- #5626: Published (likely and model). The first set went 7-5 (12 games). learn now adjusts tennis first-set unders -0.16 logit. No change by hand.

Detail from the feeds:
- #5590 Sebastian Aho: error=HTTPError
- #5591 Wyatt Johnston: error=HTTPError
- #5592 Adam Fantilli: error=HTTPError
- #5593 Brandt Clarke: error=HTTPError
- #5609 Josh Doan: error=HTTPError
- #5612 Ivan Barbashev: error=HTTPError
- #5617 Dylan Larkin: error=HTTPError
- #5618 Brandon Montour: error=HTTPError
- #5619 Trevor Zegras: error=HTTPError
- #5620 Roman Josi: error=HTTPError
- #5623 Mason Marchment: error=HTTPError

## 2026-12-17: 40 losses from 12 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 5412 | Tyrese Maxey pr under 26.5 | 33.0 | 0.5535 (Medium) | pass | model 59%, market 51% | variance | variance | root leg of a 6-leg script loss: #5412, #5413, #5417, #5443, #5444, #5445; logged as a PASS: no money on it; reviewed for calibration |
| 5413 | Tyrese Maxey pts under 23.5 | 31.0 | 0.5447 (Medium) | pass | model 59%, market 52% | correlated | correlated | same game script as #5412 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5417 | Zaccharie Risacher pts under 11.5 | 12.0 | 0.5487 (Medium) | pass | model 56%, market 53% | correlated | variance | same game script as #5412 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5420 | Aaron Nesmith pra under 20.5 | 25.0 | 0.5578 (Medium) | pass | model 57%, market 53% | variance | variance | root leg of a 7-leg script loss: #5420, #5422, #5425, #5427, #5437, #5439, #5441; logged as a PASS: no money on it; reviewed for calibration |
| 5422 | Scoot Henderson pr over 16.5 | 7.0 | 0.5416 (Medium) | pass | model 53%, market 50% (against) | correlated | variance | same game script as #5420 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5425 | Robert Williams III pra under 13.5 | 18.0 | 0.5502 (Medium) | pass | model 53%, market 53% | correlated | variance | same game script as #5420 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5427 | Obi Toppin ra over 5.5 | 3.0 | 0.5465 (Medium) | pass | model 57%, market 58% | correlated | variance | same game script as #5420 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5428 | Jamal Murray pra under 33.5 | 48.0 | 0.5497 (Medium) | pass | model 57%, market 52% | variance | role/lineup | root leg of a 8-leg script loss: #5428, #5429, #5430, #5431, #5433, #5434, #5435, #5440; logged as a PASS: no money on it; reviewed for calibration |
| 5429 | Jamal Murray pr under 28.5 | 38.0 | 0.5791 (Medium) | lean | model 59%, market 54% | correlated | correlated | same game script as #5428 (variance); own read: variance |
| 5430 | Onyeka Okongwu pr under 23.5 | 25.0 | 0.5513 (Medium) | pass | model 53%, market 52% | correlated | variance | same game script as #5428 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5431 | Kingston Flemings pr under 16.5 | 25.0 | 0.5461 (Medium) | pass | model 54%, market 52% | correlated | variance | same game script as #5428 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5433 | Trevon Brazile ra under 7.5 | 9.0 | 0.5517 (Medium) | pass | model 73%, market 55% | correlated | role/lineup | same game script as #5428 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5434 | Jamal Murray ast under 5.5 | 10.0 | 0.5482 (Medium) | pass | model 59%, market 51% | correlated | correlated | same game script as #5428 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5435 | Christian Braun ast under 2.5 | 3.0 | 0.5435 (Medium) | pass | model 52%, market 53% | correlated | variance | same game script as #5428 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5437 | Ja Morant pa under 27.5 | 34.0 | 0.4824 (Low) | pass | model 56%, market 52% | correlated | variance | same game script as #5420 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5439 | Jayson Kent pra under 12.5 | 19.0 | 0.5112 (Low) | pass | model 61%, market 51% | correlated | role/lineup | same game script as #5420 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5440 | Kingston Flemings pra under 23.5 | 28.0 | 0.5171 (Low) | pass | model 50%, market 49% (against) | correlated | correlated | same game script as #5428 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5441 | Ivica Zubac pa under 16.5 | 18.0 | 0.4928 (Low) | pass | model 63%, market 52% | correlated | variance | same game script as #5420 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5443 | Naji Marshall pr under 15.5 | 19.0 | 0.5349 (Low) | pass | model 51%, market 51% | correlated | variance | same game script as #5412 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5444 | Daniel Gafford pr under 20.5 | 26.0 | 0.5405 (Low) | pass | model 47% (against), market 52% | correlated | variance | same game script as #5412 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5445 | Joel Embiid pra under 33.5 | 34.0 | 0.5374 (Low) | pass | model 57%, market 50% | correlated | variance | same game script as #5412 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5449 | Jake Guentzel nhl_sog under 3.0 | 5.0 | 0.5878 (Medium) | pass | model 57%, market 55% | variance | variance | root leg of a 3-leg script loss: #5449, #5476, #5479; logged as a PASS: no money on it; reviewed for calibration |
| 5452 | Jake Sanderson nhl_assists over 0.5 | 0.0 | 0.4992 (Low) | pass | model 40% (against) | variance | variance | root leg of a 2-leg script loss: #5452, #5453; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5453 | Drake Batherson nhl_assists over 0.5 | 0.0 | 0.4773 (Low) | pass | model 30% (against) | correlated | model bias | same game script as #5452 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5454 | Connor McDavid nhl_sog under 3.0 | 4.0 | 0.636 (Medium) | lean | model 65%, market 59% | variance | variance |  |
| 5456 | Matthew Knies nhl_sog under 2.0 | 3.0 | 0.5872 (Medium) | pass | model 57%, market 55% | variance | variance | root leg of a 4-leg script loss: #5456, #5470, #5471, #5472; logged as a PASS: no money on it; reviewed for calibration |
| 5460 | Connor Brown nhl_sog under 2.0 | 3.0 | 0.5852 (Medium) | pass | model 56%, market 55% | variance | variance | root leg of a 4-leg script loss: #5460, #5461, #5473, #5478; logged as a PASS: no money on it; reviewed for calibration |
| 5461 | William Nylander nhl_sog under 2.0 | 4.0 | 0.6121 (Medium) | lean | model 55%, market 59% | correlated | variance | same game script as #5460 (variance); own read: variance |
| 5467 | Kris Letang nhl_sog over 1.5 | 0.0 | 0.5172 (Low) | pass | model 54%, market 51% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 5469 | Sean Walker nhl_sog over 1.5 | 1.0 | 0.5311 (Low) | pass | model 59%, market 52% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5470 | Kaapo Kakko nhl_sog under 1.5 | 4.0 | 0.5574 (Low) | pass | model 62% | correlated | variance | same game script as #5456 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5471 | Jordan Eberle nhl_points over 0.5 | 0.0 | 0.5342 (Low) | pass | model 45% (against), market 48% (against) | correlated | model bias | same game script as #5456 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5472 | Zach Werenski nhl_toi over 27.25 | 26.28 | 0.3918 (Low) | pass | model 18% (against) | correlated | model bias | same game script as #5456 (variance); own read: variance; we priced this side at 39%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5473 | Jesper Bratt nhl_sog over 1.5 | 1.0 | 0.5273 (Low) | pass | model 52%, market 53% | correlated | variance | same game script as #5460 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5476 | Anthony Cirelli nhl_sog under 1.5 | 2.0 | 0.4966 (Low) | pass | model 51%, market 45% (against) | correlated | variance | same game script as #5449 (variance); own read: model bias; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5478 | Dougie Hamilton nhl_pm under 0.5 | 1.0 | 0.5533 (Low) | pass | model 61% | correlated | variance | same game script as #5460 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5479 | Jake Guentzel nhl_pm under 0.5 | 2.0 | 0.5528 (Low) | pass | model 61% | correlated | correlated | same game script as #5449 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5489 | Joanna Garland tennis_games over 21.5 | 18.0 | 0.4932 (Low) | pass | model 48% (against), market 50% (against) | variance | variance | root leg of a 2-leg script loss: #5489, #5490; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5490 | Joanna Garland tennis_first_set under 9.5 | 10.0 | 0.5365 (Low) | pass | model 54% | correlated | correlated | same game script as #5489 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5491 | Ekaterina Alexandrova tennis_games over 19.5 | 18.0 | 0.5009 (Low) | pass | model 52%, market 50% (against) | variance | variance | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #5412: 33 min vs 30.2 projected (+2.8; scaled 30.2 still over). 31 points on 5-of-8 threes: shooting, not minutes. No change.
- #5413: Same box score as #5412 (Maxey pts+reb under).
- #5417: Missed by 0.5 in 22 min vs 26.4 projected: fewer minutes and still over. No change.
- #5420: 33 min vs 29.3 (+3.7; scaled 22.2 still over). 22 points on 3-of-4 threes. No change.
- #5422: 22 min vs 27.2 (-5.2) but scaled 8.7 is still far under 16.5; 6 points on 2-of-8 threes. Not a minutes flip.
- #5425: Published (most likely). 15 min vs 16.8 projected; 10 pts and 7 reb in fewer minutes. Rate, not minutes. No change.
- #5427: 21 min vs 21.9; one rebound. No change.
- #5428: Priced with Aaron Gordon (25 projected min) still in Denver's rotation after his Dec 16 trade (L43). Murray played 39 min vs 32.7 with 10 assists. Fix the roster gap before pricing a team that just traded a rotation player.
- #5429: Same box score as #5428; withdrawn by hand before tip (L43, Gordon trade).
- #5430: 29 min vs 30.1; 17 pts and 8 reb. Rate. No change.
- #5431: 35 min vs 32 (+3; scaled 22.9 still over). No change.
- #5433: 30 min vs 20.7 projected (+9.3); at projected minutes he finishes at 6.2 and the under wins. Gordon's minutes went to him (L43). Withdrawn by hand before tip.
- #5434: Same box score as #5428 (Murray).
- #5435: Missed by 0.5 in 33 min vs 30.8. Same DEN script as #5428 (L43 roster gap) but the minutes moved little. No change.
- #5437: Published (history, Low 48%). 36 min vs 32.6 (+3.4), 13 assists; scaled 30.8 still over. No change.
- #5439: Published (history) with a hand flag not to play it. 34 min vs 17.5 projected (+16.5); scaled 9.8 wins. He had played 26 min in each of his last two; L28 did not fire because the last-5 average was 14.6. Third loss of this shape (Dec 15 x3): add a last-two-games check to L28.
- #5440: Same box score as #5431 (Flemings).
- #5441: Published (history, Low 49%). 28 min vs 27.2; 16 pts, 2 ast. No change.
- #5443: Published (history). 25 min vs 26.5; rate. No change.
- #5444: Published (history). 27 min vs 31.8 (-4.8) and still over: rate. No change.
- #5445: Published (most likely). Missed by 0.5 in 31 min vs 28.4 (+2.6). No change.
- #5449: 24.7 TOI vs 21.5 projected (+3.2, under the 4-min mark), 3:35 PP; Kucherov played. Scaled 4.3 still over. No change.
- #5452: Published (model). No-book over at 50% vs a 40% sim (lifted 10, under the 15-pt mark); no assists in 23.8 TOI as projected, OTT lost by 4. The cut under on the same line won.
- #5453: Published (model). No-book over lifted 17 pts above a 30% sim to 48%; no assists in 17.9 TOI. The sim was closer; the cut under on the same line won.
- #5454: Published (model, lean). 23.4 TOI vs 23.8; 4 shots and 2 goals. No change.
- #5456: 22.1 TOI vs 18.4 (+3.7, under the 4-min mark); scaled 2.5 still over. No change.
- #5460: 17.6 TOI vs 17.8; 3 shots. No change.
- #5461: Published (model, lean). 18.6 TOI vs 17.8; 4 shots. Season mark was against it on the page. No change.
- #5467: Published (likely and history). 21.6 TOI vs 20.0; zero shots. No change.
- #5469: Published (history). 20.7 TOI as projected; one shot. No change.
- #5470: Published (history). 16.0 TOI vs 16.5; 4 shots. No change.
- #5471: L40 shape: priced 53% above both the sim and DraftKings (48%); reported at DK's price, kept out of entries. No points.
- #5472: No-book leg lifted 21 pts above an 18% sim to 39%; he played 26:17 vs 27.25. The sim was closer (no-book lifted group).
- #5473: Published (history). 15.2 TOI vs 14.2; one shot. No change.
- #5476: Published (history, Low 50%). 17.6 TOI vs 17.4; 2 shots. No change.
- #5478: Published (likely). 21.0 TOI as projected; +1 in a 2-1 NJ win. No change.
- #5479: Same box score as #5449 (Guentzel).
- #5489: Published (model). The sim was against the over (48%); 18 games. No change.
- #5490: Same match as #5489 (Garland); first set went 10 games.
- #5491: Published (likely). 18 games vs 19.5 with the sim at 52%. No change.

Detail from the feeds:
- #5449 Jake Guentzel: error=HTTPError
- #5452 Jake Sanderson: error=HTTPError
- #5453 Drake Batherson: error=HTTPError
- #5454 Connor McDavid: error=HTTPError
- #5456 Matthew Knies: error=HTTPError
- #5460 Connor Brown: error=HTTPError
- #5461 William Nylander: error=HTTPError
- #5467 Kris Letang: error=HTTPError
- #5469 Sean Walker: error=HTTPError
- #5470 Kaapo Kakko: error=HTTPError
- #5471 Jordan Eberle: error=HTTPError
- #5472 Zach Werenski: error=HTTPError
- #5473 Jesper Bratt: error=HTTPError
- #5476 Anthony Cirelli: error=HTTPError
- #5478 Dougie Hamilton: error=HTTPError
- #5479 Jake Guentzel: error=HTTPError

## 2026-12-16: 61 losses from 17 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 5273 | Wendell Carter Jr. pr over 19.5 | 19.0 | 0.5658 (Medium) | pass | model 56%, market 52% | variance | role/lineup | root leg of a 6-leg script loss: #5273, #5275, #5279, #5281, #5360, #5362; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5275 | Anthony Black pr over 18.5 | 10.0 | 0.5525 (Medium) | pass | model 55%, market 51% | correlated | variance | same game script as #5273 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5279 | Sam Merrill pra under 12.5 | 17.0 | 0.5445 (Medium) | pass | model 50% (against), market 53% | correlated | variance | same game script as #5273 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5281 | Jarrett Allen ast under 1.5 | 3.0 | 0.5483 (Medium) | pass | model 52%, market 53% | correlated | variance | same game script as #5273 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5282 | Devin Booker pr under 27.5 | 44.0 | 0.5419 (Medium) | pass | model 53%, market 51% | variance | variance | root leg of a 2-leg script loss: #5282, #5283; logged as a PASS: no money on it; reviewed for calibration |
| 5283 | Miles Bridges pr over 20.5 | 17.0 | 0.5462 (Medium) | pass | model 56%, market 50% (against) | correlated | role/lineup | same game script as #5282 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5290 | Grayson Allen pr over 16.0 | 10.0 | 0.5441 (Medium) | pass | model 52%, market 51% | variance | variance | root leg of a 9-leg script loss: #5290, #5291, #5292, #5294, #5295, #5296, #5297, #5309, #5378; logged as a PASS: no money on it; reviewed for calibration |
| 5291 | Keaton Wagler pra under 13.5 | 19.0 | 0.5572 (Medium) | pass | model 49% (against), market 55% | correlated | role/lineup | same game script as #5290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5292 | Derrick Jones Jr. pr over 12.5 | 11.0 | 0.5571 (Medium) | pass | model 55%, market 52% | correlated | role/lineup | same game script as #5290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5294 | Max Strus pr over 10.5 | 6.0 | 0.5566 (Medium) | pass | model 57%, market 51% | correlated | variance | same game script as #5290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5295 | Grant Williams pr over 9.5 | 8.0 | 0.5563 (Medium) | pass | model 58%, market 51% | correlated | variance | same game script as #5290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5296 | Keaton Wagler pts under 8.5 | 14.0 | 0.5503 (Medium) | pass | model 51%, market 55% | correlated | correlated | same game script as #5290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5297 | Christian Anderson Jr. pts under 6.5 | 14.0 | 0.551 (Medium) | pass | model 57%, market 53% | correlated | variance | same game script as #5290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5299 | Brandin Podziemski pr under 21.0 | 30.0 | 0.611 (Medium) | lean | model 64%, market 57% | variance | role/lineup | root leg of a 2-leg script loss: #5299, #5300 |
| 5300 | Gui Santos pra under 16.5 | 20.0 | 0.563 (Medium) | pass | model 57%, market 54% | correlated | variance | same game script as #5299 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5307 | AJ Dybantsa pr under 23.5 | 24.0 | 0.5499 (Medium) | pass | model 55%, market 52% | variance | variance | root leg of a 3-leg script loss: #5307, #5308, #5365; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5308 | Neemias Queta pr under 18.5 | 29.0 | 0.5492 (Medium) | pass | model 57%, market 51% | correlated | variance | same game script as #5307 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5309 | Brandon Ingram reb over 5.0 | 4.0 | 0.6038 (Medium) | lean | model 53%, market 62% | correlated | role/lineup | same game script as #5290 (variance); own read: variance |
| 5317 | Zaccharie Risacher pr under 13.5 | 16.0 | 0.5516 (Medium) | pass | model 53%, market 52% | variance | variance | root leg of a 3-leg script loss: #5317, #5319, #5320; logged as a PASS: no money on it; reviewed for calibration |
| 5319 | Zaccharie Risacher pts under 9.5 | 13.0 | 0.5574 (Medium) | pass | model 55%, market 55% | correlated | correlated | same game script as #5317 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5320 | Cooper Flagg ast under 7.5 | 13.0 | 0.5409 (Medium) | pass | model 53%, market 52% | correlated | variance | same game script as #5317 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5328 | Kenrich Williams pr over 12.5 | 9.0 | 0.5612 (Medium) | pass | model 55%, market 52% | variance | variance | root leg of a 3-leg script loss: #5328, #5343, #5371; logged as a PASS: no money on it; reviewed for calibration |
| 5332 | Jaylen Wells pr under 12.5 | 16.0 | 0.5473 (Medium) | pass | model 52%, market 52% | variance | variance | root leg of a 4-leg script loss: #5332, #5334, #5363, #5368; logged as a PASS: no money on it; reviewed for calibration |
| 5334 | Kris Murray pr under 10.5 | 13.0 | 0.5508 (Medium) | pass | model 52%, market 52% | correlated | role/lineup | same game script as #5332 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5337 | Jaren Jackson Jr. pr over 15.5 | 13.0 | 0.5573 (Medium) | pass | model 55%, market 52% | variance | role/lineup | root leg of a 3-leg script loss: #5337, #5369, #5380; logged as a PASS: no money on it; reviewed for calibration |
| 5340 | Jalen Brunson pr over 29.5 | 26.0 | 0.5595 (Medium) | pass | model 52%, market 53% | variance | variance | root leg of a 5-leg script loss: #5340, #5341, #5342, #5374, #5375; logged as a PASS: no money on it; reviewed for calibration |
| 5341 | OG Anunoby pr under 22.5 | 30.0 | 0.555 (Medium) | pass | model 56%, market 52% | correlated | variance | same game script as #5340 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5342 | OG Anunoby pts under 17.5 | 20.0 | 0.5542 (Medium) | pass | model 56%, market 54% | correlated | correlated | same game script as #5340 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5343 | Ajay Mitchell ast under 4.0 | 5.0 | 0.5402 (Medium) | pass | model 55%, market 52% | correlated | variance | same game script as #5328 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5345 | Amen Thompson pr over 23.5 | 14.0 | 0.5654 (Medium) | pass | model 52%, market 53% | variance | variance | root leg of a 8-leg script loss: #5345, #5346, #5348, #5349, #5351, #5352, #5353, #5367; logged as a PASS: no money on it; reviewed for calibration |
| 5346 | Kel'el Ware pr over 23.5 | 16.0 | 0.5469 (Medium) | pass | model 54%, market 51% | correlated | variance | same game script as #5345 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5348 | Brayden Burries pr under 18.5 | 21.0 | 0.554 (Medium) | pass | model 49% (against), market 54% | correlated | variance | same game script as #5345 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5349 | Brayden Burries pts under 13.0 | 18.0 | 0.547 (Medium) | pass | model 50%, market 55% | correlated | correlated | same game script as #5345 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5351 | Tari Eason reb over 5.5 | 5.0 | 0.5401 (Medium) | pass | model 55%, market 54% | correlated | variance | same game script as #5345 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5352 | Kevin Durant reb over 5.0 | 1.0 | 0.5529 (Medium) | pass | model 53%, market 56% | correlated | variance | same game script as #5345 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5353 | Kevin Durant ast over 4.0 | 3.0 | 0.6059 (Medium) | lean | model 57%, market 64% | correlated | correlated | same game script as #5345 (variance); own read: variance |
| 5354 | Ayo Dosunmu pra under 25.5 | 41.0 | 0.5402 (Medium) | pass | model 51%, market 52% | variance | variance | root leg of a 3-leg script loss: #5354, #5355, #5376; logged as a PASS: no money on it; reviewed for calibration |
| 5355 | LaMelo Ball pr under 24.5 | 27.0 | 0.5465 (Medium) | pass | model 58%, market 50% | correlated | role/lineup | same game script as #5354 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5360 | Kevin Porter Jr. ast under 3.5 | 6.0 | 0.5151 (Low) | pass | model 47% (against), market 50% | correlated | variance | same game script as #5273 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5362 | Meleek Thomas pra over 10.5 | 10.0 | 0.4517 (Low) | pass | model 61%, market 51% | correlated | variance | same game script as #5273 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5363 | Cam Spencer pra under 28.5 | 35.0 | 0.5246 (Low) | pass | model 53%, market 50% (against) | correlated | variance | same game script as #5332 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5365 | Mitchell Robinson pra under 14.5 | 16.0 | 0.5097 (Low) | pass | model 37% (against), market 52% | correlated | variance | same game script as #5307 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5367 | Ousmane Dieng pr under 11.5 | 17.0 | 0.5274 (Low) | pass | model 51% | correlated | variance | same game script as #5345 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5368 | Cedric Coward pra under 32.5 | 41.0 | 0.4445 (Low) | pass | model 55%, market 44% (against) | correlated | variance | same game script as #5332 (variance); own read: model bias; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5369 | Jaren Jackson Jr. pra over 17.5 | 14.0 | 0.4327 (Low) | pass | model 54%, market 50% | correlated | correlated | same game script as #5337 (variance); own read: variance; we priced this side at 43%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5371 | Domantas Sabonis ra over 15.5 | 12.0 | 0.4418 (Low) | pass | model 29% (against), market 53% | correlated | variance | same game script as #5328 (variance); own read: variance; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5374 | Jalen Green pts under 14.5 | 18.0 | 0.5373 (Low) | pass | model 65%, market 54% | correlated | role/lineup | same game script as #5340 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5375 | Josh Hart pra under 21.5 | 24.0 | 0.5291 (Low) | pass | model 48% (against), market 51% | correlated | variance | same game script as #5340 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5376 | Austin Reaves pra under 35.5 | 49.0 | 0.5262 (Low) | pass | model 70%, market 53% | correlated | variance | same game script as #5354 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5378 | Brandon Ingram ast over 4.0 | 1.0 | 0.5197 (Low) | pass | model 61%, market 53% | correlated | correlated | same game script as #5290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5380 | Matas Buzelis pts under 16.5 | 19.0 | 0.5125 (Low) | pass | model 68%, market 51% | correlated | role/lineup | same game script as #5337 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5388 | Wyatt Johnston nhl_sog under 2.5 | 3.0 | 0.5356 (Low) | pass | model 51% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5390 | Adam Fox nhl_toi under 23.25 | 26.3 | 0.5927 (Low) | pass | model 70% | variance | role/lineup | root leg of a 2-leg script loss: #5390, #5399; logged as a PASS: no money on it; reviewed for calibration |
| 5392 | Shea Theodore nhl_toi under 22.0 | 22.73 | 0.5913 (Low) | pass | model 69% | variance | variance | root leg of a 3-leg script loss: #5392, #5393, #5394; logged as a PASS: no money on it; reviewed for calibration |
| 5393 | Macklin Celebrini nhl_toi under 21.0 | 22.22 | 0.6131 (Low) | pass | model 78% | correlated | variance | same game script as #5392 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5394 | Shea Theodore nhl_points under 0.5 | 1.0 | 0.4945 (Low) | pass | model 72%, market 49% (against) | correlated | correlated | same game script as #5392 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5395 | Cutter Gauthier nhl_pm under 0.5 | 1.0 | 0.5507 (Low) | pass | model 60% | variance | variance | root leg of a 3-leg script loss: #5395, #5401, #5407; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5396 | Jean-Gabriel Pageau nhl_blocks over 0.5 | 0.0 | 0.4889 (Low) | pass | model 60% | variance | variance | we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5399 | Max Sasson nhl_blocks over 0.5 | 0.0 | 0.4835 (Low) | pass | model 58% | correlated | variance | same game script as #5390 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5401 | Alex Killorn nhl_sog under 1.5 | 2.0 | 0.536 (Low) | pass | model 56%, market 49% (against) | correlated | variance | same game script as #5395 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5407 | Mikael Granlund nhl_pm under 0.5 | 1.0 | 0.551 (Low) | pass | model 60% | correlated | variance | same game script as #5395 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #5273: Wendell Carter Jr. 21 min vs 31.5 projected (4 fouls) in ORL's 18-point loss at a 2.5-point spread; at projected minutes 28.5 clears 19.5. Blowout with no pre-game signal (L42).
- #5275: Anthony Black 7p 3r in 31 min on projection (0-2 3PT) in ORL's 18-point loss. Rate. No change.
- #5279: Sam Merrill 30 min vs 23.6 projected (+6.4) but at projected minutes 13.4 is still over 12.5: not a flip by rule. Second straight night 6+ minutes over projection (L36 evidence).
- #5281: Jarrett Allen 3 assists in 28 min (+3.2); scaled 2.7. Variance. No change.
- #5282: Devin Booker 40 pts in 36 min on projection. Rate. No change.
- #5283: Miles Bridges 25 min vs 31.7 projected in a 12-point PHX win; at projected minutes 21.6 clears 20.5. The L28 WARN flagged it (33 projected vs 28 in his last 5). Published most-likely leg.
- #5290: Grayson Allen 7p 3r in 28 min on projection in CHA's 23-point win. Rate. Published most-likely leg. No change.
- #5291: Keaton Wagler 26 min vs 18.3 projected (bench minutes in LAC's 23-point loss at a 3.5-point spread); at projected minutes 13.4 stays under 13.5. L36 pattern.
- #5292: Derrick Jones Jr. 20 min vs 27.4 projected in LAC's 23-point loss at a 3.5-point spread; at projected minutes 15.1 clears 12.5. Blowout with no pre-game signal (L42). Published most-likely leg.
- #5294: Max Strus 3p 3r in 20 min (-3.0); scaled 6.9. Rate in a 23-point loss. No change.
- #5295: Grant Williams 8 in 20 min on projection; missed by 1.5. No change.
- #5296: Same box as #5291: Wagler 14 pts in 26 min.
- #5297: Christian Anderson Jr. 14 pts (4-7 3PT) in 19 min (+3.3); scaled 11.6. Rate. No change.
- #5299: Curry (questionable, elbow) was ruled out after pricing; Podziemski scored 26 (30 pts+reb) in 31 min on projected minutes. The leg was priced with Curry in (his own leg projected 23.5 min). Published model leg; ESPN status was flagged in the reply.
- #5300: Gui Santos 20 in 25 min (+3.1) with Curry out; scaled 17.5 still over 16.5. Variance. No change.
- #5307: AJ Dybantsa 24 vs 23.5 in 32 min on projection: missed by 0.5. No change.
- #5308: Neemias Queta 18p 11r in 28 min (+4.8, under the 5-minute bar); scaled 24.0. Rate. No change.
- #5309: Brandon Ingram 26 min vs 33.4 projected in LAC's 23-point loss at a 3.5-point spread; at projected minutes 5.1 clears 5.0. Blowout with no pre-game signal (L42). Published model leg.
- #5317: Zaccharie Risacher 16 in 26 min (+3.4); scaled 13.9 still over 13.5. Variance. No change.
- #5319: Same box as #5317: Risacher 13 pts.
- #5320: Cooper Flagg 13 assists in 41 min (+4.4); scaled 11.6. Rate. No change.
- #5328: Kenrich Williams 9 in 29 min: 6 more minutes than projected and still short. Rate. No change.
- #5332: Jaylen Wells 16 in 24 min (+1.8); scaled 14.8. Variance. No change.
- #5334: Kris Murray 31 min vs 24.8 projected; at projected minutes 10.4 stays under 10.5. L36 pattern (he was in the original L36 list).
- #5337: Jaren Jackson Jr. 16 min vs 21.3 projected in UTAH's 35-point loss at a 1.5-point spread; at projected minutes 17.3 clears 15.5. Blowout with no pre-game signal (L42).
- #5340: Jalen Brunson 25p 1r (12 ast) in 39 min (+3). Rate: 1 rebound. No change.
- #5341: OG Anunoby 20p 10r in 34 min (+2.8); scaled 27.5. Rate. No change.
- #5342: Same box as #5341: Anunoby 20 pts.
- #5343: Ajay Mitchell 5 assists in 26 min on projection. Variance. No change.
- #5345: Amen Thompson 21 min vs 32.8 projected (coach's decision, 3 fouls; the box doesn't say why) in an 11-point HOU win; at projected minutes 21.9 is still under 23.5, so not a flip by rule.
- #5346: Kel'el Ware 7p 9r in 28 min on projection. Rate. No change.
- #5348: Brayden Burries 21 in 27 min on projection. Rate. No change.
- #5349: Same box as #5348: Burries 18 pts.
- #5351: Tari Eason 5 rebounds in 20 min (-4.3, under the 5-minute bar); missed by 0.5. Published most-likely leg. No change.
- #5352: Kevin Durant 1 rebound in 30 min (-3.1). Rate. No change.
- #5353: Same box as #5352: Durant 3 assists in 30 min. Published model leg.
- #5354: Ayo Dosunmu 42 min vs 32.9 projected after Hyland (questionable, shin) was ruled out; at projected minutes 32.1 is still over 25.5, so not a flip by rule. Rate and minutes.
- #5355: LaMelo Ball 39 min vs 29.4 projected after Hyland (questionable, shin) was ruled out; at projected minutes 20.4 stays under 24.5. Late scratch after pricing.
- #5360: Kevin Porter Jr. 6 assists in 21 min on projection. Published history leg. No change.
- #5362: Meleek Thomas 10 vs 10.5 in 18 min on projection: missed by 0.5. Published history leg. No change.
- #5363: Cam Spencer 35 (11 assists) in 32 min on projection. Published history leg. No change.
- #5365: Mitchell Robinson 16 in 20 min: 5.5 fewer minutes than projected and still over. Rate. Published history leg. No change.
- #5367: Ousmane Dieng 17 in 27 min (+3.3); scaled 14.9. Rate. Published history leg. No change.
- #5368: Cedric Coward 41 in 33 min (+2.3); scaled 38.1. Rate. Published history leg. No change.
- #5369: Same box as #5337: Jackson 14 pts+reb+ast in 16 min. Published history leg.
- #5371: Domantas Sabonis 10r 2a in 21 min on projection (5 fouls), with Hartenstein out. Published history leg. No change.
- #5374: Jalen Green 29 min vs 22.5 projected; at projected minutes 14.0 stays under 14.5. The L28 WARN flagged it (23 projected vs 29 in his last 5). Published most-likely leg.
- #5375: Josh Hart 24 in 35 min (+1.8); scaled 22.8. Variance. Published most-likely leg. No change.
- #5376: Austin Reaves 35p 10r 4a in 39 min (+4.8, under the bar); scaled 43.0. The model had Doncic out; he played 35 min. Rate. Published most-likely leg.
- #5378: Same box as #5309: Ingram 1 assist in 26 min. Published most-likely leg.
- #5380: Matas Buzelis 28 min vs 22.9 projected in CHI's 35-point win; at projected minutes 15.5 stays under 16.5. The L28 WARN flagged it (24 projected vs 27 in his last 5). Published most-likely leg.
- #5388: Missed by the minimum: 3 shots in 17.7 TOI vs 18.5 projected in a 5-1 EDM win. Nothing to change.
- #5390: Adam Fox 26:18 vs 21.8 projected (+4.5, over the 4-minute bar): 5:57 on the power play with NYR chasing in a 4-2 loss. Third Fox TOI under where the simulation sat a minute below his 22.8 season average (Dec 12: 23:20). Published model leg.
- #5392: Shea Theodore 22:44 vs 20.8 projected (+1.9), near his 22.3 season average, in a one-goal game. Published model leg. No change.
- #5393: Macklin Celebrini 22:13 vs 19.5 projected (+2.7), near his 22.2 season average, in a one-goal SJ win; the learned correction had already cut it to 61% from the simulation's 78%. Published model leg.
- #5394: Same box as #5392: Theodore scored a goal. Published history leg.
- #5395: Cutter Gauthier +1 (1 goal, 8 shots) in ANA's 4-2 win. Published history leg. No change.
- #5396: Pageau 0 blocks in 14:06 (-1.7); priced 49%. Published history leg. No change.
- #5399: Max Sasson 0 blocks in 10:06 (-3.0); priced 48%. Published history leg. No change.
- #5401: Alex Killorn 2 shots (1 goal) in 16:00 on projection. Published history leg. No change.
- #5407: Mikael Granlund +1 in ANA's 4-2 win (same result as #5395). Published most-likely leg. No change.

Detail from the feeds:
- #5388 Wyatt Johnston: error=HTTPError
- #5390 Adam Fox: error=HTTPError
- #5392 Shea Theodore: error=HTTPError
- #5393 Macklin Celebrini: error=HTTPError
- #5394 Shea Theodore: error=HTTPError
- #5395 Cutter Gauthier: error=HTTPError
- #5396 Jean-Gabriel Pageau: error=HTTPError
- #5399 Max Sasson: error=HTTPError
- #5401 Alex Killorn: error=HTTPError
- #5407 Mikael Granlund: error=HTTPError

## 2026-12-15: 30 losses from 11 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 5222 | Sam Merrill pra under 12.5 | 16.0 | 0.5492 (Medium) | pass | model 55%, market 52% | variance | role/lineup | root leg of a 5-leg script loss: #5222, #5223, #5224, #5225, #5236; logged as a PASS: no money on it; reviewed for calibration |
| 5223 | Sam Merrill pr under 10.5 | 14.0 | 0.5559 (Medium) | pass | model 55%, market 53% | correlated | correlated | same game script as #5222 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5224 | Jarrett Allen ra under 9.5 | 14.0 | 0.5431 (Medium) | pass | model 60%, market 55% | correlated | variance | same game script as #5222 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5225 | Victor Wembanyama ast over 3.0 | 1.0 | 0.561 (Medium) | lean | model 69%, market 56% | correlated | variance | same game script as #5222 (variance); own read: variance |
| 5227 | Aaron Gordon pra under 16.5 | 18.0 | 0.5445 (Medium) | pass | model 54%, market 52% | variance | variance | root leg of a 7-leg script loss: #5227, #5229, #5230, #5232, #5233, #5238, #5239; logged as a PASS: no money on it; reviewed for calibration |
| 5229 | Aaron Gordon pr under 14.0 | 16.0 | 0.5402 (Medium) | pass | model 54%, market 51% | correlated | correlated | same game script as #5227 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5230 | Jayson Kent pts under 7.5 | 10.0 | 0.6217 (Medium) | lean | model 73%, market 62% | correlated | role/lineup | same game script as #5227 (variance); own read: variance |
| 5232 | Jayson Kent pra under 12.5 | 16.0 | 0.5162 (Low) | pass | model 80%, market 52% | correlated | correlated | same game script as #5227 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5233 | Ja Morant pra under 29.5 | 32.0 | 0.5103 (Low) | pass | model 54%, market 48% (against) | correlated | variance | same game script as #5227 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5236 | Stephon Castle pra under 31.5 | 43.0 | 0.5178 (Low) | pass | model 47% (against), market 50% | correlated | variance | same game script as #5222 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5238 | Nikola Jokić pts under 25.5 | 30.0 | 0.5104 (Low) | pass | model 68%, market 51% | correlated | variance | same game script as #5227 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5239 | Jayson Kent reb under 3.5 | 5.0 | 0.5087 (Low) | pass | model 87%, market 51% | correlated | correlated | same game script as #5227 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5242 | Seth Jones nhl_points over 0.5 | 0.0 | 0.599 (Medium) | lean | model 54%, market 52% | variance | model bias | closest possible loss (missed by the minimum) |
| 5243 | Bryan Rust nhl_sog under 2.0 | 3.0 | 0.5897 (Medium) | lean | model 68%, market 53% | variance | variance | root leg of a 2-leg script loss: #5243, #5250 |
| 5246 | Dylan Holloway nhl_points over 0.5 | 0.0 | 0.5843 (Medium) | pass | model 50%, market 51% | variance | model bias | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5247 | Jason Robertson nhl_sog under 3.0 | 5.0 | 0.6088 (Medium) | pass | model 55%, market 59% | variance | variance | root leg of a 5-leg script loss: #5247, #5248, #5249, #5252, #5256; logged as a PASS: no money on it; reviewed for calibration |
| 5248 | Cole Hutson nhl_sog under 2.0 | 4.0 | 0.6174 (Medium) | lean | model 56%, market 59% | correlated | variance | same game script as #5247 (variance); own read: variance |
| 5249 | Alex Tuch nhl_points over 0.5 | 0.0 | 0.5994 (Medium) | pass | model 50%, market 53% | correlated | model bias | same game script as #5247 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5250 | Gage Goncalves nhl_points under 0.5 | 1.0 | 0.491 (Low) | pass | model 66% | correlated | variance | same game script as #5243 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5252 | Boone Jenner nhl_sog over 1.5 | 1.0 | 0.5239 (Low) | pass | model 55%, market 51% | correlated | variance | same game script as #5247 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5253 | Jean-Gabriel Pageau nhl_blocks over 0.5 | 0.0 | 0.4888 (Low) | pass | model 60% | variance | variance | root leg of a 2-leg script loss: #5253, #5270; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5255 | Jason Zucker nhl_sog under 1.5 | 5.0 | 0.5288 (Low) | pass | model 49% (against), market 50% (against) | variance | variance | root leg of a 2-leg script loss: #5255, #5258; logged as a PASS: no money on it; reviewed for calibration |
| 5256 | Ryan Leonard nhl_points over 0.5 | 0.0 | 0.5557 (Low) | pass | model 48% (against), market 48% (against) | correlated | model bias | same game script as #5247 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5258 | Tage Thompson nhl_toi under 20.5 | 23.88 | 0.5106 (Low) | pass | model 29% (against) | correlated | model bias | same game script as #5255 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5260 | Charlie Coyle nhl_sog over 1.5 | 1.0 | 0.5523 (Low) | pass | model 52%, market 56% | variance | variance | root leg of a 3-leg script loss: #5260, #5261, #5265; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5261 | Kent Johnson nhl_points over 0.5 | 0.0 | 0.5609 (Low) | pass | model 42% (against), market 50% | correlated | model bias | same game script as #5260 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5263 | Jack Hughes nhl_toi over 20.0 | 18.88 | 0.4592 (Low) | pass | model 45% (against) | variance | variance | we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5265 | Shayne Gostisbehere nhl_sog over 1.5 | 1.0 | 0.5264 (Low) | pass | model 56%, market 51% | correlated | variance | same game script as #5260 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5270 | Mathew Barzal nhl_assists under 0.5 | 1.0 | 0.446 (Low) | pass | model 64%, market 52% | correlated | variance | same game script as #5253 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5272 | Jessika Ponchet tennis_games over 20.0 | 17.0 | 0.5099 (Low) | pass | model 56%, market 50% (against) | variance | correlated | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #5222: Sam Merrill 30 min vs 21.8 projected; at projected minutes 11.6 stays under 12.5. Minutes miss (L36 evidence).
- #5223: Same box as #5222: Merrill 12p 2r in +8.2 minutes.
- #5224: Jarrett Allen 12r 2a in 32 min vs 23.2 (+8.8); scaled 10.2 still over 9.5, so not a flip by rule.
- #5225: Wembanyama 1 assist (39 pts) in 31 min vs 36.4; scaled 1.2. Variance. No change.
- #5227: Aaron Gordon 18 in 27 min (+3.7, under the 5-minute bar); missed by 1.5. Variance.
- #5229: Same box as #5227: Gordon 8p 8r.
- #5230: Jayson Kent 26 min vs 11.4 projected (he played 26 in his previous game and Holiday/Hansen were out); at projected minutes 4.4 stays under 7.5. Minutes miss flagged before tip (L36).
- #5232: Same box as #5230: Kent 10p 5r 1a in 26 minutes.
- #5233: Morant 21p 7r 4a in 34 min (+2.2); scaled 29.9. Variance. No change.
- #5236: Castle 23p 6r 14a in 36 min on projection. Rate (14 assists). No change.
- #5238: Jokic 30 pts in 34 min (+2.5); scaled 27.8 still over 25.5. Rate. No change.
- #5239: Same box as #5230: Kent 5 rebounds in 26 minutes.
- #5242: Seth Jones points over priced 59.9% above both the simulation (54%) and DraftKings (52%): the L40 shape; reported at DraftKings' price, never as Medium.
- #5243: Rust 3 SOG (1 goal) in 18.0 TOI on projection. Variance. No change.
- #5246: Holloway points over priced 58.4% above both the simulation (50%) and DraftKings (51%): the L40 shape (a pass).
- #5247: Robertson 5 SOG in 18.5 TOI on projection. Variance. No change.
- #5248: Hutson 4 SOG (1 goal) in 18.5 TOI (-1.7). Variance. No change.
- #5249: Tuch points over priced 59.9% above both the simulation (50%) and DraftKings (53%): the L40 shape (a pass).
- #5250: Goncalves 1 goal; priced 49% on this side. No change.
- #5252: Jenner 1 SOG in 14.1 TOI (-1.2). Variance. No change.
- #5253: Pageau 0 blocks in 13.6 TOI (-3.0); priced 49%. No change.
- #5255: Zucker 5 SOG (2 goals) in 12.0 TOI. Variance. No change.
- #5256: Ryan Leonard points over priced 55.6% above both the simulation (48%) and DraftKings (48%): the L40 shape; reported at DraftKings' price.
- #5258: Tage Thompson TOI under priced 51% off a simulation of 29% with no book line; he played 23:53. NHL no-book legs lifted 15+ points above the simulation by the learned correction are 4-9 (see L40 note).
- #5260: Coyle 1 SOG in 16.5 TOI vs 20.8 in CAR's 8-2 win. Variance. No change.
- #5261: Kent Johnson points over priced 56.1% above both the simulation (42%) and DraftKings (50%): the L40 shape; reported at DraftKings' price.
- #5263: Jack Hughes 18:53 TOI vs 20.0 over, priced 46%. No change.
- #5265: Gostisbehere 1 SOG in 19.0 TOI on projection. Variance. No change.
- #5270: Barzal 1 assist; priced 45% on this side. No change.
- #5272: Same match as #5216: 17 games vs over 20.0.

Detail from the feeds:
- #5242 Seth Jones: error=HTTPError
- #5243 Bryan Rust: error=HTTPError
- #5246 Dylan Holloway: error=HTTPError
- #5247 Jason Robertson: error=HTTPError
- #5248 Cole Hutson: error=HTTPError
- #5249 Alex Tuch: error=HTTPError
- #5250 Gage Goncalves: error=HTTPError
- #5252 Boone Jenner: error=HTTPError
- #5253 Jean-Gabriel Pageau: error=HTTPError
- #5255 Jason Zucker: error=HTTPError
- #5256 Ryan Leonard: error=HTTPError
- #5258 Tage Thompson: error=HTTPError
- #5260 Charlie Coyle: error=HTTPError
- #5261 Kent Johnson: error=HTTPError
- #5263 Jack Hughes: error=HTTPError
- #5265 Shayne Gostisbehere: error=HTTPError
- #5270 Mathew Barzal: error=HTTPError

## 2026-12-14: 60 losses from 17 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 5089 | Scottie Barnes pr under 33.5 | 35.0 | 0.5545 (Medium) | pass | model 50% (against), market 54% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5095 | Kentavious Caldwell-Pope pr over 8.5 | 8.0 | 0.5448 (Medium) | pass | model 52%, market 50% | variance | variance | root leg of a 5-leg script loss: #5095, #5105, #5169, #5179, #5183; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5097 | Mikel Brown Jr. pra under 22.5 | 32.0 | 0.5807 (Medium) | lean | model 61%, market 54% | variance | variance | root leg of a 3-leg script loss: #5097, #5101, #5104 |
| 5101 | Kevin Huerter pr over 13.5 | 9.0 | 0.5528 (Medium) | pass | model 55%, market 51% | correlated | variance | same game script as #5097 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5104 | Danny Wolf reb over 6.0 | 3.0 | 0.558 (Medium) | pass | model 52%, market 56% | correlated | variance | same game script as #5097 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5105 | VJ Edgecombe reb over 5.0 | 3.0 | 0.5539 (Medium) | pass | model 50% (against), market 56% | correlated | variance | same game script as #5095 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5106 | Paul George pr over 29.5 | 13.0 | 0.5439 (Medium) | pass | model 55%, market 50% (against) | model bias | variance | root leg of a 5-leg script loss: #5106, #5107, #5111, #5170, #5182; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5107 | Derrick White pr under 21.5 | 27.0 | 0.5456 (Medium) | pass | model 49% (against), market 52% | correlated | variance | same game script as #5106 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5111 | Sam Hauser reb over 3.5 | 1.0 | 0.549 (Medium) | pass | model 54%, market 54% | correlated | variance | same game script as #5106 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5113 | Tyler Herro pr over 26.5 | 10.0 | 0.5635 (Medium) | pass | model 55%, market 52% | variance | variance | root leg of a 7-leg script loss: #5113, #5116, #5118, #5119, #5120, #5121, #5177; logged as a PASS: no money on it; reviewed for calibration |
| 5116 | Nate Ament pra under 13.5 | 23.0 | 0.5514 (Medium) | pass | model 53%, market 52% | correlated | variance | same game script as #5113 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5118 | Caleb Martin ra under 6.5 | 7.0 | 0.5488 (Medium) | pass | model 58%, market 57% | correlated | role/lineup | same game script as #5113 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5119 | Pete Nance pts over 6.5 | 3.0 | 0.5656 (Medium) | pass | model 58%, market 60% | correlated | variance | same game script as #5113 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5120 | Ryan Rollins reb over 4.0 | 3.0 | 0.5623 (Medium) | pass | model 55%, market 56% | correlated | variance | same game script as #5113 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5121 | Tyler Herro reb over 4.0 | 2.0 | 0.5667 (Medium) | pass | model 59%, market 55% | correlated | correlated | same game script as #5113 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5123 | Davion Mitchell pra under 25.5 | 28.0 | 0.5406 (Medium) | pass | model 58%, market 50% (against) | variance | variance | root leg of a 8-leg script loss: #5123, #5125, #5127, #5128, #5129, #5130, #5131, #5132; logged as a PASS: no money on it; reviewed for calibration |
| 5125 | Norman Powell pts under 18.5 | 34.0 | 0.5577 (Medium) | pass | model 60%, market 53% | correlated | variance | same game script as #5123 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5127 | Klay Thompson pts under 13.5 | 14.0 | 0.5516 (Medium) | pass | model 60%, market 52% | correlated | role/lineup | same game script as #5123 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5128 | Isaac Okoro pra under 13.5 | 18.0 | 0.5415 (Medium) | pass | model 68%, market 54% | correlated | correlated | same game script as #5123 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5129 | Josh Giddey pts under 11.5 | 14.0 | 0.5758 (Medium) | pass | model 62%, market 55% | correlated | role/lineup | same game script as #5123 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5130 | Bobby Portis Jr. pr over 11.5 | 7.0 | 0.5844 (Medium) | lean | model 60%, market 53% | correlated | variance | same game script as #5123 (variance); own read: variance |
| 5131 | Isaac Okoro pts under 8.5 | 12.0 | 0.5431 (Medium) | pass | model 67%, market 54% | correlated | variance | same game script as #5123 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5132 | Davion Mitchell ast under 8.5 | 14.0 | 0.5554 (Medium) | pass | model 59%, market 52% | correlated | correlated | same game script as #5123 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5137 | Taylor Hendricks pr over 12.5 | 8.0 | 0.5629 (Medium) | pass | model 54%, market 52% | variance | variance | root leg of a 3-leg script loss: #5137, #5138, #5187; logged as a PASS: no money on it; reviewed for calibration |
| 5138 | Kris Murray pr over 10.5 | 9.0 | 0.5934 (Low) | pass | model 46% (against), market 59% | correlated | variance | same game script as #5137 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5142 | Kevin Durant pr under 26.5 | 36.0 | 0.5439 (Medium) | pass | model 50%, market 52% | variance | variance | root leg of a 4-leg script loss: #5142, #5143, #5145, #5146; logged as a PASS: no money on it; reviewed for calibration |
| 5143 | OG Anunoby pra under 23.5 | 25.0 | 0.5459 (Medium) | pass | model 63%, market 55% | correlated | variance | same game script as #5142 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5145 | Marcus Smart pr under 13.5 | 14.0 | 0.5646 (Medium) | pass | model 71%, market 56% | correlated | role/lineup | same game script as #5142 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5146 | Mikal Bridges pts under 13.5 | 30.0 | 0.5632 (Medium) | pass | model 61%, market 53% | correlated | variance | same game script as #5142 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5149 | Rudy Gobert pr under 20.5 | 21.0 | 0.5415 (Medium) | pass | model 51%, market 52% | variance | variance | root leg of a 4-leg script loss: #5149, #5150, #5151, #5154; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5150 | Jonathan Kuminga pr over 20.5 | 10.0 | 0.5603 (Medium) | pass | model 52%, market 52% | correlated | variance | same game script as #5149 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5151 | Ayo Dosunmu pa over 20.5 | 20.0 | 0.5442 (Medium) | pass | model 68%, market 55% | correlated | variance | same game script as #5149 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5154 | Rudy Gobert pa over 11.5 | 11.0 | 0.5415 (Medium) | pass | model 62%, market 56% | correlated | variance | same game script as #5149 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5156 | Devin Booker pr under 28.5 | 34.0 | 0.5501 (Medium) | pass | model 55%, market 52% | variance | variance | root leg of a 5-leg script loss: #5156, #5157, #5158, #5159, #5171; logged as a PASS: no money on it; reviewed for calibration |
| 5157 | Nickeil Alexander-Walker pr over 25.5 | 16.0 | 0.5704 (Medium) | pass | model 56%, market 53% | correlated | variance | same game script as #5156 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5158 | Onyeka Okongwu pr over 23.5 | 23.0 | 0.5812 (Medium) | lean | model 57%, market 54% | correlated | role/lineup | same game script as #5156 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 5159 | Dillon Brooks pr over 21.5 | 18.0 | 0.549 (Medium) | pass | model 50%, market 51% | correlated | variance | same game script as #5156 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5163 | Austin Reaves pra under 40.5 | 44.0 | 0.5427 (Medium) | pass | model 53%, market 52% | variance | correlated | root leg of a 7-leg script loss: #5163, #5164, #5165, #5166, #5172, #5186, #5188; logged as a PASS: no money on it; reviewed for calibration |
| 5164 | Zion Williamson pra under 31.5 | 32.0 | 0.5441 (Medium) | pass | model 80%, market 54% | correlated | role/lineup | same game script as #5163 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5165 | Zion Williamson pa under 25.5 | 27.0 | 0.5479 (Medium) | pass | model 79%, market 55% | correlated | correlated | same game script as #5163 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5166 | Walker Kessler reb over 11.5 | 10.0 | 0.5499 (Medium) | pass | model 57%, market 53% | correlated | variance | same game script as #5163 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5169 | Goga Bitadze pra under 18.5 | 27.0 | 0.4968 (Low) | pass | model 36% (against), market 50% (against) | correlated | variance | same game script as #5095 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5170 | Derrick White pra under 27.5 | 36.0 | 0.5114 (Low) | pass | model 46% (against), market 49% (against) | correlated | correlated | same game script as #5106 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5171 | Kingston Flemings pra under 21.5 | 26.0 | 0.5142 (Low) | pass | model 41% (against), market 51% | correlated | variance | same game script as #5156 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5172 | Austin Reaves pts under 29.5 | 31.0 | 0.528 (Low) | pass | model 53%, market 51% | correlated | variance | same game script as #5163 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5177 | Ryan Rollins pa under 19.5 | 28.0 | 0.4642 (Low) | pass | model 52%, market 50% (against) | correlated | variance | same game script as #5113 (variance); own read: model bias; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5179 | Jalen Suggs pts under 13.5 | 26.0 | 0.526 (Low) | pass | model 62%, market 53% | correlated | variance | same game script as #5095 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5182 | AJ Dybantsa reb over 7.0 | 4.0 | 0.5371 (Low) | pass | model 53%, market 53% | correlated | variance | same game script as #5106 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5183 | Anthony Black reb over 4.5 | 3.0 | 0.5309 (Low) | pass | model 50%, market 53% | correlated | variance | same game script as #5095 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5186 | Collin Sexton ast under 2.5 | 4.0 | 0.5216 (Low) | pass | model 47% (against), market 51% | correlated | variance | same game script as #5163 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5187 | Draymond Green pra under 15.5 | 21.0 | 0.5203 (Low) | pass | model 70%, market 52% | correlated | role/lineup | same game script as #5137 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5188 | Ziaire Williams pts over 8.5 | 4.0 | 0.5164 (Low) | pass | model 64%, market 52% | correlated | variance | same game script as #5163 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5196 | Mason Marchment nhl_points over 0.5 | 0.0 | 0.5986 (Low) | pass | model 48% (against), market 54% | variance | model bias | root leg of a 3-leg script loss: #5196, #5197, #5198; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5197 | Jacob Trouba nhl_pm under 0.5 | 1.0 | 0.5417 (Low) | pass | model 58% | correlated | variance | same game script as #5196 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5198 | Macklin Celebrini nhl_toi over 21.0 | 18.1 | 0.4506 (Low) | pass | model 39% (against) | correlated | variance | same game script as #5196 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5201 | Trevor Zegras nhl_points under 0.5 | 1.0 | 0.5117 (Low) | pass | model 67%, market 52% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5207 | Nick Suzuki nhl_assists under 0.5 | 1.0 | 0.4105 (Low) | pass | model 54%, market 49% (against) | model bias | variance | we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5209 | Polina Iatcenko tennis_games over 21.5 | 20.0 | 0.4995 (Low) | pass | model 47% (against), market 50% (against) | variance | variance | we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5213 | Weronika Falkowska tennis_games_won over 6.5 | 6.0 | 0.7341 (Low) | pass | model 74% | variance | model bias | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5216 | Jessika Ponchet tennis_games over 19.5 | 17.0 | 0.5221 (Low) | pass | model 58%, market 50% (against) | variance | model bias | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #5089: Barnes 29p 6r in 36 min (on projection); scaled 35.3 over 33.5. Rate. No change.
- #5095: Caldwell-Pope 6p 2r = 8 vs 8.5 over in 25 min on projection: missed by the minimum. No change.
- #5097: Mikel Brown 22p 2r 8a in 31 min (+2.4); scaled 29.5 still over 22.5. Rate. No change.
- #5101: Huerter 19 min vs 27.4 projected (-8.4); scaled 13.0 still under 13.5, so not a flip by rule. No change.
- #5104: Danny Wolf 3 reb in 15 min vs 27.1 projected (-12.1, 3 fouls); scaled 5.4 still under 6.0, so not a flip by rule.
- #5105: Edgecombe 3 reb in 34 min (+2.7) in ORL's 32-point win. Variance. No change.
- #5106: Paul George 10p 3r in 25 min vs 35.7 projected in BOS's 31-point win; scaled 18.6 still far under 29.5. Blowout script plus rate, not a pricing error on one leg.
- #5107: D. White 23p 4r in 31 min (-4.3); scaled 30.7 over 21.5. Rate. No change.
- #5111: Hauser 1 reb in 22 min (-3.3). Variance. No change.
- #5113: Herro 8p 2r in 27 min vs 34.3 (-7.3) in a 15-point loss; scaled 12.7 still far under 26.5. Rate. No change.
- #5116: Ament 32 min vs 22.0 projected (+10.0); scaled 15.8 still over 13.5, so not a flip by rule; minutes miss noted for L36.
- #5118: Caleb Martin 28 min vs 20.5 projected; at projected minutes r+a 5.1 stays under 6.5. Minutes miss (L36 evidence).
- #5119: Pete Nance 3 pts in 26 min (+3.4). Variance. No change.
- #5120: Rollins 3 reb in 32 min (+4.3). Variance. No change.
- #5121: Same box as #5113: Herro 2 reb in 27 minutes.
- #5123: Davion Mitchell 35 min vs 31.5 (+3.5, under the 5-minute bar); 14 assists. Variance.
- #5125: Norman Powell 34 pts (5-11 from three) in 34 min (+10.7); scaled 23.3 still over 18.5. Rate. No change.
- #5127: Klay Thompson 28 min vs 22.0 projected; at projected minutes 11.0 stays under 13.5. Minutes miss (L36 evidence).
- #5128: Same box as #5131: Okoro 12p 4r 2a in +6.6 minutes.
- #5129: Giddey 30 min vs 23.3 projected; at projected minutes 10.9 stays under 11.5. Minutes miss (L36 evidence).
- #5130: Portis 3p 4r on 1-5 from three in 15 min (-2.2). Variance. No change.
- #5131: Okoro 12 pts in 27 min vs 20.4 (+6.6); scaled 9.1 still over 8.5, so not a flip by rule; L28 minutes WARN was showing.
- #5132: Same box as #5123: Mitchell 14 assists.
- #5137: Hendricks 14 min vs 20.2 (-6.2); scaled 11.5 still under 12.5. Variance.
- #5138: Kris Murray 4p 5r in 26 min (+1.6). Variance. No change.
- #5142: Durant 27p 9r in 37 min (+2.1); scaled 34.0. Rate. No change.
- #5143: Anunoby 25 vs 23.5 in 31 min (+1.7); scaled 23.6. Variance. No change.
- #5145: Marcus Smart 33 min vs 23.9 projected (Sengun questionable); at projected minutes 10.1 stays under 13.5. Minutes miss (L36 evidence).
- #5146: Mikal Bridges 30 pts (6-10 from three) in 41 min (+9.8); scaled 22.8 still over 13.5. Rate. No change.
- #5149: Gobert 21 vs 20.5 under in 36 min (+3.9, under the 5-minute bar): missed by the minimum.
- #5150: Kuminga 7p 3r in 29 min (-4.6). Variance. No change.
- #5151: Dosunmu p+a 20 vs 20.5 over: missed by the minimum. No change.
- #5154: Gobert p+a 11 vs 11.5 over: missed by the minimum. No change.
- #5156: Booker 33p in 33 min (-2.7); scaled 36.8. Rate. No change.
- #5157: Alexander-Walker 15p 1r in 31 min (-4.0). Variance. No change.
- #5158: Okongwu 28 min vs 34.1 projected in an 18-point loss; at projected minutes 28.0 clears 23.5. Minutes miss the other way (fewer minutes); L28 WARN was showing.
- #5159: Dillon Brooks 16p 2r in 31 min (on projection). Variance. No change.
- #5163: Same box as #5172: Reaves 31p 3r 10a = 44.
- #5164: Zion 34 min vs 26.9 projected; at projected minutes 25.3 stays under 31.5. Minutes miss (L36 evidence).
- #5165: Same box as #5164: Zion 24p 3a in +7.1 minutes.
- #5166: Kessler 10 reb in 34 min (on projection). Variance. No change.
- #5169: Bitadze 16p 7r 4a in 28 min (on projection); priced 49.7% on this side. No change.
- #5170: Same box as #5107: White 23p 4r 9a = 36.
- #5171: Flemings 18p 2r 6a in 34 min (on projection). Variance. No change.
- #5172: Reaves 31 pts in 36 min (-1.6); scaled 32.4. Rate. No change.
- #5177: Rollins 24p 4a in 32 min (+4.3); scaled 24.2 still over 19.5. Rate. No change.
- #5179: Suggs 26p 10r in 31 min (+3.0); scaled 23.5. Rate. No change.
- #5182: Dybantsa 4 reb in 34 min (on projection) in a 31-point loss. Variance. No change.
- #5183: Anthony Black 3 reb in 31 min (on projection). Variance. No change.
- #5186: Sexton 4 ast in 18 min (on projection). Dabble had hung 3.5 (63% over 2.5) against DraftKings' 51% under; the Dabble line was right this time. No change.
- #5187: Draymond Green 32 min vs 20.1 projected; at projected minutes 13.2 stays under 15.5. Minutes miss (L36 evidence); the L28 minutes WARN was showing.
- #5188: Ziaire Williams 17 min vs 26.1 (-9.1); scaled 6.1 still under 8.5, so not a flip by rule. Variance.
- #5196: Marchment points over priced 59.9% above both the simulation (48%) and DraftKings (54%): the L40 shape; reported at DraftKings' price and never entered.
- #5197: Trouba +1 in SJ's 5-2 win: missed by the minimum. No change.
- #5198: Celebrini 18:06 TOI vs 21.0 over (priced 45% on this side) in a 5-2 win. No change.
- #5201: Zegras 1 goal in 16.3 TOI on projection. Variance. No change.
- #5207: Suzuki 1 assist; priced 41% on this side, so the loss was the likelier outcome. No change.
- #5209: Ristic-Iatcenko went 20 games vs over 21.5, priced 50%. No change.
- #5213: Falkowska won 6 games vs over 6.5 (priced 73%). The simulation gave Alexandrova 64% to win while Tennis Explorer's de-vigged price was 86%; an underdog games-won over priced off a near-even match. Rule candidate: flag tennis games-won overs on a player the market makes a 15+ pt bigger underdog than the simulation.
- #5216: Monnot-Ponchet went 17 games vs over 19.5. The simulation had it 50/50; Tennis Explorer had Ponchet 78%. A mismatch priced as near-even shortens the match (L41).

Detail from the feeds:
- #5196 Mason Marchment: error=HTTPError
- #5197 Jacob Trouba: error=HTTPError
- #5198 Macklin Celebrini: error=HTTPError
- #5201 Trevor Zegras: error=HTTPError
- #5207 Nick Suzuki: error=HTTPError

## 2026-12-13: 40 losses from 9 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 5014 | Ivica Zubac pra under 25.5 | 47.0 | 0.5555 (Medium) | pass | model 53%, market 52% | variance | variance | root leg of a 13-leg script loss: #5014, #5015, #5016, #5018, #5019, #5020, #5024, #5026, #5029, #5056, #5057, #5060, #5070; logged as a PASS: no money on it; reviewed for calibration |
| 5015 | Andrew Nembhard pra under 22.5 | 24.0 | 0.6051 (Medium) | lean | model 54%, market 58% | correlated | role/lineup | same game script as #5014 (variance); own read: variance |
| 5016 | John Collins pra under 21.5 | 30.0 | 0.5468 (Medium) | pass | model 54%, market 51% | correlated | variance | same game script as #5014 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5018 | Isaiah Joe pr over 20.5 | 8.0 | 0.5708 (Medium) | pass | model 55%, market 52% | correlated | variance | same game script as #5014 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5019 | Aaron Nesmith pra under 19.5 | 41.0 | 0.571 (Medium) | pass | model 50%, market 55% | correlated | variance | same game script as #5014 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5020 | Duncan Robinson pra under 19.0 | 23.0 | 0.5412 (Medium) | pass | model 56%, market 50% (against) | correlated | correlated | same game script as #5014 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5024 | Duncan Robinson pts under 14.5 | 18.0 | 0.5567 (Medium) | pass | model 55%, market 54% | correlated | correlated | same game script as #5014 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5026 | Kevin Huerter pr over 13.5 | 11.0 | 0.603 (Medium) | pass | model 60%, market 55% | correlated | variance | same game script as #5014 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5029 | Andrew Nembhard ast under 6.5 | 10.0 | 0.5521 (Medium) | pass | model 49% (against), market 55% | correlated | correlated | same game script as #5014 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5030 | Alperen Şengün pr over 30.5 | 26.0 | 0.5766 (Medium) | pass | model 52%, market 54% | variance | variance | root leg of a 12-leg script loss: #5030, #5031, #5033, #5034, #5037, #5038, #5039, #5042, #5043, #5059, #5061, #5067; logged as a PASS: no money on it; reviewed for calibration |
| 5031 | Kevin Durant pra under 29.5 | 35.0 | 0.5495 (Medium) | pass | model 54%, market 51% | correlated | role/lineup | same game script as #5030 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5033 | Jabari Smith Jr. pr over 19.5 | 18.0 | 0.5405 (Medium) | pass | model 46% (against), market 51% | correlated | variance | same game script as #5030 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5034 | Amen Thompson pts under 16.5 | 31.0 | 0.5424 (Medium) | pass | model 58%, market 52% | correlated | variance | same game script as #5030 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5037 | Tre Jones pr over 14.5 | 11.0 | 0.5523 (Medium) | pass | model 55%, market 50% (against) | correlated | variance | same game script as #5030 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5038 | Fred VanVleet pr over 14.0 | 4.0 | 0.5725 (Medium) | pass | model 52%, market 53% | correlated | variance | same game script as #5030 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5039 | Nic Claxton pra under 13.5 | 20.0 | 0.5568 (Medium) | pass | model 53%, market 52% | correlated | variance | same game script as #5030 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5042 | Tre Jones ast under 4.5 | 5.0 | 0.5643 (Medium) | pass | model 56%, market 54% | correlated | variance | same game script as #5030 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5043 | Isaac Okoro ra under 4.5 | 9.0 | 0.571 (Medium) | pass | model 60%, market 58% | correlated | variance | same game script as #5030 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5044 | Brandon Ingram pts under 20.5 | 22.0 | 0.541 (Medium) | pass | model 59%, market 51% | variance | role/lineup | root leg of a 2-leg script loss: #5044, #5045; logged as a PASS: no money on it; reviewed for calibration |
| 5045 | Darius Garland pts under 18.5 | 28.0 | 0.5494 (Medium) | pass | model 59%, market 52% | correlated | variance | same game script as #5044 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5050 | De'Andre Hunter pr over 19.5 | 16.0 | 0.5567 (Medium) | pass | model 56%, market 50% | variance | variance | root leg of a 4-leg script loss: #5050, #5051, #5062, #5065; logged as a PASS: no money on it; reviewed for calibration |
| 5051 | Derik Queen pr under 16.5 | 24.0 | 0.5512 (Medium) | pass | model 58%, market 51% | correlated | role/lineup | same game script as #5050 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5056 | Tolu Smith pra under 14.5 | 18.0 | 0.4801 (Low) | pass | model 69%, market 48% (against) | correlated | role/lineup | same game script as #5014 (variance); own read: model bias; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5057 | Isaiah Joe ra under 6.5 | 7.0 | 0.4555 (Low) | pass | model 50% (against), market 47% (against) | correlated | variance | same game script as #5014 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5059 | Alperen Şengün tpm over 0.5 | 0.0 | 0.4835 (Low) | pass | model 51%, market 49% (against) | correlated | variance | same game script as #5030 (variance); own read: model bias; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5060 | Duncan Robinson reb under 2.5 | 3.0 | 0.5005 (Low) | pass | model 68%, market 52% | correlated | correlated | same game script as #5014 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5061 | Jalen Smith pa over 13.5 | 8.0 | 0.4753 (Low) | pass | model 48% (against), market 51% | correlated | variance | same game script as #5030 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5062 | Saddiq Bey pra over 17.5 | 12.0 | 0.4509 (Low) | pass | model 56%, market 52% | correlated | role/lineup | same game script as #5050 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5065 | Yves Missi pra under 12.5 | 20.0 | 0.5124 (Low) | pass | model 60%, market 51% | correlated | variance | same game script as #5050 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5067 | Matas Buzelis reb under 5.0 | 8.0 | 0.5315 (Low) | pass | model 69%, market 55% | correlated | variance | same game script as #5030 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5070 | Duncan Robinson ra under 4.5 | 5.0 | 0.5037 (Low) | pass | model 60% | correlated | role/lineup | same game script as #5014 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5071 | William Nylander nhl_sog under 2.0 | 3.0 | 0.5736 (Low) | pass | model 60%, market 54% | variance | variance | root leg of a 2-leg script loss: #5071, #5080; logged as a PASS: no money on it; reviewed for calibration |
| 5075 | Brayden Point nhl_pm under 0.5 | 3.0 | 0.573 (Low) | pass | model 67% | variance | variance | root leg of a 4-leg script loss: #5075, #5076, #5082, #5084; logged as a PASS: no money on it; reviewed for calibration |
| 5076 | Gage Goncalves nhl_points under 0.5 | 3.0 | 0.4819 (Low) | pass | model 64%, market 49% (against) | correlated | correlated | same game script as #5075 (variance); own read: model bias; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 5077 | Mika Zibanejad nhl_pm under 0.5 | 1.0 | 0.5726 (Low) | pass | model 67% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5080 | Jack Roslovic nhl_hits under 0.5 | 2.0 | 0.5507 (Low) | pass | model 56% | correlated | variance | same game script as #5071 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5082 | Ross Johnston nhl_hits over 3.5 | 2.0 | 0.4659 (Low) | pass | model 38% (against) | correlated | correlated | same game script as #5075 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5084 | Alexey Toropchenko nhl_hits over 2.5 | 1.0 | 0.4914 (Low) | pass | model 50% | correlated | correlated | same game script as #5075 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 5085 | Polina Iatcenko tennis_games over 20.5 | 20.0 | 0.5272 (Low) | pass | model 52% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5086 | Greet Minnen tennis_first_set over 8.5 | 7.0 | 0.6548 (Low) | pass | model 66% | variance | model bias | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #5014: Zubac 28p 16r in 36 min (+8.7 vs 27.3 projected); scaled to projected minutes still 35.6 over 25.5: a rate outburst, not minutes. No change.
- #5015: Nembhard 38 min vs 30.3 projected; at projected minutes 19.1 stays under 22.5. Minutes miss (L36 evidence).
- #5016: Collins 19p 9r in 33 min (+5.4); scaled 25.1 still over 21.5. Rate, not minutes. No change.
- #5018: Isaiah Joe 5p 3r on 1-6 from three in 32 min (on projection). Shooting variance. No change.
- #5019: Nesmith 32p on 6-8 from three in 34 min (+2.1). Shooting outburst. No change.
- #5020: Same box as #5070: Robinson's 32 minutes and 11 three-point attempts drove pra 23.
- #5024: Same box as #5070: Robinson 18 points on 11 threes in +5.2 minutes.
- #5026: Huerter 10p 1r in 25 min (-3.4); scaled 12.5 still under 13.5. Variance. No change.
- #5029: Same box as #5015: Nembhard's 38 minutes and 10 assists. No separate cause.
- #5030: Sengun 18p 8r (11a went to assists) in 33 min on projection. Variance. No change.
- #5031: Durant 38 min vs 29.6 projected; at projected minutes 27.3 stays under 29.5. Minutes miss (L36 evidence).
- #5033: Jabari Smith 9p 9r in 34 min (+6 minutes did not help); 0-2 from three. Variance. No change.
- #5034: Amen Thompson 31 pts in 38 min (+9.3); scaled 23.4 still over 16.5. Rate outburst. No change.
- #5037: Tre Jones 11p 0r in 25 min (+4.3); zero rebounds. Variance. No change.
- #5038: VanVleet 3p 1r on 1-6 from three in 34 min (+8.3). Shooting variance. No change.
- #5039: Claxton 15p 5r in 24 min (+5.2); scaled 15.7 still over 13.5. Rate. No change.
- #5042: Tre Jones 5 ast vs 4.5 under, +4.3 minutes (under the 5-minute bar). Missed by the minimum. No change.
- #5043: Okoro 7r 2a in 28 min (+5.8); scaled 7.1 still over 4.5. Rate. No change.
- #5044: Ingram 41 min vs 32.1 projected; at projected minutes 17.2 stays under 20.5. Minutes miss; this leg was withdrawn (fresh label Low) and not published.
- #5045: Garland 28 pts in 38 min (+9.1); scaled 21.3 still over 18.5. Rate. No change.
- #5050: Hunter 14p 2r in 34 min on projection. Variance. No change.
- #5051: Derik Queen 28 min vs 18.6 projected; at projected minutes 15.9 stays under 16.5. Minutes miss (L36 evidence).
- #5056: Tolu Smith 21 min vs 12 projected; at projected minutes 10.3 stays under 14.5. Minutes miss (L36 evidence).
- #5057: Isaiah Joe 3r 4a = 7 vs 6.5 under: missed by the minimum, minutes on projection. No change.
- #5059: Sengun took 0 threes in 33 min; the 0.5 tpm over priced 48% (Low). No change.
- #5060: Same box as #5070: Robinson 3 rebounds in +5.2 minutes (scaled 2.5, on the line).
- #5061: Jalen Smith 4p 4a in 24 min (+1.6). Variance. No change.
- #5062: Saddiq Bey 16 min vs 24.8 projected; at projected minutes 18.6 clears 17.5. Minutes miss the other way (fewer minutes).
- #5065: Missi 8p 10r in 19 min (+3.4); scaled 16.4 still over 12.5. Rate. No change.
- #5067: Buzelis 8 reb in 37 min vs 25.1 projected (+11.9); scaled 5.4 still over 5.0, so not a flip by rule, but the minutes miss was the biggest of the night (note for L36).
- #5070: D. Robinson 32 min vs 26.8 projected; at projected minutes r+a 4.2 stays under 4.5. Minutes miss (L36 evidence).
- #5071: Nylander 3 SOG vs under 2.0 in 19.0 TOI (+2.2); scaled 2.7. Variance. No change.
- #5075: Point +3 in TB's 7-2 win: a blowout script; plus/minus under priced only 57% Low. No change.
- #5076: TB 7-2 script (#5075): Goncalves 1g 2a. Priced 48% on this side, so the loss was the likelier outcome.
- #5077: Zibanejad +1 in a 2-1 NYR win: missed by the minimum. No change.
- #5080: Roslovic 2 hits vs 0.5 under in 14.3 TOI (-2.1). Variance. No change.
- #5082: TB 7-2 script (#5075): STL chasing with the puck, Johnston 2 hits (27 PIM, TOI on projection). Priced 47%.
- #5084: TB 7-2 script (#5075): STL chasing with the puck, Toropchenko 1 hit in 11.8 TOI (-2.2). Priced 49%.
- #5085: Ristic-Iatcenko went 20 games vs over 20.5: missed by the minimum. No change.
- #5086: Minnen first set went short (7 games vs over 8.5). The simulation had her 54% to win; the market check on Dec 13 had her near 87%. A mismatch the simulation priced as near-even (L41).

Detail from the feeds:
- #5071 William Nylander: error=HTTPError
- #5075 Brayden Point: error=HTTPError
- #5076 Gage Goncalves: error=HTTPError
- #5077 Mika Zibanejad: error=HTTPError
- #5080 Jack Roslovic: error=HTTPError
- #5082 Ross Johnston: error=HTTPError
- #5084 Alexey Toropchenko: error=HTTPError

## 2026-12-12: 46 losses from 17 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 4896 | Tyler Herro pr over 25.5 | 18.0 | 0.5709 (Medium) | lean | model 50%, market 54% | variance | variance | root leg of a 6-leg script loss: #4896, #4898, #4900, #4901, #4902, #4955 |
| 4898 | Zach Edey pra under 18.5 | 29.0 | 0.5521 (Medium) | pass | model 58%, market 51% | correlated | variance | same game script as #4896 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4900 | Zach Edey pr under 17.5 | 27.0 | 0.5531 (Medium) | pass | model 59%, market 52% | correlated | correlated | same game script as #4896 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4901 | Isaiah Stewart pr over 15.5 | 14.0 | 0.5553 (Medium) | pass | model 57%, market 50% | correlated | variance | same game script as #4896 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4902 | Jaylen Wells pr over 14.5 | 12.0 | 0.5451 (Medium) | pass | model 52%, market 50% (against) | correlated | role/lineup | same game script as #4896 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4906 | Kyshawn George pr over 20.5 | 19.0 | 0.5478 (Medium) | pass | model 50% (against), market 51% | variance | variance | root leg of a 5-leg script loss: #4906, #4909, #4962, #4965, #4970; logged as a PASS: no money on it; reviewed for calibration |
| 4909 | Moussa Diabaté pts under 10.0 | 11.0 | 0.545 (Medium) | pass | model 71%, market 55% | correlated | role/lineup | same game script as #4906 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4911 | Desmond Bane pra under 24.5 | 28.0 | 0.545 (Medium) | pass | model 58%, market 51% | variance | variance | root leg of a 4-leg script loss: #4911, #4913, #4914, #4980; logged as a PASS: no money on it; reviewed for calibration |
| 4913 | Desmond Bane pr under 21.5 | 24.0 | 0.5479 (Medium) | pass | model 59%, market 51% | correlated | correlated | same game script as #4911 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4914 | Jalen Suggs pra under 18.5 | 31.0 | 0.5441 (Medium) | pass | model 53%, market 52% | correlated | variance | same game script as #4911 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4920 | Yaxel Lendeborg pra under 29.5 | 43.0 | 0.5421 (Medium) | pass | model 56%, market 51% | variance | variance | root leg of a 2-leg script loss: #4920, #4923; logged as a PASS: no money on it; reviewed for calibration |
| 4923 | Evan Mobley ra under 10.5 | 14.0 | 0.5567 (Medium) | pass | model 68%, market 56% | correlated | role/lineup | same game script as #4920 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4927 | Mikal Bridges pra under 19.5 | 27.0 | 0.5408 (Medium) | pass | model 56%, market 50% | variance | variance | root leg of a 4-leg script loss: #4927, #4930, #4932, #4964; logged as a PASS: no money on it; reviewed for calibration |
| 4930 | Mikal Bridges pr under 16.5 | 23.0 | 0.545 (Medium) | pass | model 59%, market 51% | correlated | correlated | same game script as #4927 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4932 | Landry Shamet pr over 12.5 | 5.0 | 0.5573 (Medium) | pass | model 56%, market 50% | correlated | variance | same game script as #4927 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4936 | Bones Hyland pra under 24.5 | 39.0 | 0.5435 (Medium) | pass | model 52%, market 52% | variance | variance | root leg of a 9-leg script loss: #4936, #4937, #4938, #4940, #4941, #4966, #4969, #4972, #4975; logged as a PASS: no money on it; reviewed for calibration |
| 4937 | Ayo Dosunmu pr under 23.5 | 25.0 | 0.5425 (Medium) | pass | model 58%, market 51% | correlated | variance | same game script as #4936 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4938 | Miles Bridges pts under 13.5 | 26.0 | 0.5441 (Medium) | pass | model 57%, market 52% | correlated | variance | same game script as #4936 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4940 | Rudy Gobert pts under 10.5 | 12.0 | 0.556 (Medium) | pass | model 60%, market 53% | correlated | variance | same game script as #4936 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4941 | Jordan Goodwin pts under 7.5 | 10.0 | 0.5485 (Medium) | pass | model 53%, market 53% | correlated | variance | same game script as #4936 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4945 | Keyonte George pr over 22.5 | 14.0 | 0.5492 (Medium) | pass | model 50% (against), market 51% | variance | variance | root leg of a 2-leg script loss: #4945, #4948; logged as a PASS: no money on it; reviewed for calibration |
| 4948 | DeMar DeRozan pr over 12.5 | 10.0 | 0.5555 (Medium) | pass | model 53%, market 51% | correlated | variance | same game script as #4945 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4955 | Cam Spencer pra under 28.5 | 36.0 | 0.5067 (Low) | pass | model 46% (against), market 49% (against) | correlated | variance | same game script as #4896 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4962 | Grant Williams pr over 10.5 | 6.0 | 0.5328 (Low) | pass | model 50%, market 49% (against) | correlated | variance | same game script as #4906 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4964 | Giannis Antetokounmpo pr over 40.5 | 40.0 | 0.4741 (Low) | pass | model 36% (against), market 47% (against) | correlated | variance | same game script as #4927 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4965 | Will Riley pts under 5.5 | 6.0 | 0.4727 (Low) | pass | model 42% (against), market 47% (against) | correlated | variance | same game script as #4906 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4966 | Bones Hyland pa under 21.5 | 34.0 | 0.4781 (Low) | pass | model 52%, market 51% | correlated | correlated | same game script as #4936 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4967 | Scoot Henderson pra under 20.5 | 24.0 | 0.5176 (Low) | pass | model 50%, market 49% (against) | model bias | variance | root leg of a 2-leg script loss: #4967, #4974; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4969 | Ayo Dosunmu ra under 8.5 | 10.0 | 0.5376 (Low) | pass | model 58%, market 55% | correlated | correlated | same game script as #4936 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4970 | Brandon Miller pts under 19.5 | 25.0 | 0.5329 (Low) | pass | model 56%, market 51% | correlated | variance | same game script as #4906 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4972 | Jordan Goodwin reb over 4.0 | 2.0 | 0.5253 (Low) | pass | model 57%, market 50% | correlated | variance | same game script as #4936 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4974 | Onyeka Okongwu reb over 7.5 | 5.0 | 0.5239 (Low) | pass | model 50%, market 52% | correlated | variance | same game script as #4967 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4975 | Jonathan Kuminga ast over 2.5 | 2.0 | 0.5179 (Low) | pass | model 58%, market 52% | correlated | variance | same game script as #4936 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4980 | Jalen Suggs pa under 14.5 | 26.0 | 0.5048 (Low) | pass | model 57%, market 53% | correlated | correlated | same game script as #4911 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4983 | Jackson Blake nhl_sog under 2.5 | 3.0 | 0.5114 (Low) | pass | model 50% (against) | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4987 | Drew Doughty nhl_pm over 0.5 | -1.0 | 0.5822 (Low) | pass | model 43% (against) | variance | model bias | root leg of a 2-leg script loss: #4987, #5009; logged as a PASS: no money on it; reviewed for calibration |
| 4988 | Easton Cowan nhl_hits under 1.5 | 4.0 | 0.5934 (Low) | pass | model 72% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4990 | Dylan Guenther nhl_pm under 0.5 | 1.0 | 0.5704 (Low) | pass | model 66% | variance | correlated | root leg of a 2-leg script loss: #4990, #5005; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4992 | Ryan Leonard nhl_points over 0.5 | 0.0 | 0.5648 (Low) | pass | model 45% (against), market 51% | variance | model bias | root leg of a 2-leg script loss: #4992, #4996; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4994 | Kaapo Kakko nhl_sog under 1.5 | 2.0 | 0.5544 (Low) | pass | model 59%, market 53% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4995 | Jackson LaCombe nhl_assists over 0.5 | 0.0 | 0.4823 (Low) | pass | model 38% (against), market 50% | variance | variance | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4996 | Brock Nelson nhl_fow under 9.0 | 10.0 | 0.5182 (Low) | pass | model 54% | correlated | variance | same game script as #4992 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5001 | Marco Kasper nhl_sog over 1.5 | 0.0 | 0.5161 (Low) | pass | model 51%, market 52% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 5005 | MacKenzie Weegar nhl_pm under 0.5 | 4.0 | 0.5594 (Low) | pass | model 61% | correlated | correlated | same game script as #4990 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 5007 | Mason McTavish nhl_points under 0.5 | 1.0 | 0.5392 (Low) | pass | model 67%, market 56% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 5009 | Jonathan Lekkerimäki nhl_sog over 1.5 | 1.0 | 0.5052 (Low) | pass | model 50%, market 51% | correlated | variance | same game script as #4987 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #4896: 17 pts + 1 reb in 32 min, as projected (32.9), in a 33-point MIL loss; the simulation median (25) and last 5 (1 of 5) were marked against (published model leg)
- #4898: 19-8-2 = 29 in 23 min vs 18.7 (+4.3) in a 33-point MEM win; at projected minutes 23.6, still over: rate (pass)
- #4900: same box as #4898: Edey 27 pts + reb (pass)
- #4901: 14 in 19 min vs 21.3 in a 33-point game; at projected minutes 15.7, just over; minutes off by under 5 (pass)
- #4902: 20 min vs 25.0 projected (-5.0) in a 33-point MEM win; 15 pts + reb + ast, at projected minutes 15.0, over 14.5 (pass)
- #4906: 12 pts + 7 reb in 33 min, as projected, with 6 fouls: rate (pass)
- #4909: 30 min vs 23.9 projected (+6.1); 11 pts, at projected minutes 8.8, under 10 (pass)
- #4911: 20-4-4 = 28 in 36 min vs 31.3 (+4.7, the L36 pattern but under the 5-minute mark); at projected minutes 24.3, just under (pass)
- #4913: same box as #4911: Bane 24 pts + reb (pass)
- #4914: 22-5-4 = 31 in 27 min vs 25.4; at projected minutes 29.2: rate (pass)
- #4920: 27-7-9 = 43 in 36 min vs 30.3 (+5.7); at projected minutes 36.2, still over: rate (pass)
- #4923: 36 min vs 24.4 projected (+11.6); 10 reb + 4 ast, at projected minutes 9.5, under 10.5 (pass)
- #4927: 16-7-4 = 27 in 38 min vs 29.2 (+8.8, L36 pattern); at projected minutes 20.7, still over (pass)
- #4930: same box as #4927: Bridges 23 pts + reb (pass)
- #4932: 3 pts + 2 reb in 26 min vs 29.9: rate (pass)
- #4936: 28-5-6 = 39 in 34 min vs 25.2 (+8.8, L36 pattern, Edwards out); at projected minutes 28.9, still over (pass)
- #4937: 23 pts + 2 reb in 36 min vs 32.4 (+3.6); at projected minutes 22.5, under: minutes off by under 5 (pass)
- #4938: 26 pts in 29 min vs 26.4: rate (pass)
- #4940: 12 pts in 35 min vs 30.1 (+4.9, just under the 5-minute mark); at projected minutes 10.3 (pass)
- #4941: 10 pts in 22 min, as projected: rate (pass)
- #4945: 12 pts + 2 reb in 32 min, as projected: rate (pass)
- #4948: 9 pts + 1 reb in 21 min, as projected: rate (pass)
- #4955: 25-3-8 = 36 in 29 min, as projected; the matchup (MIL 2nd-softest) and usage reasons were marked against and were right (published history leg)
- #4962: 2 pts + 4 reb in 19 min vs 20.1; the median, history and usage reasons were marked against (published history leg)
- #4964: 23 pts + 17 reb = 40, missed by 0.5; priced 47.4% (published history leg)
- #4965: 6 pts in 20 min vs 18.8, over by 0.5; priced 47.3% with every reason against (published history leg)
- #4966: same box as #4936: Hyland 28 pts + 6 ast in 34 min vs 25.2 (published history leg)
- #4967: 19-3-2 = 24 in 25 min vs 28.5 with 6 fouls; at projected minutes 27.4: rate; last 5 and usage were marked against (published history leg)
- #4969: same box as #4937: Dosunmu 2 reb + 8 ast = 10 in 36 min vs 32.4; at projected minutes 9.0 (published most-likely leg)
- #4970: 25 pts in 36 min vs 28.9 (+7.1, L36 pattern); at projected minutes 20.1, still over 19.5 (published most-likely leg)
- #4972: 2 reb in 22 min, as projected (21.3): rate (published most-likely leg)
- #4974: 5 reb in 25 min vs 32.3 (-7.3); at projected minutes 6.5, still under 7.5: rate (published most-likely leg)
- #4975: 2 ast in 35 min vs 31.3: rate (published most-likely leg)
- #4980: same box as #4914: Suggs 22 pts + 4 ast in 27 min (published most-likely leg)
- #4983: 3 shots and a goal in 14:36 vs 18.6 (-4.0); at projected ice time 3.8, still over (published history and model leg, Sun Dec 13)
- #4987: -1 in 20:18; priced 58.2% above both inputs (sim 43.2%, 50% for the missing book) by the learned plus/minus-over correction built on 12 legs: the L40 shape (published model leg)
- #4988: 4 hits in 17:18 vs 14.8; no book line, sim 71.7% (published model leg)
- #4990: UTA won 7-1: Guenther +1 with a goal (published history leg)
- #4992: 0 points on 5 shots in 14:48 with 4:01 on the power play; priced 56.5% above both inputs (sim 45.3%, DK 51.3%): L40 (published history leg, reported at DK's price)
- #4994: 2 shots in 17:54 vs 17.2: rate; the matchup and ice-time reasons were marked against (published history leg)
- #4995: 0 assists in 24:42 vs 21.4; priced 48.2% (published history leg)
- #4996: 10 faceoffs won in 15:48 vs 20.1 (-4.4); at projected ice time 12.8, still over (published history leg)
- #5001: 0 shots in 13:12 vs 13.8: rate (published history leg)
- #5005: UTA won 7-1: Weegar +4 (published most-likely leg)
- #5007: 1 goal in 15:54 in an 8-4 DAL win (published most-likely leg)
- #5009: 1 shot in 15:12 vs 16.1: rate (published most-likely leg)

Detail from the feeds:
- #4983 Jackson Blake: error=HTTPError
- #4987 Drew Doughty: error=HTTPError
- #4988 Easton Cowan: error=HTTPError
- #4990 Dylan Guenther: error=HTTPError
- #4992 Ryan Leonard: error=HTTPError
- #4994 Kaapo Kakko: error=HTTPError
- #4995 Jackson LaCombe: error=HTTPError
- #4996 Brock Nelson: error=HTTPError
- #5001 Marco Kasper: error=HTTPError
- #5005 MacKenzie Weegar: error=HTTPError
- #5007 Mason McTavish: error=HTTPError
- #5009 Jonathan Lekkerimäki: error=HTTPError

## 2026-12-11: 17 losses from 6 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 4859 | Devin Vassell pra under 19.5 | 22.0 | 0.5587 (Medium) | lean | model 56%, market 53% | variance | variance | root leg of a 6-leg script loss: #4859, #4861, #4862, #4863, #4866, #4867 |
| 4861 | Devin Vassell pr under 16.5 | 19.0 | 0.5536 (Medium) | pass | model 57%, market 52% | correlated | correlated | same game script as #4859 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4862 | Derrick White pr under 16.0 | 23.0 | 0.5484 (Medium) | pass | model 57%, market 52% | correlated | variance | same game script as #4859 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4863 | Neemias Queta pr over 15.5 | 12.0 | 0.5613 (Low) | pass | model 47% (against), market 53% | correlated | variance | same game script as #4859 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4866 | Sam Hauser pts over 5.5 | 2.0 | 0.464 (Low) | pass | model 52%, market 49% (against) | correlated | variance | same game script as #4859 (variance); own read: model bias; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4867 | Dylan Harper pa over 20.5 | 18.0 | 0.4622 (Low) | pass | model 36% (against), market 52% | correlated | variance | same game script as #4859 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4870 | Jacob Trouba nhl_toi under 21.25 | 22.45 | 0.5736 (Low) | pass | model 70% | variance | variance | root leg of a 3-leg script loss: #4870, #4885, #4891; logged as a PASS: no money on it; reviewed for calibration |
| 4871 | Taylor Hall nhl_points over 0.5 | 0.0 | 0.577 (Low) | pass | model 51%, market 51% | variance | model bias | root leg of a 2-leg script loss: #4871, #4879; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4873 | Adam Fox nhl_toi under 23.25 | 23.33 | 0.6014 (Low) | pass | model 81% | variance | variance | root leg of a 3-leg script loss: #4873, #4887, #4893; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4875 | Kyle Connor nhl_sog under 3.5 | 5.0 | 0.5094 (Low) | pass | model 48% (against) | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4879 | Logan Stankoven nhl_sog over 2.5 | 1.0 | 0.5133 (Low) | pass | model 59%, market 50% (against) | correlated | variance | same game script as #4871 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4882 | Tyson Foerster nhl_points under 0.5 | 3.0 | 0.5042 (Low) | pass | model 61%, market 52% | variance | variance | root leg of a 2-leg script loss: #4882, #4883; logged as a PASS: no money on it; reviewed for calibration |
| 4883 | Yegor Sharangovich nhl_sog under 1.5 | 2.0 | 0.4988 (Low) | pass | model 48% (against), market 49% (against) | correlated | correlated | same game script as #4882 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4885 | Michael Misa nhl_sog under 1.5 | 5.0 | 0.5153 (Low) | pass | model 48% (against), market 51% | correlated | variance | same game script as #4870 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4887 | Emmitt Finnie nhl_points under 0.5 | 1.0 | 0.4864 (Low) | pass | model 64%, market 49% (against) | correlated | variance | same game script as #4873 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4891 | Kiefer Sherwood nhl_sog over 1.5 | 1.0 | 0.5363 (Low) | pass | model 59%, market 52% | correlated | variance | same game script as #4870 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4893 | Will Cuylle nhl_hits over 3.5 | 3.0 | 0.5224 (Low) | pass | model 61% | correlated | variance | same game script as #4873 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #4859: 13-6-3 = 22 in 32 min, exactly as projected (32.3): rate. Withdrawn Dec 11 (MORE-ONLY), never published; root leg of the Cup Final script (BOS 94-84)
- #4861: same box as #4859: Vassell 13 pts + 6 reb in 32 min (pass, never published)
- #4862: 19 pts + 4 reb in 36 min vs 28.5 projected (+7.5, the L36 minutes pattern in a final); at projected minutes 18.2, still over 16: rate
- #4863: 7 pts + 5 reb in 22 min vs 21.3 with 4 fouls; at projected minutes 11.6: rate
- #4866: 2 pts (0-4 from three) in 13 min vs 16.8; at projected minutes 2.6. Priced 46.4%, the matchup and usage reasons were marked against (published history leg)
- #4867: 11 pts + 7 ast = 18 in 32 min vs 27.3 (+4.7); at projected minutes 15.4. Priced 46.2%; the simulation (36%) and BOS matchup were right (published history leg)
- #4870: 22:27 vs a 21.25 line and 20.4 projected, near his 21.8 season average, in a 5-2 SJ win; no book line, sim 70% (published model leg)
- #4871: 0 points in 14:42 vs 16.8; priced 57.7% above both inputs (sim 51.2%, DK 51.3%): L40 (published model leg, reported at DK's price)
- #4873: 23:20 vs a 23.25 line (missed by 0.08) and 20.9 projected, near his 22.8 season average; no book line, sim 81% (published model leg)
- #4875: 5 shots in 23:24, as projected (23.0): rate; his over (#4894, history list) won (published model leg)
- #4879: 1 shot in 16:24 vs 16.8 projected: rate; the sim (59%) was above DK (50%) and DK was right (published history leg)
- #4882: hat trick (3 goals on 6 shots) in 16:48, exactly as projected, in a 4-0 PHI win (published history leg)
- #4883: same PHI 4-0 script as #4882: CGY trailing all game, 2 shots in 14:42 vs 18.9 (published history leg)
- #4885: 5 shots in 16:00 vs 16.9 projected: rate (published history leg)
- #4887: 1 assist in 21:24 vs 17.7 (+3.7); at projected ice time 0.8, still over. Priced 48.6%, DK 48.7% (published history leg)
- #4891: 1 shot in 14:06 vs 16.2 with 9 PIM; at projected ice time 1.2, still under (published most-likely leg)
- #4893: 3 hits (and 2 goals) in 16:54 vs 18.2; at projected ice time 3.2: missed by one (published most-likely leg)

Detail from the feeds:
- #4870 Jacob Trouba: error=HTTPError
- #4871 Taylor Hall: error=HTTPError
- #4873 Adam Fox: error=HTTPError
- #4875 Kyle Connor: error=HTTPError
- #4879 Logan Stankoven: error=HTTPError
- #4882 Tyson Foerster: error=HTTPError
- #4883 Yegor Sharangovich: error=HTTPError
- #4885 Michael Misa: error=HTTPError
- #4887 Emmitt Finnie: error=HTTPError
- #4891 Kiefer Sherwood: error=HTTPError
- #4893 Will Cuylle: error=HTTPError

## 2026-12-10: 76 losses from 23 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 4728 | Jalen Smith pts under 12.5 | 14.0 | 0.5589 (Medium) | pass | model 59%, market 52% | variance | variance | root leg of a 5-leg script loss: #4728, #4730, #4731, #4734, #4735; logged as a PASS: no money on it; reviewed for calibration |
| 4730 | Isaac Okoro pra under 11.5 | 14.0 | 0.5697 (Medium) | pass | model 59%, market 53% | correlated | role/lineup | same game script as #4728 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4731 | Jalen Smith ra under 9.5 | 10.0 | 0.5564 (Medium) | pass | model 63%, market 55% | correlated | correlated | same game script as #4728 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4734 | Isaac Okoro pts under 7.0 | 9.0 | 0.5477 (Medium) | pass | model 57%, market 52% | correlated | correlated | same game script as #4728 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4735 | Buddy Hield tpm over 1.5 | 1.0 | 0.5738 (Medium) | lean | model 62%, market 56% | correlated | variance | same game script as #4728 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 4738 | Grant Williams pts under 6.5 | 11.0 | 0.5426 (Medium) | pass | model 52%, market 52% | variance | variance | root leg of a 3-leg script loss: #4738, #4812, #4821; logged as a PASS: no money on it; reviewed for calibration |
| 4742 | Duncan Robinson pts under 13.5 | 15.0 | 0.5481 (Medium) | pass | model 53%, market 53% | variance | variance | root leg of a 3-leg script loss: #4742, #4743, #4805; logged as a PASS: no money on it; reviewed for calibration |
| 4743 | Dominick Barlow pts under 8.5 | 12.0 | 0.5586 (Medium) | pass | model 60%, market 52% | correlated | variance | same game script as #4742 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4744 | Mikel Brown Jr. pra under 22.5 | 35.0 | 0.5444 (Medium) | pass | model 54%, market 51% | variance | variance | root leg of a 5-leg script loss: #4744, #4745, #4746, #4747, #4749; logged as a PASS: no money on it; reviewed for calibration |
| 4745 | Mikel Brown Jr. pr under 18.0 | 30.0 | 0.5548 (Medium) | pass | model 54%, market 53% | correlated | correlated | same game script as #4744 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4746 | Mikel Brown Jr. pts under 15.5 | 29.0 | 0.5501 (Medium) | pass | model 53%, market 53% | correlated | correlated | same game script as #4744 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4747 | Noah Clowney pr over 13.5 | 12.0 | 0.5431 (Medium) | pass | model 55%, market 52% | correlated | variance | same game script as #4744 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4749 | Mikel Brown Jr. ast under 4.5 | 5.0 | 0.5426 (Medium) | pass | model 59%, market 52% | correlated | correlated | same game script as #4744 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4750 | James Harden pr under 23.5 | 25.0 | 0.5496 (Medium) | pass | model 56%, market 51% | variance | variance | root leg of a 4-leg script loss: #4750, #4752, #4756, #4809; logged as a PASS: no money on it; reviewed for calibration |
| 4752 | James Harden pts under 18.5 | 20.0 | 0.547 (Medium) | pass | model 55%, market 52% | correlated | correlated | same game script as #4750 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4756 | Jaylon Tyson reb over 3.5 | 3.0 | 0.5425 (Medium) | pass | model 58%, market 53% | correlated | variance | same game script as #4750 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4760 | Daniel Gafford pr under 17.0 | 31.0 | 0.5578 (Medium) | pass | model 50%, market 54% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4763 | Tyler Herro pra under 30.5 | 37.0 | 0.5566 (Medium) | pass | model 57%, market 52% | variance | role/lineup | root leg of a 4-leg script loss: #4763, #4765, #4767, #4768; logged as a PASS: no money on it; reviewed for calibration |
| 4765 | Jaime Jaquez Jr. pra under 20.5 | 32.0 | 0.5414 (Medium) | pass | model 53%, market 51% | correlated | variance | same game script as #4763 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4767 | Ryan Rollins pr over 17.5 | 5.0 | 0.5455 (Medium) | pass | model 54%, market 52% | correlated | variance | same game script as #4763 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4768 | Jaime Jaquez Jr. pr under 17.5 | 27.0 | 0.5497 (Medium) | pass | model 54%, market 52% | correlated | correlated | same game script as #4763 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4772 | Aday Mara pra under 21.5 | 24.0 | 0.5415 (Medium) | pass | model 53%, market 51% | variance | variance | root leg of a 6-leg script loss: #4772, #4773, #4774, #4775, #4776, #4811; logged as a PASS: no money on it; reviewed for calibration |
| 4773 | Dillon Brooks pts under 16.5 | 33.0 | 0.5563 (Medium) | pass | model 57%, market 53% | correlated | variance | same game script as #4772 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4774 | Jared McCain pts under 14.5 | 20.0 | 0.5544 (Medium) | pass | model 56%, market 53% | correlated | variance | same game script as #4772 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4775 | Khaman Maluach ra under 8.5 | 9.0 | 0.5413 (Medium) | pass | model 57%, market 55% | correlated | role/lineup | same game script as #4772 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4776 | Isaiah Hartenstein pts under 8.5 | 10.0 | 0.5454 (Medium) | pass | model 54%, market 52% | correlated | variance | same game script as #4772 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4778 | Austin Reaves pra under 39.5 | 44.0 | 0.54 (Medium) | pass | model 51%, market 52% | variance | correlated | root leg of a 8-leg script loss: #4778, #4779, #4780, #4781, #4782, #4783, #4806, #4822; logged as a PASS: no money on it; reviewed for calibration |
| 4779 | Austin Reaves pr under 33.5 | 37.0 | 0.545 (Medium) | pass | model 52%, market 52% | correlated | correlated | same game script as #4778 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4780 | Austin Reaves pts under 29.5 | 34.0 | 0.5494 (Medium) | pass | model 54%, market 53% | correlated | variance | same game script as #4778 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4781 | Jusuf Nurkić pra under 20.5 | 25.0 | 0.5464 (Medium) | pass | model 54%, market 52% | correlated | variance | same game script as #4778 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4782 | Collin Sexton pts under 13.5 | 16.0 | 0.5473 (Medium) | pass | model 54%, market 52% | correlated | variance | same game script as #4778 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4783 | Darryn Peterson ast under 4.0 | 5.0 | 0.5502 (Medium) | pass | model 57%, market 53% | correlated | variance | same game script as #4778 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4784 | Darius Acuff Jr. pts under 24.5 | 29.0 | 0.5431 (Medium) | pass | model 53%, market 52% | variance | variance | root leg of a 7-leg script loss: #4784, #4785, #4787, #4789, #4790, #4792, #4816; logged as a PASS: no money on it; reviewed for calibration |
| 4785 | Jonathan Kuminga pr over 21.5 | 13.0 | 0.5588 (Medium) | pass | model 56%, market 54% | correlated | correlated | same game script as #4784 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4787 | Terrence Shannon Jr. pr over 19.5 | 13.0 | 0.5442 (Medium) | pass | model 52%, market 53% | correlated | variance | same game script as #4784 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4789 | Keegan Murray pr under 17.5 | 24.0 | 0.5668 (Medium) | pass | model 60%, market 53% | correlated | variance | same game script as #4784 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4790 | Precious Achiuwa pr under 15.5 | 16.0 | 0.5691 (Medium) | lean | model 60%, market 53% | correlated | variance | same game script as #4784 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 4792 | Precious Achiuwa ra under 7.5 | 8.0 | 0.5577 (Medium) | pass | model 67%, market 56% | correlated | correlated | same game script as #4784 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4793 | Brandin Podziemski pra under 24.5 | 37.0 | 0.5425 (Medium) | pass | model 54%, market 51% | variance | variance | root leg of a 3-leg script loss: #4793, #4794, #4795; logged as a PASS: no money on it; reviewed for calibration |
| 4794 | Brandin Podziemski pts under 15.5 | 23.0 | 0.5417 (Medium) | pass | model 51%, market 52% | correlated | correlated | same game script as #4793 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4795 | DeMar DeRozan pra under 14.5 | 20.0 | 0.5644 (Medium) | pass | model 58%, market 53% | correlated | variance | same game script as #4793 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4802 | Kris Dunn pra over 10.5 | 7.0 | 0.4527 (Low) | pass | model 68%, market 50% (against) | model bias | role/lineup | root leg of a 3-leg script loss: #4802, #4807, #4815; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4803 | Tyrese Haliburton pra over 26.5 | 24.0 | 0.4104 (Low) | pass | model 43% (against), market 51% | variance | variance | we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4805 | Isaiah Joe ra under 6.0 | 13.0 | 0.4733 (Low) | pass | model 49% (against), market 48% (against) | correlated | variance | same game script as #4742 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4806 | Quentin Grimes pts under 14.5 | 24.0 | 0.5052 (Low) | pass | model 52%, market 48% (against) | correlated | variance | same game script as #4778 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4807 | Alperen Şengün tpm over 0.5 | 0.0 | 0.5084 (Low) | pass | model 54% | correlated | variance | same game script as #4802 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4809 | Giannis Antetokounmpo pr over 40.5 | 25.0 | 0.4651 (Low) | pass | model 34% (against), market 47% (against) | correlated | variance | same game script as #4750 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4811 | Oso Ighodaro pra over 11.5 | 9.0 | 0.4819 (Low) | pass | model 69%, market 53% | correlated | variance | same game script as #4772 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4812 | Dennis Schröder ra over 4.5 | 2.0 | 0.4488 (Low) | pass | model 65%, market 46% (against) | correlated | variance | same game script as #4738 (variance); own read: model bias; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4815 | Brandon Ingram pra under 29.5 | 30.0 | 0.5327 (Low) | pass | model 56%, market 49% (against) | correlated | variance | same game script as #4802 (model bias); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4816 | Jonathan Kuminga ast over 2.5 | 2.0 | 0.5323 (Low) | pass | model 64%, market 53% | correlated | role/lineup | same game script as #4784 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4821 | Landry Shamet pts under 11.5 | 15.0 | 0.501 (Low) | pass | model 65%, market 50% | correlated | role/lineup | same game script as #4738 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4822 | Ziaire Williams pts over 9.0 | 5.0 | 0.5007 (Low) | pass | model 63%, market 50% | correlated | variance | same game script as #4778 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4825 | Vasily Podkolzin nhl_points over 0.5 | 0.0 | 0.6168 (Low) | pass | model 47% (against), market 56% | variance | model bias | root leg of a 2-leg script loss: #4825, #4849; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4826 | Mason McTavish nhl_sog under 2.0 | 4.0 | 0.5941 (Medium) | pass | model 58%, market 57% | variance | variance | root leg of a 3-leg script loss: #4826, #4828, #4838; logged as a PASS: no money on it; reviewed for calibration |
| 4828 | Vincent Trocheck nhl_points over 0.5 | 0.0 | 0.6035 (Medium) | lean | model 50%, market 53% | correlated | model bias | same game script as #4826 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 4830 | Jagger Firkus nhl_sog under 1.5 | 3.0 | 0.5294 (Low) | pass | model 73%, market 45% (against) | model bias | variance | root leg of a 3-leg script loss: #4830, #4839, #4857; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4832 | Mitch Marner nhl_assists over 0.5 | 0.0 | 0.5046 (Low) | pass | model 43% (against), market 51% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4833 | Steven Stamkos nhl_pm under 0.5 | 1.0 | 0.5567 (Low) | pass | model 60% | variance | correlated | root leg of a 5-leg script loss: #4833, #4844, #4852, #4855, #4856; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4834 | Kent Johnson nhl_points over 0.5 | 0.0 | 0.5847 (Low) | pass | model 45% (against), market 52% | variance | model bias | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4835 | Simon Nemec nhl_toi over 19.75 | 19.32 | 0.4654 (Low) | pass | model 38% (against) | variance | variance | we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4837 | Viggo Bjorck nhl_sog under 1.5 | 2.0 | 0.5505 (Low) | pass | model 63%, market 50% | variance | variance | root leg of a 3-leg script loss: #4837, #4843, #4851; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4838 | MacKenzie Weegar nhl_pm under 0.5 | 2.0 | 0.5617 (Low) | pass | model 63% | correlated | correlated | same game script as #4826 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4839 | Tom Wilson nhl_points under 0.5 | 1.0 | 0.5123 (Low) | pass | model 61%, market 53% | correlated | correlated | same game script as #4830 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4840 | James Hagens nhl_sog over 1.5 | 1.0 | 0.5231 (Low) | pass | model 46% (against), market 54% | variance | variance | root leg of a 2-leg script loss: #4840, #4846; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4843 | Ryan Donato nhl_sog under 1.5 | 2.0 | 0.5523 (Low) | pass | model 58%, market 52% | correlated | variance | same game script as #4837 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4844 | Filip Forsberg nhl_toi over 19.25 | 18.98 | 0.5343 (Low) | pass | model 71% | correlated | correlated | same game script as #4833 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4846 | Scott Sabourin nhl_hits under 3.0 | 4.0 | 0.5851 (Low) | pass | model 65% | correlated | variance | same game script as #4840 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4848 | Ryan Poehling nhl_hits under 0.5 | 1.0 | 0.5745 (Low) | pass | model 60% | variance | variance | root leg of a 2-leg script loss: #4848, #4854; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4849 | Evan Bouchard nhl_sog under 2.5 | 4.0 | 0.5721 (Low) | pass | model 60%, market 54% | correlated | variance | same game script as #4825 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4851 | Mark Scheifele nhl_pm under 0.5 | 2.0 | 0.555 (Low) | pass | model 59% | correlated | correlated | same game script as #4837 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4852 | Roman Josi nhl_toi over 24.45 | 20.88 | 0.5456 (Low) | pass | model 75% | correlated | variance | same game script as #4833 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4854 | Nick Suzuki nhl_toi over 20.25 | 19.2 | 0.5265 (Low) | pass | model 67% | correlated | variance | same game script as #4848 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4855 | Filip Hronek nhl_toi over 27.0 | 25.07 | 0.5251 (Low) | pass | model 67% | correlated | correlated | same game script as #4833 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4856 | Filip Forsberg nhl_assists over 0.5 | 0.0 | 0.5214 (Low) | pass | model 51%, market 51% | correlated | variance | same game script as #4833 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4857 | Jacob Melanson nhl_hits over 5.5 | 4.0 | 0.5099 (Low) | pass | model 50% | correlated | variance | same game script as #4830 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #4728: 14 pts in 24 min vs 22.2 (3-6 from three); at projected minutes 13.0, still over: rate
- #4730: 34 min vs 21.3 projected (+12.7); 14 at projected minutes is 8.8, under 11.5 (L36: unders lose on minutes)
- #4731: same box as #4728 Jalen Smith: 9 reb + 1 ast = 10 in 24 min vs 22.2
- #4734: same box as #4730 Okoro: 9 pts in 34 min vs 21.3 (at projected minutes 5.6, under 7.0)
- #4735: 1-3 from three in 22 min vs 20.5: rate (published most-likely and model leg)
- #4738: 11 pts on 3-6 from three in 19 min, exactly as projected: rate
- #4742: 15 pts on 3-12 from three in 30 min vs 28.4: rate
- #4743: 12 pts in 23 min vs 19.4 (+3.6); at projected minutes 10.1, still over: rate
- #4744: 29 pts (5-9 from three) in 34 min vs 28.3; at projected minutes 29.1, still over 22.5: rate
- #4745: same box as #4744 Mikel Brown Jr. (29 pts in 34 min)
- #4746: same box as #4744 Mikel Brown Jr. (29 pts in 34 min)
- #4747: 9 pts + 3 reb in 31 min vs 26.4: rate despite more minutes
- #4749: same box as #4744 Mikel Brown Jr.: 5 ast in 34 min vs 28.3 (at projected minutes 4.2)
- #4750: 20 pts + 5 reb in 26 min vs 32.7 in a 50-point CLE loss: rate beat the shorter minutes
- #4752: same box as #4750 Harden (20 pts in 26 min)
- #4756: 3 reb in 29 min vs 25.6 with 5 fouls: rate
- #4760: 22 pts + 9 reb in 31 min vs 26.9 in a 34-point DAL win; at projected minutes 26.9, still over: rate
- #4763: 38 min vs 30.3 (+7.7); 37 at projected minutes is 29.5, under 30.5 (L36)
- #4765: 20-7-5 in 32 min vs 25.1; at projected minutes 25.1, still over 20.5: rate
- #4767: 17 min vs 29.5 projected (-12.5), 4 pts + 1 reb; at projected minutes 8.7, still under 17.5: rate
- #4768: same box as #4765 Jaquez (20 pts + 7 reb in 32 min)
- #4772: 10-12-2 in 25 min, as projected: rate
- #4773: 33 pts (5-6 from three) in 36 min vs 28.2; at projected minutes 25.9, still over: rate
- #4774: 20 pts in 34 min vs 26.3 (+7.7); at projected minutes 15.5, still over 14.5: rate, with minutes the L36 pattern (published most-likely leg)
- #4775: 28 min vs 20.6 (+7.4); 9 at projected minutes is 6.6, under 8.5 (L36)
- #4776: 10 pts in 29 min vs 27.2: rate
- #4778: same box as #4780 Reaves (34-3-7 in 35 min)
- #4779: same box as #4780 Reaves (34-3-7 in 35 min)
- #4780: 34 pts in 35 min vs 38.4 with Doncic out: usage, the reason the history list marked against (published history leg)
- #4781: 8-11-6 in 22 min vs 21.5: rate
- #4782: 16 pts in 20 min vs 19.4: rate
- #4783: 5 ast in 34 min vs 33.7: rate
- #4784: 29 pts in 41 min vs 35.5 (+5.5); at projected minutes 25.1, still over 24.5: rate
- #4785: same box as #4816 Kuminga: 9 pts + 4 reb in 28 min vs 35.1 (at projected minutes 16.3, still under 21.5)
- #4787: 24 min vs 31.0 (-7.0), 13 pts + 0 reb; at projected minutes 16.8, still under 19.5: rate
- #4789: 15-9 in 38 min vs 30.4 (+7.6); at projected minutes 19.2, still over 17.5: rate, minutes the L36 pattern
- #4790: 9 pts + 7 reb = 16 in 20 min vs 20.9: missed by 0.5 (published most-likely and model leg)
- #4792: same box as #4790 Achiuwa (7 reb + 1 ast = 8)
- #4793: 23-7-7 in 33 min vs 31.0 in a 25-point GS win: rate
- #4794: same box as #4793 Podziemski (23 pts)
- #4795: 15-2-3 in 23 min vs 19.4: rate
- #4802: 15 min vs 23.8 projected (-8.8), 0 pts + 3 reb + 4 ast; at projected minutes 11.1, over 10.5 (published history leg)
- #4803: 14-2-8 = 24 in 26 min vs 23.0; priced 41%, the blend favoured the under (published history leg)
- #4805: 5 reb + 8 ast in 31 min vs 32.0; priced 47%, matchup and usage were marked against (published history leg)
- #4806: 24 pts in 39 min vs 30.4 (+8.6); at projected minutes 18.7, still over (withdrawn, MORE-ONLY; never published)
- #4807: 0-2 from three in 33 min (21-10-11 otherwise): rate (published history leg)
- #4809: 21 pts + 4 reb in 27 min in a 50-point MIA win; priced 46.5%, every reason was against (published history leg)
- #4811: 3-4-2 in 19 min vs 23.6 with 4 fouls; at projected minutes 11.2, still under 11.5 (published history leg)
- #4812: 15 min vs 21.2 (-6.2), 2 ast; at projected minutes 2.8, still under 4.5 (published history leg)
- #4815: 18-4-8 = 30 in 35 min vs 30.4 (+4.6); missed by 0.5, at projected minutes 26.1 (published most-likely leg)
- #4816: 28 min vs 35.1 projected (-7.1, 3 fouls); 2 ast, at projected minutes 2.5, just over (published most-likely leg)
- #4821: 35 min vs 26.4 projected (+8.6) with Anunoby out; 15 pts, at projected minutes 11.3, under 11.5. The L28 minutes WARN was showing (published most-likely leg)
- #4822: 21 min vs 26.9 projected (-5.9), 5 pts; at projected minutes 6.4, still under 9.0. The L28 WARN (projected 25 vs 21 last 5) was right about the minutes (published most-likely leg)
- #4825: 0 points in 16:36 vs 20.2; priced 61.7% above both inputs (sim 46.6%, DK 56.0%): the learned points-over correction (L40; published model leg, reported at DK's price)
- #4826: 4 shots in 20:24 vs 15.1 projected (+5.3); at projected ice time 3.0, still over 2.0: rate, ice time the L36 pattern
- #4828: 0 points, 0 shots in 18:42 vs 20.2; priced 60.4% Medium above both inputs (sim 50.5%, DK 53.2%): L40 (published model leg, reported at DK's price)
- #4830: 3 shots and a goal in 15:12 vs 12.4; the simulation (73%) was far above Dabble (45%) and Dabble was right (published history leg)
- #4832: 0 assists in 19:42 with 6:06 on the power play (published history leg)
- #4833: NSH won by 4: Stamkos +1 with 3 assists in 13:06 (published history leg)
- #4834: 0 points in 13:54 vs 19.0; priced 58.5% above both inputs (sim 44.6%, DK 52.3%): L40 (published history leg, reported at DK's price)
- #4835: 19:19 vs a 19.75 line, priced 46.5% (published history leg)
- #4837: 2 shots in 18:06 vs 15.2 (+2.9); at projected ice time 1.7: rate
- #4838: UTA won by 2: Weegar +2 in 21:18 (published history leg)
- #4839: WSH won by 3: Wilson 1 assist in 15:18 (published history leg)
- #4840: 1 shot in 12:18 vs 12.6 (published history leg)
- #4843: 2 shots in 14:54 vs 15.8 (published history leg)
- #4844: same NSH 4-goal script as #4852: Forsberg 18:59 vs 20.2 (published history leg)
- #4846: 4 hits in 11:18 vs 9.2 with 7 PIM (published most-likely leg)
- #4848: 1 hit in 16:42 vs 14.5: missed by one again, as on Dec 8 (published most-likely leg)
- #4849: 4 shots in 24:12, exactly as projected (published most-likely leg)
- #4851: WPG won by 3: Scheifele +2 with a goal (published most-likely leg)
- #4852: NSH won 4-goal game: Josi 20:53 vs 26.3 projected; score effects cut top-pair minutes (published most-likely leg)
- #4854: 19:12 vs a 20.25 line in a one-goal MTL loss (published most-likely leg)
- #4855: same NSH @ VAN 4-goal script as #4852: Hronek 25:04 vs 28.1 (published most-likely leg)
- #4856: 0 assists in 19:00 although NSH scored by 4 (published most-likely leg)
- #4857: 4 hits in 14:06 vs 9.6 projected: more ice time, fewer hits (published most-likely leg)

Detail from the feeds:
- #4825 Vasily Podkolzin: error=HTTPError
- #4826 Mason McTavish: error=HTTPError
- #4828 Vincent Trocheck: error=HTTPError
- #4830 Jagger Firkus: error=HTTPError
- #4832 Mitch Marner: error=HTTPError
- #4833 Steven Stamkos: error=HTTPError
- #4834 Kent Johnson: error=HTTPError
- #4835 Simon Nemec: error=HTTPError
- #4837 Viggo Bjorck: error=HTTPError
- #4838 MacKenzie Weegar: error=HTTPError
- #4839 Tom Wilson: error=HTTPError
- #4840 James Hagens: error=HTTPError
- #4843 Ryan Donato: error=HTTPError
- #4844 Filip Forsberg: error=HTTPError
- #4846 Scott Sabourin: error=HTTPError
- #4848 Ryan Poehling: error=HTTPError
- #4849 Evan Bouchard: error=HTTPError
- #4851 Mark Scheifele: error=HTTPError
- #4852 Roman Josi: error=HTTPError
- #4854 Nick Suzuki: error=HTTPError
- #4855 Filip Hronek: error=HTTPError
- #4856 Filip Forsberg: error=HTTPError
- #4857 Jacob Melanson: error=HTTPError

## 2026-12-09: 16 losses from 9 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 4684 | Cole Perfetti nhl_sog under 2.5 | 4.0 | 0.531 (Low) | pass | model 55% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4687 | Matt Boldy nhl_sog under 3.5 | 6.0 | 0.5322 (Low) | pass | model 56% | variance | variance | root leg of a 2-leg script loss: #4687, #4706; logged as a PASS: no money on it; reviewed for calibration |
| 4689 | Matthew Tkachuk nhl_sog under 2.5 | 4.0 | 0.5623 (Low) | pass | model 57%, market 53% | variance | variance | root leg of a 2-leg script loss: #4689, #4713; logged as a PASS: no money on it; reviewed for calibration |
| 4690 | Macklin Celebrini nhl_sog over 3.0 | 2.0 | 0.5901 (Medium) | lean | model 62%, market 58% | variance | variance | root leg of a 4-leg script loss: #4690, #4691, #4694, #4699 |
| 4691 | Brandt Clarke nhl_points over 0.5 | 0.0 | 0.5984 (Low) | pass | model 48% (against), market 53% | correlated | model bias | same game script as #4690 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4693 | Alex Tuch nhl_sog under 2.5 | 6.0 | 0.5256 (Low) | pass | model 52% | variance | variance | root leg of a 2-leg script loss: #4693, #4712; logged as a PASS: no money on it; reviewed for calibration |
| 4694 | Kevin Fiala nhl_pm under 0.5 | 1.0 | 0.5632 (Low) | pass | model 63% | correlated | correlated | same game script as #4690 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4695 | Nils Lundkvist nhl_pm under 0.5 | 1.0 | 0.5636 (Low) | pass | model 64% | variance | correlated | root leg of a 2-leg script loss: #4695, #4696; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4696 | Wyatt Johnston nhl_toi over 19.0 | 17.15 | 0.4968 (Low) | pass | model 53% | correlated | variance | same game script as #4695 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4699 | Mats Zuccarello nhl_points under 0.5 | 1.0 | 0.4688 (Low) | pass | model 52%, market 50% (against) | correlated | correlated | same game script as #4690 (variance); own read: model bias; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4706 | Joel Eriksson Ek nhl_sog over 2.5 | 2.0 | 0.5155 (Low) | pass | model 57% | correlated | variance | same game script as #4687 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4707 | Cutter Gauthier nhl_sog over 3.5 | 3.0 | 0.5057 (Low) | pass | model 53% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4709 | Steven Stamkos nhl_sog under 2.5 | 5.0 | 0.5278 (Low) | pass | model 53% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4710 | Jake Guentzel nhl_sog under 2.5 | 7.0 | 0.5232 (Low) | pass | model 51% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4712 | Ryan Leonard nhl_sog over 2.5 | 1.0 | 0.5036 (Low) | pass | model 52% | correlated | variance | same game script as #4693 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4713 | Sam Reinhart nhl_sog over 2.5 | 2.0 | 0.5052 (Low) | pass | model 52% | correlated | variance | same game script as #4689 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #4684: 4 shots in 17:30 vs 17.0 projected: rate (withdrawn Dec 10, line turned MORE-ONLY; never published)
- #4687: 6 shots in 18:36 vs 20.2: rate (withdrawn Dec 10, MORE-ONLY; never published)
- #4689: 4 shots in 16:24 vs 17.6 projected: rate (published most-likely leg)
- #4690: 17:25 vs 21.8 projected (-4.4, two minors, 4 PIM), 2 shots in a 6-3 SJ loss; at projected ice time 2.5, still under 3.0 (published model and most-likely leg; DraftKings and the simulation agreed on the over)
- #4691: 0 points, 1 shot in 22:53 while LA scored 6; priced 59.8% above both inputs (sim 47.9%, DK 53.2%): the learned points-over correction (L40; reported at DraftKings' price, published model leg)
- #4693: 6 shots in 17:36 vs 18.9 with 3:33 on the power play: rate
- #4694: LA won 6-3: +1 in 14:06; a plus/minus under on the winning side loses with the score (published most-likely and history leg)
- #4695: DAL shut out TOR 3-0: Lundkvist scored, +1 in 17:47 (published history leg)
- #4696: 17:09 vs 19.1 projected in a 3-0 DAL win, with a 2-minute minor; priced 49.7% (published most-likely and history leg)
- #4699: LA won 6-3: 1 assist in 14:07; priced 46.9%, the blend favoured the over (published history leg)
- #4706: 2 shots in 17:18 vs 19.0: rate
- #4707: 3 shots (a goal) in 19:36 vs 18.1: rate, missed by one
- #4709: 5 shots in 13:06 vs 17.9 projected: rate despite fewer minutes (withdrawn Dec 10, MORE-ONLY; never published)
- #4710: 7 shots in 21:30 vs 20.9 with 5:13 on the power play: rate
- #4712: 1 shot in 16:18 with 5 PIM: rate
- #4713: 2 shots in 20:48 vs 19.9: rate

Detail from the feeds:
- #4684 Cole Perfetti: error=HTTPError
- #4687 Matt Boldy: error=HTTPError
- #4689 Matthew Tkachuk: error=HTTPError
- #4690 Macklin Celebrini: error=HTTPError
- #4691 Brandt Clarke: error=HTTPError
- #4693 Alex Tuch: error=HTTPError
- #4694 Kevin Fiala: error=HTTPError
- #4695 Nils Lundkvist: error=HTTPError
- #4696 Wyatt Johnston: error=HTTPError
- #4699 Mats Zuccarello: error=HTTPError
- #4706 Joel Eriksson Ek: error=HTTPError
- #4707 Cutter Gauthier: error=HTTPError
- #4709 Steven Stamkos: error=HTTPError
- #4710 Jake Guentzel: error=HTTPError
- #4712 Ryan Leonard: error=HTTPError
- #4713 Sam Reinhart: error=HTTPError

## 2026-12-08: 30 losses from 9 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 4616 | Victor Wembanyama pts under 30.5 | 35.0 | 0.5558 (Medium) | pass | model 58%, market 52% | variance | variance | root leg of a 9-leg script loss: #4616, #4630, #4631, #4633, #4634, #4637, #4638, #4640, #4643; logged as a PASS: no money on it; reviewed for calibration |
| 4617 | Derrick White pra under 21.5 | 22.0 | 0.5692 (Medium) | pass | model 59%, market 53% | variance | variance | root leg of a 8-leg script loss: #4617, #4621, #4622, #4627, #4628, #4642, #4645, #4646; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4621 | Aaron Wiggins pts under 14.5 | 16.0 | 0.5421 (Medium) | pass | model 55%, market 51% | correlated | variance | same game script as #4617 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4622 | Derrick White pts under 12.5 | 16.0 | 0.548 (Medium) | pass | model 56%, market 52% | correlated | correlated | same game script as #4617 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4627 | Payton Pritchard ast under 4.5 | 5.0 | 0.5535 (Medium) | pass | model 59%, market 53% | correlated | role/lineup | same game script as #4617 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4628 | Zuby Ejiofor ra over 4.5 | 1.0 | 0.5469 (Medium) | pass | model 70%, market 55% | correlated | variance | same game script as #4617 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4630 | De'Aaron Fox pra under 23.5 | 24.0 | 0.5593 (Medium) | pass | model 56%, market 53% | correlated | variance | same game script as #4616 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4631 | Cam Spencer pr under 19.5 | 21.0 | 0.5419 (Medium) | pass | model 57%, market 50% (against) | correlated | role/lineup | same game script as #4616 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4633 | Stephon Castle pts under 16.5 | 20.0 | 0.5505 (Medium) | pass | model 54%, market 52% | correlated | variance | same game script as #4616 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4634 | Devin Vassell pr under 15.0 | 19.0 | 0.5472 (Medium) | pass | model 56%, market 51% | correlated | variance | same game script as #4616 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4637 | Devin Vassell pts under 11.5 | 16.0 | 0.5662 (Medium) | pass | model 57%, market 54% | correlated | correlated | same game script as #4616 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4638 | Cam Spencer ra under 10.5 | 12.0 | 0.5968 (Medium) | pass | model 50% (against), market 63% | correlated | correlated | same game script as #4616 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4640 | Stephon Castle reb over 5.0 | 4.0 | 0.6154 (Medium) | lean | model 59%, market 62% | correlated | variance | same game script as #4616 (variance); own read: variance |
| 4642 | Sam Hauser pa over 6.5 | 4.0 | 0.4925 (Low) | pass | model 58% | correlated | variance | same game script as #4617 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4643 | Keldon Johnson ra over 5.5 | 3.0 | 0.5119 (Low) | pass | model 61%, market 53% | correlated | variance | same game script as #4616 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4645 | Payton Pritchard pa under 18.5 | 25.0 | 0.4874 (Low) | pass | model 53%, market 52% | correlated | correlated | same game script as #4617 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4646 | Jayson Tatum pra under 41.5 | 46.0 | 0.5146 (Low) | pass | model 60%, market 52% | correlated | variance | same game script as #4617 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4650 | Morgan Geekie nhl_points over 0.5 | 0.0 | 0.6076 (Medium) | lean | model 50% (against), market 52% | variance | model bias | root leg of a 2-leg script loss: #4650, #4673; closest possible loss (missed by the minimum) |
| 4651 | Taylor Hall nhl_points over 0.5 | 0.0 | 0.5941 (Medium) | pass | model 54%, market 49% (against) | model bias | model bias | root leg of a 4-leg script loss: #4651, #4652, #4663, #4677; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4652 | Logan Stankoven nhl_points over 0.5 | 0.0 | 0.6069 (Medium) | lean | model 53%, market 51% | correlated | model bias | same game script as #4651 (model bias); own read: variance; closest possible loss (missed by the minimum) |
| 4653 | Travis Konecny nhl_points over 0.5 | 0.0 | 0.5841 (Medium) | pass | model 45% (against), market 50% | variance | model bias | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4656 | Kaapo Kakko nhl_points over 0.5 | 0.0 | 0.591 (Medium) | pass | model 49% (against), market 50% | variance | model bias | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4660 | Evan Bouchard nhl_assists over 0.5 | 0.0 | 0.5151 (Low) | pass | model 41% (against), market 51% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4663 | Adam Fox nhl_points over 0.5 | 0.0 | 0.6034 (Low) | pass | model 47% (against), market 52% | correlated | correlated | same game script as #4651 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4664 | Jackson LaCombe nhl_points over 0.5 | 0.0 | 0.5971 (Low) | pass | model 40% (against), market 53% | variance | model bias | root leg of a 2-leg script loss: #4664, #4669; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4667 | Nick Suzuki nhl_assists under 0.5 | 2.0 | 0.4145 (Low) | pass | model 58%, market 49% (against) | model bias | variance | root leg of a 2-leg script loss: #4667, #4674; we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4669 | Ryan Poehling nhl_hits under 0.5 | 1.0 | 0.5873 (Low) | pass | model 58% | correlated | variance | same game script as #4664 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4673 | David Pastrnak nhl_assists over 0.5 | 0.0 | 0.5336 (Low) | pass | model 40% (against), market 54% | correlated | variance | same game script as #4650 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4674 | Trevor Connelly nhl_hits under 0.5 | 2.0 | 0.5917 (Low) | pass | model 60% | correlated | variance | same game script as #4667 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4677 | Sebastian Aho nhl_pm under 0.5 | 2.0 | 0.5419 (Low) | pass | model 56% | correlated | correlated | same game script as #4651 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #4616: 35 min vs 31.9 (+3.1), 35 pts on 11-24 shooting: rate
- #4617: 32 min vs 28.0 (+4.0), 16-1-5 = 22 on 21.5: missed by half
- #4621: 34 min vs 29.7 (+4.3), 16 pts on 6-18 with 4-12 from three: rate
- #4622: same box as #4617 White pra under: 16 pts
- #4627: 33 min vs 27.6 projected (+5.4), 5 ast on 4.5: at projected minutes 4.2 (L36)
- #4628: 11 min vs 20.3 projected (-9.3), 1 reb + 0 ast: at projected minutes 1.8, still under 4.5; rate
- #4630: 32 min vs 29.4, 13-4-7 = 24 on 23.5 in a 27-point SA win: missed by half
- #4631: 37 min vs 28.6 projected (+8.4), 15 pts + 6 reb = 21: at projected minutes 16.2, under 19.5 (L36)
- #4633: 32 min on projection, 20 pts on 4-12 shooting (10 free throws implied): rate
- #4634: 35 min vs 29.3 (+5.7) but 19 is 15.9 at projected minutes, still over 15: rate and minutes together
- #4637: same box as #4634 Vassell pr under: 16 pts
- #4638: same box as #4631 Spencer pr under: 37 min vs 28.6 projected
- #4640: 32 min on projection, 4 rebounds on 5.0 (published model leg; DraftKings and the simulation agreed on the over)
- #4642: 13 min vs 19.2 (-6.2), 3 pts + 1 ast: at projected minutes 5.9, still under 6.5 (published history leg)
- #4643: 16 min vs 20.5 (-4.5), 2 reb + 1 ast = 3: rate (published history leg)
- #4645: same box as #4627 Pritchard ast under: 20 pts + 5 ast in 33 min vs 27.6 (published history leg)
- #4646: 37 min vs 33.4 (+3.6), 33-10-3 = 46 on 7-11 from three: rate (published history leg)
- #4650: 0 points in 18:23 (BOS lost 7-3); priced 60.8% Medium above both inputs (sim 49.5%, DK 52.3%): the learned points-over correction, whose above-both legs are 42-42 (50.0% vs 57.6% predicted) (published model leg)
- #4651: 0 points in 18:14 in a 6-0 CAR win; priced 59.4% above both inputs (sim 54.3%, DK 49.3%): learned points-over correction (above-both legs 50.0% vs 57.6%)
- #4652: 7 shots, 0 points in a 6-0 CAR win; priced 60.7% Medium above both inputs (sim 53.0%, DK 51.3%): learned points-over correction (published model leg)
- #4653: 0 points in 18:44 (PHI lost 4-3); priced 58.4% above both inputs (sim 45.1%, DK 50.3%): learned points-over correction
- #4656: 0 shots, 0 points in 19:09 (SEA lost 5-4); priced 59.1% above both inputs (sim 48.6%, DK 50.3%): learned points-over correction
- #4660: 0 assists in 21:47 in a 5-1 EDM win; priced 51.5% with the simulation at 41% (published history leg)
- #4663: NYR shut out 6-0: 0 shots, 0 points in 20:47; also priced 60.3% above both inputs by the points-over correction (published history leg)
- #4664: 0 shots, 0 points in 17:21 (ANA lost 6-1); priced 59.7% above both inputs (sim 40.3%, DK 53.2%): learned points-over correction (published history leg)
- #4667: 2 assists in 20:31 (5:20 power play); priced 41.4%, the blend favoured the over (published history leg)
- #4669: 1 hit in 16:44 vs 13.4 projected (+3.3): missed by one (published history leg)
- #4673: 0 assists in 20:13 with 6:12 on the power play (BOS lost 7-3) (published history leg)
- #4674: 2 hits in 14:16 vs 13.2 projected: rate (published most-likely leg)
- #4677: CAR won 6-0: Aho +2 with a goal and 2 assists (published most-likely leg)

Detail from the feeds:
- #4650 Morgan Geekie: error=HTTPError
- #4651 Taylor Hall: error=HTTPError
- #4652 Logan Stankoven: error=HTTPError
- #4653 Travis Konecny: error=HTTPError
- #4656 Kaapo Kakko: error=HTTPError
- #4660 Evan Bouchard: error=HTTPError
- #4663 Adam Fox: error=HTTPError
- #4664 Jackson LaCombe: error=HTTPError
- #4667 Nick Suzuki: error=HTTPError
- #4669 Ryan Poehling: error=HTTPError
- #4673 David Pastrnak: error=HTTPError
- #4674 Trevor Connelly: error=HTTPError
- #4677 Sebastian Aho: error=HTTPError

## 2026-12-07: 25 losses from 9 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 4549 | Aaron Nesmith pra under 19.5 | 23.0 | 0.5731 (Medium) | pass | model 59%, market 54% | variance | variance | root leg of a 6-leg script loss: #4549, #4550, #4551, #4552, #4554, #4590; logged as a PASS: no money on it; reviewed for calibration |
| 4550 | Aaron Nesmith pr under 17.0 | 19.0 | 0.5671 (Medium) | pass | model 59%, market 52% | correlated | correlated | same game script as #4549 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4551 | Kelly Oubre Jr. pr under 16.5 | 21.0 | 0.5624 (Medium) | pass | model 59%, market 52% | correlated | role/lineup | same game script as #4549 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4552 | Kelly Oubre Jr. pts under 12.5 | 16.0 | 0.5583 (Medium) | pass | model 56%, market 53% | correlated | correlated | same game script as #4549 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4554 | T.J. McConnell ast under 5.5 | 6.0 | 0.5542 (Medium) | pass | model 75%, market 55% | correlated | variance | same game script as #4549 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4556 | Immanuel Quickley pr over 20.5 | 12.0 | 0.5418 (Medium) | pass | model 54%, market 52% | variance | variance | root leg of a 6-leg script loss: #4556, #4557, #4558, #4560, #4561, #4577; logged as a PASS: no money on it; reviewed for calibration |
| 4557 | Naz Reid pts under 16.5 | 24.0 | 0.5479 (Medium) | pass | model 55%, market 52% | correlated | variance | same game script as #4556 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4558 | Collin Murray-Boyles pr over 13.5 | 10.0 | 0.5419 (Medium) | pass | model 52%, market 52% | correlated | role/lineup | same game script as #4556 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4560 | Immanuel Quickley ast under 6.5 | 10.0 | 0.5433 (Medium) | pass | model 50% (against), market 53% | correlated | correlated | same game script as #4556 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4561 | Ryan Kalkbrenner reb over 3.5 | 2.0 | 0.5575 (Medium) | lean | model 59%, market 55% | correlated | variance | same game script as #4556 (variance); own read: variance |
| 4562 | Zion Williamson pra under 30.5 | 41.0 | 0.5474 (Medium) | pass | model 57%, market 52% | variance | variance | root leg of a 6-leg script loss: #4562, #4564, #4566, #4569, #4584, #4585; logged as a PASS: no money on it; reviewed for calibration |
| 4564 | Zion Williamson pr under 26.5 | 38.0 | 0.5415 (Medium) | pass | model 56%, market 50% (against) | correlated | correlated | same game script as #4562 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4566 | Zion Williamson pts under 21.0 | 29.0 | 0.5423 (Medium) | pass | model 54%, market 51% | correlated | correlated | same game script as #4562 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4569 | Yves Missi pr over 11.5 | 7.0 | 0.5449 (Medium) | pass | model 53%, market 52% | correlated | variance | same game script as #4562 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4577 | Grant Williams pra over 11.5 | 5.0 | 0.4154 (Low) | pass | model 54%, market 50% (against) | correlated | variance | same game script as #4556 (variance); own read: variance; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4583 | Danny Wolf ast under 2.5 | 4.0 | 0.5349 (Low) | pass | model 59% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4584 | Derik Queen pra over 17.5 | 13.0 | 0.4168 (Low) | pass | model 51%, market 51% | correlated | variance | same game script as #4562 (variance); own read: variance; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4585 | Charles Bassey pr under 18.5 | 25.0 | 0.5024 (Low) | pass | model 41% (against), market 50% | correlated | variance | same game script as #4562 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4590 | Ivica Zubac pa under 14.5 | 20.0 | 0.5122 (Low) | pass | model 67%, market 51% | correlated | variance | same game script as #4549 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4593 | Matthew Tkachuk nhl_sog under 2.5 | 3.0 | 0.5258 (Low) | pass | model 56% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4599 | Sebastian Aho nhl_sog under 2.5 | 3.0 | 0.5096 (Low) | pass | model 48% (against) | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4600 | Dylan Larkin nhl_sog under 2.5 | 6.0 | 0.5207 (Low) | pass | model 54% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4604 | Marco Rossi nhl_points under 0.5 | 2.0 | 0.4265 (Low) | pass | model 56%, market 44% (against) | model bias | variance | root leg of a 2-leg script loss: #4604, #4607; we priced this side at 43%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4607 | Filip Hronek nhl_sog under 1.5 | 2.0 | 0.5321 (Low) | pass | model 55%, market 51% | correlated | variance | same game script as #4604 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4613 | Roman Josi nhl_sog under 2.5 | 4.0 | 0.4993 (Low) | pass | model 43% (against) | variance | variance | we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #4549: 30 min vs 26.9 (+3.1), 17-2-4 = 23 on 6-9 shooting in a 28-point IND win: rate
- #4550: same box as #4549 Nesmith pra under: 17 pts + 2 reb = 19
- #4551: 32 min vs 23.3 projected (+8.7), 16 pts + 5 reb = 21: at projected minutes 15.3, under 16.5 (L36)
- #4552: same box as #4551 Oubre pr under: 16 pts on 4-8 from three in 32 min
- #4554: 17 min vs 13.8 (+3.2), 6 assists on 5.5: missed by half
- #4556: 32 min on projection, 8 pts on 3-13 shooting with 10 assists: scoring rate, not minutes
- #4557: 40 min vs 30.1 (+9.9) but 24 pts is 18.1 at projected minutes, still over 16.5: rate and minutes together
- #4558: 14 min vs 22.8 projected (-8.8), 6 pts + 4 reb = 10: at projected minutes 16.3, over 13.5 (minutes cut on an over)
- #4560: same box as #4556 Quickley pr over: he passed instead of scoring (10 ast, 8 pts) on projected minutes
- #4561: 11 min vs 16.5 projected (-5.5), 2 reb: at projected minutes 3.0, still under 3.5; published model and history leg
- #4562: 32 min vs 30.9, 29-9-3 = 41 on 10-17 shooting: rate on target minutes
- #4564: same box as #4562 Zion pra under: 29 pts + 9 reb = 38
- #4566: same box as #4562 Zion pra under: 29 pts
- #4569: 13 min vs 19.9 (-6.9), 2 pts + 5 reb = 7: at projected minutes 10.7, still under 11.5
- #4577: 19 min vs 21.5, 0 pts on 0-5 shooting: priced 41.5%, the blend favoured the under (published history leg)
- #4583: 26 min on projection, 4 assists in a 22-10-4 game in a 27-point BKN win: rate (published history leg)
- #4584: 15 min vs 19.6 (-4.6, under the 5-min bar), 7-4-2 = 13: priced 41.7%, the blend favoured the under (published history leg)
- #4585: 18 min vs 22.9 projected (fewer minutes) but 14 pts + 11 reb = 25: rate (published history leg)
- #4590: 24 min vs 23.5 projected, 16 pts on 5-5 shooting and 6-6 free throws plus 4 ast: rate; the L28 minutes WARN did not decide it (published most-likely leg)
- #4593: 3 shots in 16:26 vs 17.9 projected (1 goal, 2 assists in a 7-3 FLA win): missed by one
- #4599: 3 shots in 16:24 vs 21.1 projected (less ice, 6:29 on the power play) in a 6-0 CAR win: rate
- #4600: 6 shots in 17:55 vs 17.0 projected (5:22 power play): rate
- #4604: 25:22 vs 20.4 projected (+5.0, with 5:05 on the power play), 2 assists; priced 42.6% with the model on the over, which won (published history leg)
- #4607: 27:08 vs 28.5 projected, 2 shots including a goal: missed by one (published history leg)
- #4613: 4 shots in 26:47 vs 25.5 projected: rate

Detail from the feeds:
- #4593 Matthew Tkachuk: error=HTTPError
- #4599 Sebastian Aho: error=HTTPError
- #4600 Dylan Larkin: error=HTTPError
- #4604 Marco Rossi: error=HTTPError
- #4607 Filip Hronek: error=HTTPError
- #4613 Roman Josi: error=HTTPError

## 2026-12-06: 51 losses from 11 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 4453 | Brayden Burries pts over 10.5 | 7.0 | 0.5419 (Medium) | pass | model 55%, market 57% | variance | variance | root leg of a 5-leg script loss: #4453, #4454, #4455, #4497, #4511; logged as a PASS: no money on it; reviewed for calibration |
| 4454 | Ousmane Dieng ra under 5.5 | 12.0 | 0.5602 (Medium) | lean | model 70%, market 56% | correlated | role/lineup | same game script as #4453 (variance); own read: variance |
| 4455 | Keyonte George tpm over 2.5 | 1.0 | 0.5411 (Medium) | pass | model 65%, market 54% | correlated | variance | same game script as #4453 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4456 | AJ Dybantsa pr under 24.5 | 30.0 | 0.5581 (Medium) | pass | model 58%, market 52% | variance | variance | root leg of a 3-leg script loss: #4456, #4457, #4459; logged as a PASS: no money on it; reviewed for calibration |
| 4457 | Josh Hart pr under 17.5 | 23.0 | 0.5517 (Medium) | pass | model 54%, market 52% | correlated | variance | same game script as #4456 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4459 | Josh Hart pts under 9.5 | 15.0 | 0.5549 (Medium) | pass | model 50%, market 53% | correlated | correlated | same game script as #4456 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4460 | Donovan Mitchell pr under 29.5 | 36.0 | 0.5468 (Medium) | pass | model 56%, market 51% | variance | variance | root leg of a 12-leg script loss: #4460, #4461, #4464, #4465, #4466, #4467, #4468, #4469, #4471, #4472, #4499, #4502; logged as a PASS: no money on it; reviewed for calibration |
| 4461 | Donovan Mitchell pts under 25.5 | 31.0 | 0.5638 (Medium) | pass | model 58%, market 52% | correlated | correlated | same game script as #4460 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4464 | Wendell Carter Jr. pr under 19.5 | 20.0 | 0.5436 (Medium) | pass | model 56%, market 50% | correlated | variance | same game script as #4460 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4465 | Peyton Watson pra under 18.5 | 22.0 | 0.5413 (Medium) | pass | model 55%, market 51% | correlated | role/lineup | same game script as #4460 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4466 | Anthony Black pr under 15.5 | 16.0 | 0.5418 (Medium) | pass | model 50%, market 52% | correlated | variance | same game script as #4460 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4467 | Goga Bitadze pra under 13.5 | 18.0 | 0.5569 (Medium) | pass | model 52%, market 54% | correlated | role/lineup | same game script as #4460 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4468 | Peyton Watson pts under 11.5 | 18.0 | 0.5545 (Medium) | pass | model 54%, market 52% | correlated | correlated | same game script as #4460 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4469 | Wendell Carter Jr. pts under 11.5 | 13.0 | 0.5509 (Medium) | pass | model 56%, market 51% | correlated | correlated | same game script as #4460 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4471 | Franz Wagner ast under 6.5 | 7.0 | 0.5441 (Medium) | pass | model 52%, market 53% | correlated | role/lineup | same game script as #4460 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4472 | Goga Bitadze pts under 6.5 | 8.0 | 0.5575 (Medium) | pass | model 58%, market 52% | correlated | correlated | same game script as #4460 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4476 | Austin Reaves pr under 25.5 | 31.0 | 0.5476 (Medium) | pass | model 55%, market 51% | variance | variance | root leg of a 7-leg script loss: #4476, #4477, #4479, #4481, #4483, #4484, #4485; logged as a PASS: no money on it; reviewed for calibration |
| 4477 | Jared McCain pra under 18.5 | 27.0 | 0.5497 (Medium) | pass | model 55%, market 52% | correlated | variance | same game script as #4476 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4479 | Kenrich Williams pra under 14.5 | 16.0 | 0.5446 (Medium) | pass | model 54%, market 52% | correlated | role/lineup | same game script as #4476 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4481 | Kenrich Williams pr under 12.5 | 15.0 | 0.5416 (Medium) | pass | model 52%, market 51% | correlated | correlated | same game script as #4476 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4483 | Kenrich Williams pts under 8.5 | 9.0 | 0.5589 (Medium) | pass | model 55%, market 53% | correlated | correlated | same game script as #4476 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4484 | Bennett Stirtz pts under 8.5 | 12.0 | 0.5508 (Medium) | pass | model 57%, market 51% | correlated | variance | same game script as #4476 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4485 | Jake LaRavia pts under 6.5 | 11.0 | 0.5565 (Medium) | pass | model 54%, market 52% | correlated | variance | same game script as #4476 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4486 | Jonathan Kuminga pts under 16.5 | 21.0 | 0.549 (Medium) | pass | model 57%, market 51% | variance | variance | root leg of a 4-leg script loss: #4486, #4487, #4495, #4498; logged as a PASS: no money on it; reviewed for calibration |
| 4487 | Derrick Jones Jr. pra under 14.5 | 15.0 | 0.5466 (Medium) | pass | model 49% (against), market 53% | correlated | variance | same game script as #4486 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4489 | Keegan Murray pr under 17.5 | 23.0 | 0.5631 (Medium) | lean | model 60%, market 52% | variance | variance | root leg of a 6-leg script loss: #4489, #4491, #4492, #4493, #4500, #4506 |
| 4491 | De'Andre Hunter pts under 15.5 | 26.0 | 0.563 (Medium) | pass | model 53%, market 54% | correlated | variance | same game script as #4489 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4492 | Keegan Murray pts under 12.5 | 17.0 | 0.5447 (Medium) | pass | model 56%, market 50% | correlated | correlated | same game script as #4489 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4493 | Precious Achiuwa pts under 7.5 | 9.0 | 0.5426 (Medium) | pass | model 50% (against), market 52% | correlated | role/lineup | same game script as #4489 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4495 | Brandon Ingram pr under 24.5 | 39.0 | 0.5 (Low) | pass | model 62%, market 50% (against) | correlated | variance | same game script as #4486 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4497 | Brice Sensabaugh pra under 22.5 | 23.0 | 0.5323 (Low) | pass | model 51%, market 51% | correlated | role/lineup | same game script as #4453 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4498 | Keaton Wagler pra over 13.5 | 11.0 | 0.4346 (Low) | pass | model 60%, market 50% | correlated | variance | same game script as #4486 (variance); own read: variance; we priced this side at 43%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4499 | Jalen Suggs pts under 11.5 | 13.0 | 0.5167 (Low) | pass | model 61%, market 52% | correlated | variance | same game script as #4460 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4500 | Domantas Sabonis pra over 30.5 | 25.0 | 0.3975 (Low) | pass | model 39% (against), market 51% | correlated | variance | same game script as #4489 (variance); own read: variance; we priced this side at 40%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4502 | Anthony Black pra over 19.5 | 19.0 | 0.4046 (Low) | pass | model 52%, market 48% (against) | correlated | variance | same game script as #4460 (variance); own read: model bias; we priced this side at 40%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4506 | DeMar DeRozan pra under 15.5 | 26.0 | 0.5 (Low) | pass | model 72%, market 50% (against) | correlated | role/lineup | same game script as #4489 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4511 | Ace Bailey reb over 5.5 | 5.0 | 0.5071 (Low) | pass | model 52%, market 51% | correlated | variance | same game script as #4453 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4515 | Evan Bouchard nhl_pm over 0.5 | 0.0 | 0.5812 (Low) | pass | model 41% (against) | variance | variance | root leg of a 5-leg script loss: #4515, #4521, #4525, #4536, #4541; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4518 | Shane Pinto nhl_sog under 2.0 | 4.0 | 0.5858 (Medium) | pass | model 58%, market 57% | variance | variance | root leg of a 5-leg script loss: #4518, #4528, #4529, #4535, #4542; logged as a PASS: no money on it; reviewed for calibration |
| 4521 | Mattias Ekholm nhl_pm over 0.5 | 0.0 | 0.5767 (Low) | pass | model 39% (against) | correlated | correlated | same game script as #4515 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4522 | Gabriel Vilardi nhl_sog over 1.5 | 1.0 | 0.5157 (Low) | pass | model 54%, market 51% | variance | variance | root leg of a 2-leg script loss: #4522, #4523; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4523 | Jackson LaCombe nhl_assists over 0.5 | 0.0 | 0.5306 (Low) | pass | model 45% (against), market 53% | correlated | variance | same game script as #4522 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4525 | Ryan Donato nhl_sog under 1.5 | 2.0 | 0.5314 (Low) | pass | model 62%, market 49% (against) | correlated | variance | same game script as #4515 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4526 | Kaapo Kakko nhl_sog under 1.5 | 2.0 | 0.5397 (Low) | pass | model 59%, market 51% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4528 | Arber Xhekaj nhl_hits under 3.5 | 4.0 | 0.5268 (Low) | pass | model 37% (against) | correlated | variance | same game script as #4518 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4529 | Noah Dobson nhl_sog over 1.5 | 1.0 | 0.5267 (Low) | pass | model 57%, market 52% | correlated | variance | same game script as #4518 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4532 | Mason McTavish nhl_points under 0.5 | 1.0 | 0.4826 (Low) | pass | model 62%, market 49% (against) | model bias | variance | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4535 | Lane Hutson nhl_toi under 26.25 | 27.5 | 0.5634 (Low) | pass | model 72% | correlated | variance | same game script as #4518 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4536 | Vasily Podkolzin nhl_hits over 2.5 | 0.0 | 0.5577 (Low) | pass | model 69% | correlated | variance | same game script as #4515 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4541 | Ian Cole nhl_hits over 0.5 | 0.0 | 0.5448 (Low) | pass | model 63% | correlated | variance | same game script as #4515 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4542 | Fabian Zetterlund nhl_sog over 1.5 | 0.0 | 0.5223 (Low) | pass | model 55%, market 52% | correlated | variance | same game script as #4518 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #4453: 22 min vs 23.8 projected, 7 pts on 3-13 shooting: rate, not minutes
- #4454: 26 min vs 13.5 projected (+12.5), 6 reb + 6 ast: the L28 minutes WARN (13 vs 21 last 5) was right; minutes above projection on an under (L36)
- #4455: 36 min vs 37.6 projected, 1-5 from three: shooting variance
- #4456: 35 min vs 34.5 projected, 22 pts + 8 reb: rate on target minutes
- #4457: 34 min vs 29.0 (+5.0) but 15 pts + 8 reb = 23 still clears 17.5 at his projected minutes (19.6): rate, not only minutes
- #4459: same box as #4457 Hart pr under: 15 pts on 3-5 from three in 34 min
- #4460: 37 min vs 33.3 (+3.7), 31 pts + 5 reb on 10-20: rate
- #4461: same box as #4460 Mitchell pr under: 31 pts
- #4464: 27 min vs 28.9 projected, 13 pts + 7 reb = 20 on a 19.5 line: missed by half
- #4465: 31 min vs 25.9 projected (+5.1), 18-4-0 = 22: at projected minutes it is 18.4, under the line (L36)
- #4466: 30 min vs 25.5 (+4.5, under the 5-min bar), 8 pts + 8 reb = 16 on 15.5: missed by half
- #4467: 29 min vs 19.5 projected (+9.5), 8-9-1 = 18: at projected minutes it is 12.1, under 13.5 (L36)
- #4468: same box as #4465 Watson pra under: 18 pts in 31 min vs 25.9
- #4469: same box as #4464 Carter pr under: 13 pts in 27 min
- #4471: 37 min vs 30.4 projected (+6.6), 7 ast on 6.5: at projected minutes 5.8 (L36)
- #4472: same box as #4467 Bitadze pra under: 8 pts in 29 min vs 19.5 projected (published history leg; L36 minutes)
- #4476: 39 min vs 35.1 (+3.9), 26 pts + 5 reb = 31: rate
- #4477: 33 min vs 25.1 (+7.9) but 27 still clears 18.5 at projected minutes (20.5); 21 pts on 4-7 from three
- #4479: 27 min vs 21.3 projected (+5.7), 9-6-1 = 16: at projected minutes 12.6, under 14.5 (L36)
- #4481: same box as #4479 Williams pra under: 27 min vs 21.3
- #4483: same box as #4479 Williams pra under: 9 pts on 8.5
- #4484: 10 min vs 19.7 projected (fewer minutes) but 12 pts on 4-7 from three: shooting variance
- #4485: 21 min vs 25.9 projected (fewer minutes), 11 pts on 4-9: rate
- #4486: 38 min vs 33.6 (+4.4), 21 pts: at projected minutes 18.6, still over 16.5; rate
- #4487: 30 min vs 26.3 (+3.7), 9-5-1 = 15 on 14.5: missed by half
- #4489: 36 min vs 29.1 (+6.9), 17 pts + 6 reb = 23: at projected minutes 18.6, still over 17.5; 5-8 from three (published model leg)
- #4491: 37 min vs 32.5 (+4.5), 26 pts + 10 reb on 9-17: rate
- #4492: same box as #4489 Murray pr under: 17 pts on 5-8 from three
- #4493: 30 min vs 18.7 projected (+11.3), 9 pts: at projected minutes 5.6, under 7.5 (L36)
- #4495: 37 min vs 28.1 (+8.9) but 35 pts + 4 reb = 39 is 29.6 at projected minutes, still over 24.5: 12-21 shooting (published, most likely and history)
- #4497: 34 min vs 26.0 projected (+8), 19-4-0 = 23 on 22.5: at projected minutes 17.6 (published history leg; L36)
- #4498: 17 min vs 20.2 projected (-3.2), 9-1-1 = 11 on 13.5: priced 43.5%, the blend favoured the under (published history leg)
- #4499: 27 min vs 25.6, 13 pts on 5-9: rate (published history leg)
- #4500: 30 min vs 26.6, 8 pts on 2-7 with 13 reb = 25 on 30.5: priced 39.8%, the blend favoured the under (published history leg)
- #4502: 30 min vs 25.5, 8-8-3 = 19 on 19.5: missed by half; priced 40.5% (published history leg)
- #4506: 30 min vs 16.4 projected (+13.6), 19-5-2 = 26: the L35 minutes-outlier WARN was right (published history leg; L36)
- #4511: 32 min vs 32.8 projected, 5 reb on 5.5 (4 offensive): missed by half (published most-likely leg)
- #4515: 25:43 vs 25.5 projected, plus/minus 0 in a 4-2 EDM win (1 assist): priced 58% only by the learned pm-over bias, simulation median 0
- #4518: 4 shots in 18:35 vs 18.9 projected: rate
- #4521: same EDM plus/minus-over script as #4515: Ekholm scored and assisted but finished at 0
- #4522: 1 shot in 19:21 vs 19.3 projected despite 7:08 on the power play: rate
- #4523: 20:32 vs 24.2 projected (-3.7, under the 4-min bar); scored a goal, no assist
- #4525: 2 shots in 16:17 vs 14.9 projected: missed by one
- #4526: 2 shots in 18:01 vs 17.3 projected: missed by one
- #4528: 4 hits in 19:46 vs 18.2 projected: missed by one; simulation median was 4 (against)
- #4529: 1 shot in 18:39 vs 21.1 projected (-2.5): rate
- #4532: 1 power-play assist in 15:51 vs 15.2 projected: priced 48%
- #4535: 27:30 vs 24.7 projected (+2.8) with MTL chasing a 2-1 game late: under the 4-min bar
- #4536: 0 hits in 21:13 vs 20.0 projected; simulation median 4: rate
- #4541: 0 hits in 18:28 vs 21.4 projected (-2.9): rate
- #4542: 0 shots in 10:09 vs 13.4 projected (-3.3, 12 shifts): under the 4-min bar but a quarter less ice

Detail from the feeds:
- #4515 Evan Bouchard: error=HTTPError
- #4518 Shane Pinto: error=HTTPError
- #4521 Mattias Ekholm: error=HTTPError
- #4522 Gabriel Vilardi: error=HTTPError
- #4523 Jackson LaCombe: error=HTTPError
- #4525 Ryan Donato: error=HTTPError
- #4526 Kaapo Kakko: error=HTTPError
- #4528 Arber Xhekaj: error=HTTPError
- #4529 Noah Dobson: error=HTTPError
- #4532 Mason McTavish: error=HTTPError
- #4535 Lane Hutson: error=HTTPError
- #4536 Vasily Podkolzin: error=HTTPError
- #4541 Ian Cole: error=HTTPError
- #4542 Fabian Zetterlund: error=HTTPError

## 2026-12-05: 37 losses from 12 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 4382 | Ausar Thompson pra under 23.5 | 41.0 | 0.5479 (Medium) | pass | model 52%, market 52% | variance | role/lineup | root leg of a 7-leg script loss: #4382, #4383, #4384, #4385, #4387, #4389, #4403; logged as a PASS: no money on it; reviewed for calibration |
| 4383 | Paul George pr under 22.5 | 26.0 | 0.5421 (Medium) | pass | model 55%, market 50% (against) | correlated | role/lineup | same game script as #4382 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4384 | Isaiah Joe pra under 21.5 | 22.0 | 0.5459 (Medium) | pass | model 52%, market 52% | correlated | variance | same game script as #4382 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4385 | Payton Pritchard pra under 19.5 | 29.0 | 0.555 (Medium) | pass | model 54%, market 53% | correlated | role/lineup | same game script as #4382 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4387 | Payton Pritchard pts under 12.5 | 23.0 | 0.5625 (Medium) | pass | model 55%, market 53% | correlated | correlated | same game script as #4382 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4389 | Ausar Thompson pts under 10.5 | 18.0 | 0.5632 (Medium) | lean | model 55%, market 53% | correlated | role/lineup | same game script as #4382 (variance); own read: variance |
| 4395 | Isaiah Stewart pr under 13.5 | 20.0 | 0.552 (Medium) | pass | model 52%, market 52% | variance | variance | root leg of a 8-leg script loss: #4395, #4396, #4397, #4398, #4399, #4400, #4402, #4407; logged as a PASS: no money on it; reviewed for calibration |
| 4396 | Cam Spencer pts under 12.5 | 24.0 | 0.5446 (Medium) | pass | model 55%, market 51% | correlated | role/lineup | same game script as #4395 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4397 | Kris Murray pra under 12.5 | 20.0 | 0.5454 (Medium) | pass | model 50%, market 52% | correlated | variance | same game script as #4395 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4398 | Kris Murray pr under 11.5 | 16.0 | 0.5542 (Medium) | pass | model 57%, market 51% | correlated | correlated | same game script as #4395 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4399 | Kris Murray pts under 7.0 | 9.0 | 0.5488 (Medium) | pass | model 57%, market 51% | correlated | variance | same game script as #4395 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4400 | Ja Morant pra under 28.0 | 30.0 | 0.5038 (Low) | pass | model 82%, market 50% | correlated | role/lineup | same game script as #4395 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4402 | Scoot Henderson pr under 17.5 | 18.0 | 0.5481 (Low) | pass | model 48% (against), market 52% | correlated | variance | same game script as #4395 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4403 | Paul Reed pr over 15.5 | 3.0 | 0.4937 (Low) | pass | model 43% (against), market 50% (against) | correlated | role/lineup | same game script as #4382 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4407 | Toumani Camara pts over 12.0 | 5.0 | 0.5107 (Low) | pass | model 53%, market 54% | correlated | variance | same game script as #4395 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4410 | Gabriel Landeskog nhl_sog under 2.0 | 4.0 | 0.5877 (Medium) | lean | model 61%, market 55% | variance | variance | root leg of a 3-leg script loss: #4410, #4425, #4439 |
| 4413 | Kasperi Kapanen nhl_sog under 1.5 | 3.0 | 0.5094 (Low) | pass | model 49% (against) | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4416 | Jake Sanderson nhl_sog under 2.0 | 3.0 | 0.5803 (Medium) | pass | model 66%, market 53% | variance | variance | root leg of a 2-leg script loss: #4416, #4422; logged as a PASS: no money on it; reviewed for calibration |
| 4417 | Logan Stankoven nhl_points over 0.5 | 0.0 | 0.6119 (Medium) | lean | model 51%, market 54% | variance | variance | root leg of a 4-leg script loss: #4417, #4427, #4429, #4437; closest possible loss (missed by the minimum) |
| 4418 | Beckett Sennecke nhl_sog under 2.5 | 4.0 | 0.5158 (Low) | pass | model 52% | variance | variance | root leg of a 2-leg script loss: #4418, #4449; logged as a PASS: no money on it; reviewed for calibration |
| 4420 | Victor Olofsson nhl_points over 0.5 | 0.0 | 0.5935 (Medium) | lean | model 49% (against), market 52% | variance | variance | closest possible loss (missed by the minimum) |
| 4421 | Arttu Hyry nhl_pm under 0.5 | 1.0 | 0.5681 (Low) | pass | model 61% | variance | variance | root leg of a 4-leg script loss: #4421, #4426, #4435, #4438; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4422 | Gage Goncalves nhl_sog under 1.5 | 3.0 | 0.579 (Low) | pass | model 72%, market 51% | correlated | variance | same game script as #4416 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4424 | Artemi Panarin nhl_sog over 2.5 | 1.0 | 0.5115 (Low) | pass | model 48% (against), market 52% | variance | variance | root leg of a 2-leg script loss: #4424, #4441; logged as a PASS: no money on it; reviewed for calibration |
| 4425 | Brock Nelson nhl_fow under 8.5 | 12.0 | 0.5185 (Low) | pass | model 49% (against) | correlated | variance | same game script as #4410 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4426 | Brock Boeser nhl_points over 0.5 | 0.0 | 0.6001 (Low) | pass | model 49% (against), market 53% | correlated | variance | same game script as #4421 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4427 | Mark Jankowski nhl_sog over 1.5 | 1.0 | 0.5359 (Low) | pass | model 50%, market 55% | correlated | variance | same game script as #4417 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4429 | Kirill Marchenko nhl_points over 0.5 | 0.0 | 0.5895 (Low) | pass | model 40% (against), market 54% | correlated | variance | same game script as #4417 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4432 | Ryan Hartman nhl_sog under 1.5 | 3.0 | 0.5412 (Low) | pass | model 55%, market 51% | variance | variance | root leg of a 2-leg script loss: #4432, #4433; logged as a PASS: no money on it; reviewed for calibration |
| 4433 | Kirill Kaprizov nhl_pm over 0.5 | 0.0 | 0.5725 (Low) | pass | model 37% (against) | correlated | variance | same game script as #4432 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4435 | Cole Reinhardt nhl_hits under 3.0 | 5.0 | 0.5964 (Low) | pass | model 69% | correlated | variance | same game script as #4421 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4437 | Jordan Martinook nhl_pm under 0.5 | 1.0 | 0.5697 (Low) | pass | model 62% | correlated | variance | same game script as #4417 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4438 | Roope Hintz nhl_pm under 0.5 | 1.0 | 0.5642 (Low) | pass | model 59% | correlated | variance | same game script as #4421 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4439 | Jaden Schwartz nhl_sog over 1.5 | 1.0 | 0.5423 (Low) | pass | model 54%, market 54% | correlated | variance | same game script as #4410 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4441 | Barrett Hayton nhl_sog over 1.5 | 1.0 | 0.5406 (Low) | pass | model 58%, market 53% | correlated | role/lineup | same game script as #4424 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4448 | Macklin Celebrini nhl_sog over 3.5 | 0.0 | 0.5016 (Low) | pass | model 51% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4449 | Cutter Gauthier nhl_goals over 0.5 | 0.0 | 0.498 (Low) | pass | model 49% (against) | correlated | variance | same game script as #4418 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #4382: 35 min vs 27.9 projected (+7.1), 18-13-10 in a 14-point DET loss: minutes above projection on an under (L36)
- #4383: 34 min vs 28.2 projected (+5.8), 16 pts + 10 reb: minutes alone flip it at his projected rate (L36)
- #4384: 32 min vs 28.2 (+3.8), 21-1-0 = 22 on a 21.5 line with 5-9 from three: missed by half a point
- #4385: 33 min off the bench vs 25.5 projected (+7.5), 23 pts on 11-18: minutes above projection on an under (L36)
- #4387: same box as #4385 Pritchard pts+reb+ast under: 23 pts in 33 min
- #4389: 35 min vs 27.9 projected (+7.1), 18 pts: at his projected rate the extra minutes alone clear 10.5 (L36); published on the model list
- #4395: 21 min vs 18.7 (+2.3), 13 pts + 7 reb: rate above projection, nothing to change
- #4396: 32 min vs 24.6 projected (+7.4), 24 pts with 5-8 from three: minutes above projection on an under (L36), plus shooting
- #4397: 27 min vs 27.6 projected (on target), 9-7-4 = 20: rate well above projection, nothing to change
- #4398: same box as #4397 Kris Murray: 9 pts + 7 reb in 27 min
- #4399: 27 min vs 27.6 (on target), 9 pts on 4-9: rate above projection; the history and usage marks on the published leg were against it
- #4400: 33 min vs 21.4 projected (+11.6), 26-3-1: the L28 minutes WARN was on this leg (projected 20 vs 27 in his last 5) and was right
- #4402: 34 min vs 29.2 (+4.8), 15 pts + 3 reb = 18 on a 17.5 line: missed by half a point; the usage mark (30 vs 25 min) was against it
- #4403: 12 min vs 19.1 projected (-7.1), 2 pts + 1 reb: an over that lost its minutes; every context mark was against it and it was priced at 49%
- #4407: 37 min vs 32.6 (more minutes), 5 pts on 2-10 shooting (1-6 from three): shooting, nothing to change
- #4410: 19:08 TOI vs 17.7 (+1.4), 4 shots on net (3 missed): shot volume; published on the model list
- #4413: 3 shots in 16:38, below his 19.9 projected ice time: shot rate, not volume
- #4416: 21:31 TOI vs 24.3 (less ice), 3 shots and a goal: shot rate, nothing to change
- #4417: 17:22 TOI vs 16.0, 5 shots but 0 points as CAR scored 4: finishing; published on the model list
- #4418: 4 shots on 20:23 vs 20.6 projected (3:50 power play): rate, not volume
- #4420: 16:50 TOI vs 16.3 (4:51 PP), 4 shots, 0 points: finishing; this leg was withdrawn (NOT VERIFIED), never published
- #4421: +1 with an assist as DAL won 5-2, 16:38 TOI vs 13.4: team result
- #4422: 14:55 TOI vs 15.2, 3 shots on a 1.5 line: shot volume, nothing to change
- #4424: 18:53 TOI vs 19.3 (4:18 PP), 1 shot on net (1 missed): shot rate
- #4425: took 23 draws and won 12: more faceoffs than projected, nothing to change
- #4426: 17:15 TOI vs 20.4, 2 shots, 0 points as VAN scored 2: this leg was withdrawn (NOT VERIFIED), never published
- #4427: 17:15 TOI vs 13.4 (more ice), 1 shot on net (2 missed): accuracy
- #4429: 15:18 TOI vs 16.0, 2 shots, 0 points: finishing
- #4432: 16:34 TOI vs 15.1, 3 shots on net (4 missed): shot volume
- #4433: 0 in a 2-1 MIN win on 23:08 TOI: low-scoring game
- #4435: 12:23 TOI vs 10.9, 5 hits on a 3.0 line in a 5-2 loss: hit rate
- #4437: scored and finished +1 in CAR's 4-3 win on 13:30 TOI: team result
- #4438: scored and finished +1 as DAL won 5-2: team result
- #4439: 15:53 TOI vs 15.5, 1 shot: shot rate
- #4441: 10:27 TOI vs 15.1 projected (-4.7) in a 4-1 UTA loss, 1 shot: an over that lost its ice time
- #4448: 0 shots on goal (1 missed) in 20:16 vs 21.8 projected; 2 assists: shot rate collapsed
- #4449: 2 shots, 3 missed in 16:27 vs 19.3 projected (-2.9, under the 4-min bar); 2 assists, no goal

Detail from the feeds:
- #4410 Gabriel Landeskog: error=HTTPError
- #4413 Kasperi Kapanen: error=HTTPError
- #4416 Jake Sanderson: error=HTTPError
- #4417 Logan Stankoven: error=HTTPError
- #4418 Beckett Sennecke: error=HTTPError
- #4420 Victor Olofsson: error=HTTPError
- #4421 Arttu Hyry: error=HTTPError
- #4422 Gage Goncalves: error=HTTPError
- #4424 Artemi Panarin: error=HTTPError
- #4425 Brock Nelson: error=HTTPError
- #4426 Brock Boeser: error=HTTPError
- #4427 Mark Jankowski: error=HTTPError
- #4429 Kirill Marchenko: error=HTTPError
- #4432 Ryan Hartman: error=HTTPError
- #4433 Kirill Kaprizov: error=HTTPError
- #4435 Cole Reinhardt: error=HTTPError
- #4437 Jordan Martinook: error=HTTPError
- #4438 Roope Hintz: error=HTTPError
- #4439 Jaden Schwartz: error=HTTPError
- #4441 Barrett Hayton: error=HTTPError
- #4448 Macklin Celebrini: error=HTTPError
- #4449 Cutter Gauthier: error=HTTPError

## 2026-12-04: 23 losses from 11 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 4328 | VJ Edgecombe ast under 4.5 | 6.0 | 0.5458 (Medium) | pass | model 65%, market 55% | variance | role/lineup | root leg of a 2-leg script loss: #4328, #4338; logged as a PASS: no money on it; reviewed for calibration |
| 4333 | P.J. Washington pts under 13.5 | 18.0 | 0.5457 (Medium) | pass | model 65%, market 55% | variance | role/lineup | root leg of a 5-leg script loss: #4333, #4334, #4337, #4342, #4343; logged as a PASS: no money on it; reviewed for calibration |
| 4334 | De'Aaron Fox pts under 12.5 | 19.0 | 0.5409 (Medium) | pass | model 57%, market 50% (against) | correlated | role/lineup | same game script as #4333 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4337 | Daniel Gafford pts under 7.5 | 32.0 | 0.5818 (Low) | pass | model 44% (against), market 58% | correlated | role/lineup | same game script as #4333 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4338 | Dominick Barlow pra over 16.5 | 13.0 | 0.3556 (Low) | pass | model 20% (against), market 51% | correlated | variance | same game script as #4328 (variance); own read: variance; we priced this side at 36%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4342 | Keldon Johnson pra over 14.5 | 14.0 | 0.3866 (Low) | pass | model 48% (against), market 47% (against) | correlated | variance | same game script as #4333 (variance); own read: variance; we priced this side at 39%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4343 | Daniel Gafford ra under 8.5 | 16.0 | 0.5033 (Low) | pass | model 60%, market 51% | correlated | correlated | same game script as #4333 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4349 | Ryan O'Reilly nhl_assists over 0.5 | 0.0 | 0.5158 (Low) | pass | model 44% (against) | variance | variance | root leg of a 3-leg script loss: #4349, #4377, #4380; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4352 | Ivan Demidov nhl_points over 0.5 | 0.0 | 0.5661 (Low) | pass | model 46% (against) | variance | role/lineup | root leg of a 3-leg script loss: #4352, #4374, #4375; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4357 | Ian Moore nhl_sog over 1.5 | 0.0 | 0.5346 (Low) | pass | model 57%, market 53% | variance | variance | root leg of a 2-leg script loss: #4357, #4361; logged as a PASS: no money on it; reviewed for calibration |
| 4358 | Marco Rossi nhl_points under 0.5 | 1.0 | 0.4599 (Low) | pass | model 56%, market 47% (against) | model bias | variance | root leg of a 2-leg script loss: #4358, #4365; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4361 | Troy Terry nhl_points under 0.5 | 1.0 | 0.4861 (Low) | pass | model 61%, market 49% (against) | correlated | variance | same game script as #4357 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4362 | Philip Broberg nhl_pm under 0.5 | 2.0 | 0.5667 (Low) | pass | model 56% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4363 | Mathew Barzal nhl_assists under 0.5 | 1.0 | 0.4004 (Low) | pass | model 59%, market 48% (against) | model bias | variance | root leg of a 2-leg script loss: #4363, #4369; we priced this side at 40%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4365 | Owen Power nhl_pm under 0.5 | 2.0 | 0.5705 (Low) | pass | model 58% | correlated | variance | same game script as #4358 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4369 | Simon Holmstrom nhl_points over 0.5 | 0.0 | 0.5795 (Low) | pass | model 52%, market 50% | correlated | variance | same game script as #4363 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4374 | Aleksander Barkov nhl_points under 0.5 | 1.0 | 0.5012 (Low) | pass | model 63% | correlated | variance | same game script as #4352 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4375 | Matthew Tkachuk nhl_assists over 0.5 | 0.0 | 0.5162 (Low) | pass | model 44% (against) | correlated | variance | same game script as #4352 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4377 | Valeri Nichushkin nhl_sog under 1.5 | 3.0 | 0.4941 (Low) | pass | model 42% (against) | correlated | variance | same game script as #4349 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4378 | Moritz Seider nhl_points under 0.5 | 1.0 | 0.4962 (Low) | pass | model 61% | variance | variance | we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4379 | Evgeni Malkin nhl_assists under 0.5 | 1.0 | 0.4169 (Low) | pass | model 58% | variance | variance | we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4380 | Filip Forsberg nhl_assists over 0.5 | 0.0 | 0.51 (Low) | pass | model 42% (against) | correlated | variance | same game script as #4349 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4381 | Shuai Zhang tennis_first_set under 9.5 | 12.0 | 0.5995 (Low) | pass | model 60% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #4328: 36 min vs 28.0 projected (+8), 6 assists: minutes above projection on an under (L36)
- #4333: 39 min vs 26.1 projected (+12.9), 18 pts on 4-9 from three in a 129-122 game: minutes above projection on an under (L36)
- #4334: 34 min vs 25.8 projected (+8.2), 19-10-13 with 6-8 FT: minutes above projection on an under (L36)
- #4337: 33 min vs 23.0 projected (+10) and 32 pts on 12-17 (3-3 from three): minutes alone flip it at his projected rate (L36), shooting did the rest
- #4338: 25 min vs 14.7 projected (+10) and still 8-5-0 = 13 on a 16.5 line: rate well below; priced at 36% for this side
- #4342: 21 min vs 19.9, 8-5-1 = 14 on a 14.5 line: missed by half a point; priced at 39% for this side
- #4343: same box as #4337 Gafford points under: 33 min vs 23 projected, 11 reb + 5 ast
- #4349: 21:13 TOI vs 18.9 (4:55 PP), 4 shots, 0 assists as NSH scored once: low-scoring game
- #4352: 13:30 TOI vs 19.0 projected (-5.5, 10:45 at even strength), 0 shots: an over that lost its ice time
- #4357: 17:28 TOI vs 18.7, 0 shots on net (1 missed) in ANA's 7-4 win: shot rate, nothing to change
- #4358: 1 goal on 3 shots in a 6-4 game: priced at 46% for this side, nothing to change
- #4361: 1 goal on 13:55 TOI vs 15.0 in ANA's 7-4 win: 11-goal game, priced at 49% for this side
- #4362: +2 with an assist as STL won 3-0; both Broberg sides were priced above 50% (over 58.7%, under 56.7%): the learned per-side corrections don't make the two sides sum to 1, a fix to test in shadow
- #4363: 1 assist (and a goal) on 4:10 of power play: priced at 40% for this side, nothing to change
- #4365: +2 with 1 goal and 2 assists as BUF won 6-4: 10-goal game, nothing to change
- #4369: 0 points on 15:30 TOI vs 18.1 as NYI scored 2: low-scoring game
- #4374: 1 assist on 22:09 TOI: priced at 50%, nothing to change
- #4375: 0 assists on 16:59 TOI vs 17.7 as FLA scored 2: low-scoring game
- #4377: 17:35 TOI vs 18.6, 3 shots and 2 goals: shot rate, priced at 49% for this side
- #4378: 1 assist on 25:03 TOI in a 6-3 game: priced at 50%; the over on the model list won
- #4379: 1 assist on 5:37 of power play: priced at 42% for this side
- #4380: scored the NSH goal but 0 assists on 19:39 TOI: low-scoring game
- #4381: first set 7-5 (12 games) on a 9.5 line: the simulation's low holds (57% and 63%) didn't show in set one; 1 graded tennis first-set leg, nothing to change

Detail from the feeds:
- #4349 Ryan O'Reilly: error=HTTPError
- #4352 Ivan Demidov: error=HTTPError
- #4357 Ian Moore: error=HTTPError
- #4358 Marco Rossi: error=HTTPError
- #4361 Troy Terry: error=HTTPError
- #4362 Philip Broberg: error=HTTPError
- #4363 Mathew Barzal: error=HTTPError
- #4365 Owen Power: error=HTTPError
- #4369 Simon Holmstrom: error=HTTPError
- #4374 Aleksander Barkov: error=HTTPError
- #4375 Matthew Tkachuk: error=HTTPError
- #4377 Valeri Nichushkin: error=HTTPError
- #4378 Moritz Seider: error=HTTPError
- #4379 Evgeni Malkin: error=HTTPError
- #4380 Filip Forsberg: error=HTTPError

## 2026-12-03: 29 losses from 12 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 4253 | Tre Johnson pts under 6.5 | 22.0 | 0.5659 (Medium) | lean | model 60%, market 53% | variance | role/lineup | root leg of a 4-leg script loss: #4253, #4276, #4277, #4278 |
| 4255 | Peyton Watson pra under 19.5 | 24.0 | 0.5444 (Medium) | pass | model 53%, market 52% | variance | variance | root leg of a 8-leg script loss: #4255, #4257, #4260, #4264, #4266, #4273, #4275, #4279; logged as a PASS: no money on it; reviewed for calibration |
| 4257 | Jarrett Allen pts under 15.5 | 22.0 | 0.5465 (Medium) | pass | model 54%, market 52% | correlated | variance | same game script as #4255 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4260 | Buddy Hield pts under 13.5 | 17.0 | 0.5573 (Medium) | pass | model 56%, market 52% | correlated | role/lineup | same game script as #4255 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4264 | Sam Merrill pts under 9.0 | 14.0 | 0.5447 (Medium) | pass | model 54%, market 51% | correlated | variance | same game script as #4255 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4266 | Meleek Thomas tpm over 1.5 | 1.0 | 0.5418 (Medium) | pass | model 50% (against), market 55% | correlated | role/lineup | same game script as #4255 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4268 | Jaxson Hayes pra under 14.5 | 29.0 | 0.5491 (Medium) | pass | model 55%, market 52% | variance | variance | root leg of a 2-leg script loss: #4268, #4272; logged as a PASS: no money on it; reviewed for calibration |
| 4272 | Scoot Henderson pra under 18.5 | 31.0 | 0.4839 (Low) | pass | model 35% (against), market 49% (against) | correlated | variance | same game script as #4268 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4273 | Sam Merrill pa under 11.5 | 16.0 | 0.4918 (Low) | pass | model 54%, market 53% | correlated | correlated | same game script as #4255 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4275 | Jarrett Allen pa under 17.5 | 23.0 | 0.4674 (Low) | pass | model 52%, market 50% | correlated | correlated | same game script as #4255 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4276 | Bam Adebayo pra under 32.5 | 45.0 | 0.536 (Low) | pass | model 50% (against), market 52% | correlated | variance | same game script as #4253 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4277 | Klay Thompson ra under 4.5 | 5.0 | 0.4833 (Low) | pass | model 57%, market 49% (against) | correlated | variance | same game script as #4253 (variance); own read: model bias; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4278 | Ryan Conwell pra under 12.5 | 18.0 | 0.5188 (Low) | pass | model 48% (against), market 50% | correlated | variance | same game script as #4253 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4279 | Nic Claxton pts over 7.5 | 4.0 | 0.5258 (Low) | pass | model 60%, market 53% | correlated | role/lineup | same game script as #4255 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4283 | Joel Farabee nhl_points over 0.5 | 0.0 | 0.5965 (Medium) | lean | model 51%, market 53% | variance | variance | root leg of a 2-leg script loss: #4283, #4309; closest possible loss (missed by the minimum) |
| 4290 | Will Smith nhl_sog under 2.0 | 3.0 | 0.5835 (Medium) | pass | model 64%, market 55% | variance | role/lineup | logged as a PASS: no money on it; reviewed for calibration |
| 4291 | Ryan Nugent-Hopkins nhl_sog under 2.0 | 4.0 | 0.6414 (Medium) | lean | model 63%, market 62% | variance | variance | root leg of a 3-leg script loss: #4291, #4292, #4299 |
| 4292 | Vasily Podkolzin nhl_sog under 2.0 | 3.0 | 0.5805 (Medium) | pass | model 56%, market 56% | correlated | variance | same game script as #4291 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4293 | Esa Lindell nhl_blocks over 1.5 | 0.0 | 0.4411 (Low) | pass | model 58%, market 52% | variance | variance | we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4295 | Shea Theodore nhl_points under 0.5 | 2.0 | 0.524 (Low) | pass | model 69%, market 50% (against) | model bias | variance | root leg of a 2-leg script loss: #4295, #4306; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4297 | Kirill Marchenko nhl_points over 0.5 | 0.0 | 0.5797 (Low) | pass | model 42% (against), market 53% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4299 | Martin Fehervary nhl_blocks over 1.5 | 1.0 | 0.4808 (Low) | pass | model 64%, market 55% | correlated | variance | same game script as #4291 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4304 | Quinton Byfield nhl_points under 0.5 | 1.0 | 0.5127 (Low) | pass | model 67%, market 49% (against) | model bias | variance | root leg of a 2-leg script loss: #4304, #4312; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4306 | Jeremy Lauzon nhl_pm under 0.5 | 2.0 | 0.5782 (Low) | pass | model 63% | correlated | correlated | same game script as #4295 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4309 | Morgan Frost nhl_sog under 1.5 | 2.0 | 0.5534 (Low) | pass | model 58%, market 52% | correlated | variance | same game script as #4283 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4312 | Maxim Shabanov nhl_sog under 1.5 | 2.0 | 0.5385 (Low) | pass | model 58%, market 51% | correlated | variance | same game script as #4304 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4313 | Alex DeBrincat nhl_toi under 19.75 | 19.78 | 0.537 (Low) | pass | model 56% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4318 | Adam Fantilli nhl_toi over 20.5 | 15.03 | 0.4907 (Low) | pass | model 56% | variance | role/lineup | root leg of a 2-leg script loss: #4318, #4319; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4319 | Jaccob Slavin nhl_toi over 20.75 | 19.98 | 0.4806 (Low) | pass | model 51% | correlated | variance | same game script as #4318 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #4253: 24 min vs 12.6 projected (+11.4) and 6-13 from three: the L35 minutes-outlier WARN was on this leg (projection pulled down by one 4-minute game); L35 published legs now 3-2 on 5 graded, decide the list gate at 30
- #4255: 28 min vs 26.1 projected (+1.9), 18-4-2 on 7-15: rate above projection, nothing to change
- #4257: 32 min vs 29.5 (+2.5), 7-9 FG and 8-12 FT in a 116-104 CLE win: efficiency, nothing to change
- #4260: 30 min vs 24.9 projected (+5.1) and 5-6 from three: minutes above projection on an under (L36), plus shooting
- #4264: 23 min vs 25.0 projected, 14 pts on 5-9: rate, nothing to change
- #4266: 16 min vs 22.1 projected (-6.1), 1-2 from three: an over that needed volume he didn't get
- #4268: 25 min vs 21.5 (+3.5) but 16-10-3 on 5-5 FG and 6-8 FT: rate far above projection, minutes a small part
- #4272: 33 min vs 30.8 (+2.2), 26 pts on 4-7 from three: shooting; priced at 48% for this side
- #4273: same box as #4264 Merrill points under: 14 pts + 2 ast on 23 min
- #4275: same box as #4257 Allen points under: 22 pts on 7-9 FG, 8-12 FT
- #4276: 35 min vs 33.6 (+1.4), 23-13-9: rate, nothing to change
- #4277: 29 min vs 24.7 (+4.3), 4 reb + 1 ast = 5 on a 4.5 line: missed by half a point
- #4278: 27 min vs 22.6 (+4.4), 13-2-3 with 3-3 from three: minutes above projection on an under (L36) plus shooting
- #4279: 17 min vs 22.0 projected (-5.0), 0-4 FG in a 12-point CHI loss: an over that lost its minutes
- #4283: 16:29 TOI vs 19.3, 4 shots, 0 points as CGY were shut out 4-0: team scoring, nothing to change
- #4290: 18:52 TOI vs 14.9 projected (+4.0, PP 4:25) as SJ chased a 10-3 game: ice time above projection on an under (L36 NHL)
- #4291: 18:07 TOI vs 20.3 (less ice), 4 shots: shot rate, nothing to change
- #4292: 19:00 TOI vs 21.0, 3 shots and 2 goals: shot rate, nothing to change
- #4293: 20:32 TOI vs 22.6, 0 blocks: blocks are noisy, priced at 44% for this side
- #4295: 2 goals in a 6-1 VGK win; model 69% vs market 50%, but NHL points unders with the model 10+ pts above the market are 18-14 (56% vs 53% predicted): no model-bias pattern
- #4297: 19:01 TOI vs 15.0 (+4.0 ice), 3 shots, 0 points in a 2-1 game: low-scoring game
- #4299: 19:12 TOI vs 22.8 (-3.6), 1 block: blocks are noisy, priced at 48% for this side
- #4304: 1 assist on 16:19 TOI vs 20.2; model 67% vs market 49%, but the same segment with a 10+ pt gap is 18-14 (56%): no model-bias pattern
- #4306: same VGK 6-1 script as #4295 Theodore: +2 on 20:21 TOI
- #4309: 17:18 TOI vs 14.0 (+3.3), 2 shots on a 1.5 line: missed by the minimum
- #4312: 16:26 TOI vs 14.8 (+1.6, PP 3:12), 2 shots and a goal: missed by the minimum
- #4313: 19:47 TOI on a 19.75 line: missed by 2 seconds
- #4318: 15:02 TOI vs 21.0 projected: only 9:39 at even strength on 16 shifts (5:23 PP), even-strength usage cut; the box score doesn't say why
- #4319: 19:59 TOI on a 20.75 line: CAR spent 5:23 shorthanded and his even-strength time fell, missed by 46 seconds

Detail from the feeds:
- #4283 Joel Farabee: error=HTTPError
- #4290 Will Smith: error=HTTPError
- #4291 Ryan Nugent-Hopkins: error=HTTPError
- #4292 Vasily Podkolzin: error=HTTPError
- #4293 Esa Lindell: error=HTTPError
- #4295 Shea Theodore: error=HTTPError
- #4297 Kirill Marchenko: error=HTTPError
- #4299 Martin Fehervary: error=HTTPError
- #4304 Quinton Byfield: error=HTTPError
- #4306 Jeremy Lauzon: error=HTTPError
- #4309 Morgan Frost: error=HTTPError
- #4312 Maxim Shabanov: error=HTTPError
- #4313 Alex DeBrincat: error=HTTPError
- #4318 Adam Fantilli: error=HTTPError
- #4319 Jaccob Slavin: error=HTTPError

## 2026-12-02: 57 losses from 20 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 4127 | Isaiah Stewart pr over 12.0 | 11.0 | 0.5463 (Medium) | pass | model 58%, market 53% | variance | variance | root leg of a 2-leg script loss: #4127, #4128; logged as a PASS: no money on it; reviewed for calibration |
| 4128 | Zach Edey pts under 7.5 | 8.0 | 0.5491 (Medium) | pass | model 57%, market 51% | correlated | role/lineup | same game script as #4127 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4131 | Adem Bona pts under 6.5 | 14.0 | 0.567 (Low) | pass | model 70% | variance | role/lineup | root leg of a 2-leg script loss: #4131, #4193; logged as a PASS: no money on it; reviewed for calibration |
| 4132 | Payton Pritchard pra under 20.5 | 24.0 | 0.5586 (Medium) | pass | model 58%, market 53% | variance | variance | root leg of a 6-leg script loss: #4132, #4134, #4135, #4136, #4137, #4140; logged as a PASS: no money on it; reviewed for calibration |
| 4134 | Neemias Queta pr under 16.5 | 17.0 | 0.5491 (Medium) | pass | model 57%, market 52% | correlated | variance | same game script as #4132 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4135 | Payton Pritchard pr under 16.5 | 19.0 | 0.5527 (Medium) | pass | model 59%, market 52% | correlated | correlated | same game script as #4132 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4136 | Payton Pritchard pts under 13.5 | 16.0 | 0.5542 (Medium) | pass | model 57%, market 52% | correlated | correlated | same game script as #4132 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4137 | Derrick White pts under 12.5 | 18.0 | 0.5628 (Medium) | pass | model 60%, market 52% | correlated | variance | same game script as #4132 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4140 | Grant Williams pr under 10.5 | 17.0 | 0.5527 (Medium) | pass | model 54%, market 53% | correlated | variance | same game script as #4132 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4145 | Pascal Siakam pra under 32.5 | 34.0 | 0.5753 (Medium) | pass | model 60%, market 54% | variance | variance | root leg of a 5-leg script loss: #4145, #4147, #4148, #4151, #4217; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4147 | Pascal Siakam pts under 22.5 | 24.0 | 0.5848 (Medium) | lean | model 59%, market 55% | correlated | correlated | same game script as #4145 (variance); own read: variance |
| 4148 | Jalen Johnson pts under 21.5 | 26.0 | 0.5462 (Medium) | pass | model 53%, market 52% | correlated | variance | same game script as #4145 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4151 | Kelly Oubre Jr. pts under 13.5 | 14.0 | 0.5404 (Medium) | pass | model 56%, market 50% | correlated | variance | same game script as #4145 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4153 | Michael Porter Jr. pr under 26.5 | 41.0 | 0.5401 (Medium) | pass | model 49% (against), market 53% | variance | role/lineup | root leg of a 7-leg script loss: #4153, #4155, #4156, #4159, #4160, #4161, #4212; logged as a PASS: no money on it; reviewed for calibration |
| 4155 | Julius Randle pr over 25.5 | 23.0 | 0.5841 (Medium) | lean | model 54%, market 59% | correlated | variance | same game script as #4153 (variance); own read: variance |
| 4156 | Mikel Brown Jr. pra under 20.5 | 33.0 | 0.5509 (Medium) | pass | model 56%, market 52% | correlated | variance | same game script as #4153 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4159 | Aday Mara pr under 16.5 | 20.0 | 0.6008 (Low) | pass | model 64%, market 56% | correlated | variance | same game script as #4153 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4160 | Mikel Brown Jr. pts under 13.5 | 24.0 | 0.5433 (Medium) | pass | model 53%, market 52% | correlated | correlated | same game script as #4153 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4161 | Bennett Stirtz tpm over 1.5 | 0.0 | 0.5427 (Medium) | pass | model 57%, market 53% | correlated | variance | same game script as #4153 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4162 | Jeremiah Fears pra under 26.5 | 37.0 | 0.5458 (Medium) | pass | model 56%, market 52% | variance | variance | root leg of a 4-leg script loss: #4162, #4164, #4165, #4168; logged as a PASS: no money on it; reviewed for calibration |
| 4164 | Jeremiah Fears pts under 16.5 | 20.0 | 0.5498 (Medium) | pass | model 55%, market 52% | correlated | correlated | same game script as #4162 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4165 | Saddiq Bey pts under 14.5 | 20.0 | 0.5473 (Medium) | pass | model 54%, market 52% | correlated | role/lineup | same game script as #4162 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4168 | Trey Murphy III ra under 7.5 | 9.0 | 0.5525 (Low) | pass | model 63%, market 57% | correlated | role/lineup | same game script as #4162 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4178 | Ryan Rollins reb over 4.0 | 0.0 | 0.5462 (Medium) | pass | model 58%, market 54% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4179 | Devin Vassell pr under 16.5 | 20.0 | 0.5453 (Medium) | pass | model 53%, market 52% | variance | variance | root leg of a 3-leg script loss: #4179, #4180, #4194; logged as a PASS: no money on it; reviewed for calibration |
| 4180 | Jamal Shead pts under 11.5 | 23.0 | 0.5524 (Low) | pass | model 63% | correlated | role/lineup | same game script as #4179 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4183 | Dillon Brooks pra under 22.5 | 25.0 | 0.5534 (Medium) | pass | model 52%, market 54% | variance | variance | root leg of a 7-leg script loss: #4183, #4184, #4185, #4186, #4203, #4210, #4214; logged as a PASS: no money on it; reviewed for calibration |
| 4184 | Collin Gillespie pra under 19.5 | 29.0 | 0.5479 (Medium) | pass | model 57%, market 51% | correlated | variance | same game script as #4183 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4185 | Collin Gillespie pr under 15.5 | 25.0 | 0.5515 (Medium) | pass | model 58%, market 52% | correlated | correlated | same game script as #4183 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4186 | Collin Gillespie pts under 11.5 | 17.0 | 0.5474 (Medium) | pass | model 57%, market 51% | correlated | correlated | same game script as #4183 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4189 | Jonathan Kuminga pts under 15.5 | 16.0 | 0.5428 (Medium) | pass | model 54%, market 51% | variance | variance | root leg of a 5-leg script loss: #4189, #4191, #4195, #4207, #4213; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4191 | Darius Garland ast under 6.5 | 8.0 | 0.5406 (Medium) | pass | model 53%, market 52% | correlated | variance | same game script as #4189 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4193 | VJ Edgecombe pra under 29.5 | 33.0 | 0.5071 (Low) | pass | model 66%, market 51% | correlated | variance | same game script as #4131 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4194 | Allen Graves pa under 12.5 | 28.0 | 0.4508 (Low) | pass | model 50% (against), market 49% (against) | correlated | role/lineup | same game script as #4179 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4195 | Terrence Shannon Jr. pra under 23.5 | 24.0 | 0.5061 (Low) | pass | model 60%, market 51% | correlated | variance | same game script as #4189 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4203 | Domantas Sabonis reb over 11.5 | 11.0 | 0.4973 (Low) | pass | model 45% (against), market 52% | correlated | variance | same game script as #4183 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4207 | Trey Lyles pts over 6.5 | 5.0 | 0.5239 (Low) | pass | model 63%, market 52% | correlated | role/lineup | same game script as #4189 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4210 | Khaman Maluach ra under 7.5 | 11.0 | 0.5113 (Low) | pass | model 60%, market 52% | correlated | role/lineup | same game script as #4183 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4212 | Julius Randle pts over 18.5 | 18.0 | 0.5093 (Low) | pass | model 58%, market 52% | correlated | correlated | same game script as #4153 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4213 | Ayo Dosunmu pts over 18.5 | 10.0 | 0.5065 (Low) | pass | model 58%, market 51% | correlated | role/lineup | same game script as #4189 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4214 | Miles Bridges reb over 6.5 | 4.0 | 0.5033 (Low) | pass | model 54%, market 50% | correlated | variance | same game script as #4183 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4217 | Luguentz Dort pts over 9.5 | 7.0 | 0.5 (Low) | pass | model 62%, market 50% (against) | correlated | variance | same game script as #4145 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4218 | Zaccharie Risacher pr over 12.5 | 8.0 | 0.5 (Low) | pass | model 58%, market 50% (against) | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4220 | Wyatt Johnston nhl_sog under 2.5 | 3.0 | 0.5108 (Low) | pass | model 47% (against) | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4221 | Darren Raddysh nhl_sog under 2.5 | 4.0 | 0.5307 (Low) | pass | model 57% | variance | variance | root leg of a 2-leg script loss: #4221, #4247; logged as a PASS: no money on it; reviewed for calibration |
| 4222 | Brandt Clarke nhl_sog under 1.5 | 5.0 | 0.5146 (Low) | pass | model 49% (against) | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4225 | Ivan Demidov nhl_points over 0.5 | 0.0 | 0.5986 (Low) | pass | model 48% (against), market 54% | variance | variance | root leg of a 2-leg script loss: #4225, #4234; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4226 | Shea Theodore nhl_sog under 1.5 | 5.0 | 0.5248 (Low) | pass | model 54% | variance | variance | root leg of a 2-leg script loss: #4226, #4245; logged as a PASS: no money on it; reviewed for calibration |
| 4228 | Josh Morrissey nhl_points over 0.5 | 0.0 | 0.594 (Low) | pass | model 46% (against), market 54% | variance | variance | root leg of a 3-leg script loss: #4228, #4236, #4238; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4230 | Connor McMichael nhl_sog under 1.5 | 2.0 | 0.5644 (Low) | pass | model 61%, market 53% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4234 | Emil Lilleberg nhl_hits under 1.5 | 3.0 | 0.541 (Low) | pass | model 50% | correlated | variance | same game script as #4225 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4236 | Logan Cooley nhl_assists over 0.5 | 0.0 | 0.506 (Low) | pass | model 38% (against), market 50% | correlated | variance | same game script as #4228 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4238 | Mark Scheifele nhl_assists over 0.5 | 0.0 | 0.5677 (Low) | pass | model 50%, market 55% | correlated | correlated | same game script as #4228 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4242 | Cale Makar nhl_sog over 2.5 | 1.0 | 0.4788 (Low) | pass | model 48% (against) | variance | variance | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4244 | Bo Horvat nhl_sog over 2.5 | 2.0 | 0.4904 (Low) | pass | model 54% | variance | variance | we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4245 | Rasmus Andersson nhl_sog over 1.5 | 1.0 | 0.4761 (Low) | pass | model 47% (against) | correlated | variance | same game script as #4226 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4247 | Sam Reinhart nhl_sog over 2.5 | 1.0 | 0.4965 (Low) | pass | model 57% | correlated | variance | same game script as #4221 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #4127: Stewart 6 pts + 5 reb = 11 in 18 min (18.8 projected) on the over 12.0. Variance.
- #4128: Edey played 22 min vs 15.8 projected (8 pts vs 7.5): minutes +6.2 on an under.
- #4131: Bona (history list, 13/14 under) played 27 min vs 19.1 projected: 14 pts, 15 reb. Minutes +7.9 on an under.
- #4132: Pritchard 16-3-5 = 24 in 26 min (25.2 projected). Minutes held. Variance.
- #4134: Queta 12 + 5 = 17 vs 16.5 in 24 min (22.0 projected): missed by half a point. Variance.
- #4135: Same Pritchard game as #4132 (16 + 3 = 19).
- #4136: Same Pritchard game as #4132 (16 pts vs 13.5).
- #4137: D. White 18 pts on 4-of-8 threes in 28 min (25.5 projected). Shooting night. Variance.
- #4140: G. Williams 13 + 4 = 17 in 23 min (20.2 projected). Variance.
- #4145: Siakam (likely list, Medium) 24-8-2 = 34 vs 32.5 in 33 min (29.2 projected): +3.8 min, missed by 1.5. Mostly variance.
- #4147: Same Siakam game as #4145 (24 pts vs 22.5): model-list leg.
- #4148: J. Johnson 26 pts in 34 min (32.4 projected). Variance.
- #4151: Oubre 14 pts vs 13.5 in 24 min (26.8 projected): missed by half a point on fewer minutes. Variance.
- #4153: Porter Jr. played 41 min vs 33.6 projected and scored 35 on 6-of-12 threes: minutes +7.4 on an under.
- #4155: Randle (model list) 18 pts + 5 reb = 23 in 37 min (33.8 projected), 0-of-5 from three, on the over. Minutes held, cold night. Variance.
- #4156: Brown Jr. 24-6-3 = 33 on 5-of-7 threes in 29 min (26.3 projected). Shooting night. Variance.
- #4159: Mara 12 + 8 = 20 in 21 min (18.8 projected). Variance.
- #4160: Same Brown Jr. game as #4156 (24 pts vs 13.5).
- #4161: Stirtz 0-of-6 from three on the over. Attempts there, makes not. Variance.
- #4162: Fears 20-7-10 = 37 in 34 min (31.3 projected). Assist night. Variance.
- #4164: Same Fears game as #4162 (20 pts vs 16.5).
- #4165: Bey played 32 min vs 27.3 projected (20 pts vs 14.5): minutes +4.7 on an under.
- #4168: Murphy III played 35 min vs 29.4 projected (6 reb + 3 ast = 9): minutes +5.6 on an under.
- #4178: Rollins 0 rebounds in 33 min on the over 4.0. Variance.
- #4179: Vassell 17 + 3 = 20 in 32 min (30.2 projected). Variance.
- #4180: Shead (history list, 16/20 under) played 37 min vs 30.1 projected and scored 23: minutes +6.9 on an under.
- #4183: Brooks 20-3-2 = 25 in 27 min (28.6 projected). Variance.
- #4184: Gillespie 17-8-4 = 29 in 29 min (26.1 projected). Rebounding night. Variance.
- #4185: Same Gillespie game as #4184 (17 + 8 = 25).
- #4186: Same Gillespie game as #4184 (17 pts vs 11.5).
- #4189: Kuminga 16 pts vs 15.5 in 34 min (33.5 projected): missed by half a point. Variance.
- #4191: Garland 8 assists in only 20 min (30.6 projected). Fewer minutes, still over. Variance.
- #4193: Edgecombe (history list) 26-3-4 = 33 on 5-of-8 threes in 32 min (34.2 projected). Shooting night. Variance.
- #4194: Graves played 37 min vs 31.8 projected and scored 25 (25 + 3 = 28 vs 12.5), priced at 45%: minutes +5.2.
- #4195: Shannon (history list) 21-2-1 = 24 vs 23.5 in 30 min (27.6 projected), 3-of-3 from three: missed by half a point. Variance.
- #4203: Sabonis 11 rebounds vs 11.5 on the over: missed by half a rebound. Variance.
- #4207: Lyles (likely list) played 20 min vs 25.6 projected, 5 pts on the over 6.5: minutes -5.6.
- #4210: Maluach (likely list) played 26 min vs 18.4 projected and grabbed 11 rebounds: minutes +7.6 on an under.
- #4212: Same Randle game as #4155: 18 pts vs 18.5 on the over (likely list), missed by half a point.
- #4213: Dosunmu (likely list) played 29 min vs 35.5 projected, 10 pts on 0-of-5 threes on the over: minutes -6.5 plus a cold night.
- #4214: M. Bridges 4 rebounds in 28 min (29.1 projected) on the over. Variance.
- #4217: Dort 7 pts on 1-of-7 threes in 24 min (27.9 projected) on the over. Cold night. Variance.
- #4218: Risacher (withdrawn before tip) 6 + 2 = 8 in 22 min on the over. Variance.
- #4220: 22:02 TOI vs 19.1 projected (+2.9, PP 4:14), 3 shots on a 2.5 line priced near even: ice time ran above projection (L36 NHL pattern), no live change
- #4221: 24:13 TOI vs 23.3, 4 shots: shot volume, nothing to change
- #4222: 22:16 TOI vs 21.5, 5 shots: shot volume, nothing to change
- #4225: Demidov (model list) 4 shots, 0 points in 21:47 (17.2 projected) in a 2-1 loss. Variance.
- #4226: 20:10 TOI vs 24.4 (less ice), 5 shots and 2 goals in a 6-1 win: shot rate, nothing to change
- #4228: Morrissey 4 shots, 0 points in 23:03 in a 6-5 loss. Variance.
- #4230: McMichael 2 shots in 14:17 (14.0 projected): missed by one. Variance.
- #4234: Lilleberg 3 hits in 16:44 (16.0 projected). Variance.
- #4236: Cooley 4 shots, 0 assists in 21:21 in a 6-5 UTA win. Variance.
- #4238: Scheifele (likely list) 0 assists in 26:05 in the same WPG 6-5 loss as #4228.
- #4242: 23:42 TOI vs 24.1, 1 shot on net (2 missed): shot accuracy, nothing to change
- #4244: 21:20 TOI vs 20.3 (3:50 shorthanded), 2 shots on net (3 missed): accuracy, nothing to change
- #4245: 21:26 TOI vs 19.6, 1 shot on net (1 missed) in VGK 6-1: shot rate, nothing to change
- #4247: 18:55 TOI vs 20.2, 1 shot: shot rate, nothing to change

Detail from the feeds:
- #4220 Wyatt Johnston: error=HTTPError
- #4221 Darren Raddysh: error=HTTPError
- #4222 Brandt Clarke: error=HTTPError
- #4225 Ivan Demidov: error=HTTPError
- #4226 Shea Theodore: error=HTTPError
- #4228 Josh Morrissey: error=HTTPError
- #4230 Connor McMichael: error=HTTPError
- #4234 Emil Lilleberg: error=HTTPError
- #4236 Logan Cooley: error=HTTPError
- #4238 Mark Scheifele: error=HTTPError
- #4242 Cale Makar: error=HTTPError
- #4244 Bo Horvat: error=HTTPError
- #4245 Rasmus Andersson: error=HTTPError
- #4247 Sam Reinhart: error=HTTPError

## 2026-12-01: 43 losses from 13 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 4023 | Kentavious Caldwell-Pope pra under 10.5 | 12.0 | 0.552 (Medium) | pass | model 55%, market 53% | variance | variance | root leg of a 4-leg script loss: #4023, #4025, #4075, #4084; logged as a PASS: no money on it; reviewed for calibration |
| 4025 | Kentavious Caldwell-Pope pts under 6.0 | 8.0 | 0.5617 (Medium) | pass | model 57%, market 52% | correlated | correlated | same game script as #4023 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4027 | Donovan Mitchell pts under 26.5 | 27.0 | 0.58 (Medium) | lean | model 58%, market 54% | variance | variance | root leg of a 3-leg script loss: #4027, #4029, #4031; closest possible loss (missed by the minimum) |
| 4029 | Peyton Watson pra under 18.5 | 22.0 | 0.5543 (Medium) | pass | model 53%, market 54% | correlated | variance | same game script as #4027 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4031 | Peyton Watson pts under 11.5 | 17.0 | 0.5458 (Medium) | pass | model 52%, market 52% | correlated | correlated | same game script as #4027 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4039 | Onyeka Okongwu pts under 14.5 | 15.0 | 0.5535 (Medium) | pass | model 54%, market 52% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4043 | Karl-Anthony Towns pts under 21.5 | 23.0 | 0.5533 (Medium) | pass | model 55%, market 52% | variance | variance | root leg of a 2-leg script loss: #4043, #4047; logged as a PASS: no money on it; reviewed for calibration |
| 4047 | Mikal Bridges pts under 11.5 | 22.0 | 0.5574 (Medium) | pass | model 54%, market 53% | correlated | role/lineup | same game script as #4043 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4049 | Kevin Durant pra under 30.5 | 38.0 | 0.5442 (Medium) | pass | model 56%, market 52% | variance | role/lineup | root leg of a 8-leg script loss: #4049, #4052, #4054, #4056, #4057, #4058, #4059, #4079; logged as a PASS: no money on it; reviewed for calibration |
| 4052 | Kevin Durant pts under 21.5 | 23.0 | 0.5684 (Medium) | lean | model 56%, market 53% | correlated | correlated | same game script as #4049 (variance); own read: variance |
| 4054 | Amen Thompson pts under 16.5 | 18.0 | 0.5461 (Medium) | pass | model 54%, market 51% | correlated | variance | same game script as #4049 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4056 | Tari Eason pr under 15.5 | 24.0 | 0.5423 (Medium) | pass | model 55%, market 53% | correlated | variance | same game script as #4049 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4057 | Reed Sheppard pts under 10.5 | 12.0 | 0.5578 (Medium) | pass | model 57%, market 52% | correlated | variance | same game script as #4049 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4058 | Jamal Shead pts under 6.5 | 10.0 | 0.5597 (Medium) | pass | model 54%, market 53% | correlated | variance | same game script as #4049 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4059 | Alperen Şengün tpm over 0.5 | 0.0 | 0.5515 (Medium) | pass | model 56%, market 55% | correlated | variance | same game script as #4049 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4060 | Devin Booker pr over 28.5 | 15.0 | 0.5403 (Medium) | pass | model 50% (against), market 54% | variance | variance | root leg of a 4-leg script loss: #4060, #4062, #4087, #4091; logged as a PASS: no money on it; reviewed for calibration |
| 4062 | Derrick Jones Jr. pts under 8.5 | 11.0 | 0.5473 (Medium) | pass | model 50%, market 52% | correlated | variance | same game script as #4060 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4065 | Ace Bailey pts under 14.5 | 26.0 | 0.5477 (Medium) | pass | model 56%, market 51% | variance | role/lineup | root leg of a 3-leg script loss: #4065, #4066, #4067; logged as a PASS: no money on it; reviewed for calibration |
| 4066 | Brice Sensabaugh pts under 12.5 | 18.0 | 0.5432 (Medium) | pass | model 52%, market 51% | correlated | role/lineup | same game script as #4065 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4067 | Gui Santos pts under 8.5 | 9.0 | 0.5492 (Low) | pass | model 56%, market 51% | correlated | role/lineup | same game script as #4065 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4070 | Joan Beringer pra under 12.5 | 15.0 | 0.591 (Low) | pass | model 46% (against), market 60% | variance | variance | root leg of a 2-leg script loss: #4070, #4071; logged as a PASS: no money on it; reviewed for calibration |
| 4071 | Rudy Gobert pts under 9.5 | 13.0 | 0.5468 (Medium) | pass | model 52%, market 52% | correlated | variance | same game script as #4070 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4075 | Kris Murray reb under 3.5 | 7.0 | 0.3996 (Low) | pass | model 47% (against), market 47% (against) | correlated | variance | same game script as #4023 (variance); own read: variance; we priced this side at 40%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4079 | Allen Graves pra under 13.5 | 19.0 | 0.4937 (Low) | pass | model 39% (against), market 50% (against) | correlated | variance | same game script as #4049 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4084 | Taylor Hendricks pr under 13.5 | 19.0 | 0.5013 (Low) | pass | model 42% (against), market 51% | correlated | variance | same game script as #4023 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4087 | Jordan Goodwin pr over 12.5 | 2.0 | 0.5242 (Low) | pass | model 57%, market 50% (against) | correlated | role/lineup | same game script as #4060 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4091 | Rui Hachimura ast over 1.5 | 1.0 | 0.5007 (Low) | pass | model 61%, market 51% | correlated | variance | same game script as #4060 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4092 | Ryan Nugent-Hopkins nhl_sog under 2.0 | 3.0 | 0.5876 (Medium) | lean | model 63%, market 56% | variance | variance |  |
| 4094 | Joel Eriksson Ek nhl_pm under 0.5 | 1.0 | 0.6239 (Low) | pass | model 64% | variance | variance | root leg of a 3-leg script loss: #4094, #4097, #4100; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4097 | Troy Terry nhl_points under 0.5 | 1.0 | 0.535 (Low) | pass | model 68%, market 50% (against) | correlated | variance | same game script as #4094 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4098 | Artemi Panarin nhl_sog over 2.5 | 2.0 | 0.4868 (Low) | pass | model 46% (against), market 52% | variance | variance | root leg of a 2-leg script loss: #4098, #4103; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4100 | Brock Faber nhl_assists under 0.5 | 1.0 | 0.4435 (Low) | pass | model 67%, market 51% | correlated | variance | same game script as #4094 (variance); own read: variance; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4101 | Martin Fehervary nhl_pm under 0.5 | 1.0 | 0.6012 (Low) | pass | model 53% | variance | correlated | root leg of a 8-leg script loss: #4101, #4105, #4106, #4112, #4114, #4115, #4116, #4117; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4102 | Brock Nelson nhl_fow under 8.5 | 11.0 | 0.5196 (Low) | pass | model 55% | variance | variance | root leg of a 2-leg script loss: #4102, #4122; logged as a PASS: no money on it; reviewed for calibration |
| 4103 | Quinton Byfield nhl_points under 0.5 | 1.0 | 0.5133 (Low) | pass | model 62%, market 49% (against) | correlated | variance | same game script as #4098 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4105 | Tom Wilson nhl_pm under 0.5 | 1.0 | 0.6117 (Low) | pass | model 58% | correlated | correlated | same game script as #4101 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4106 | Cole Hutson nhl_pm under 0.5 | 2.0 | 0.6017 (Low) | pass | model 53% | correlated | correlated | same game script as #4101 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4112 | Pierre-Luc Dubois nhl_pm under 0.5 | 1.0 | 0.6093 (Low) | pass | model 57% | correlated | correlated | same game script as #4101 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4114 | Alex Tuch nhl_pm under 0.5 | 2.0 | 0.6082 (Low) | pass | model 56% | correlated | correlated | same game script as #4101 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4115 | Aliaksei Protas nhl_pm under 0.5 | 1.0 | 0.6082 (Low) | pass | model 56% | correlated | correlated | same game script as #4101 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4116 | Jack St. Ivany nhl_pm under 0.5 | 2.0 | 0.6079 (Low) | pass | model 56% | correlated | correlated | same game script as #4101 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4117 | Matt Roy nhl_pm under 0.5 | 1.0 | 0.5996 (Low) | pass | model 52% | correlated | correlated | same game script as #4101 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4122 | Charlie McAvoy nhl_sog under 1.5 | 3.0 | 0.5069 (Low) | pass | model 54%, market 49% (against) | correlated | variance | same game script as #4102 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |

Lessons:
- #4023: Caldwell-Pope 8-4-0 = 12 in 21 min (22.1 projected). Minutes held, small miss. Variance.
- #4025: Same Caldwell-Pope game as #4023 (8 pts vs 6.0).
- #4027: D. Mitchell (model list) 27 pts vs 26.5 in 36 min (31.9 projected): missed by half a point, +4.1 min. Variance.
- #4029: Watson (likely list) 17-2-3 = 22 in 28 min (25.2 projected). Scoring night. Variance.
- #4031: Same Watson game as #4029 (17 pts vs 11.5).
- #4039: Okongwu 15 pts vs 14.5 in 34 min (29.7 projected): missed by half a point. Variance.
- #4043: Towns 23 pts in 32 min (31.5 projected). Minutes held. Variance.
- #4047: Mikal Bridges played 37 min vs 30.6 projected and scored 22: minutes +6.4 on an under.
- #4049: Durant played 39 min vs 31.9 projected (23-6-9 = 38): minutes +7.1 on an under.
- #4052: Same Durant game as #4049 (23 pts vs 21.5): model-list leg, same minutes cause.
- #4054: A. Thompson 18 pts in 36 min (33.2 projected). Variance.
- #4056: Eason 13 pts + 11 reb in 26 min (24.0 projected). Rebounding night. Variance.
- #4057: Sheppard 12 pts on 2-of-2 threes in 21 min (20.4 projected). Variance.
- #4058: Shead 10 pts in 19 min (20.9 projected). Variance.
- #4059: Sengun 0-of-2 from three in 39 min (history list, 16/19 before). Variance.
- #4060: Booker 13 pts + 2 reb in 36 min (35.8 projected) on the over. Minutes held, cold night. Variance.
- #4062: D. Jones Jr. 11 pts in 28 min (24.8 projected). Variance.
- #4065: Ace Bailey played 34 min vs 29.4 projected and scored 26: minutes +4.6 on an under.
- #4066: Sensabaugh (history list) played 34 min vs 21.4 projected (18 pts): minutes +12.6 on an under.
- #4067: Gui Santos played 25 min vs 18.1 projected (9 pts vs 8.5): minutes +6.9 on an under.
- #4070: Beringer 8 + 7 = 15 in 18 min (20.5 projected). Fewer minutes, still over. Variance.
- #4071: Gobert 13 pts in 29 min (30.8 projected). Variance.
- #4075: K. Murray 7 rebounds in 30 min, priced at 40% for this side. Variance.
- #4079: Graves 12-7-0 = 19 in 29 min (27.7 projected), priced at 49%. Variance.
- #4084: Hendricks 13 + 6 = 19 on 3-of-5 threes in 23 min (23.6 projected). Variance.
- #4087: Goodwin played 17 min vs 22.5 projected, 0 pts + 2 reb on the over: minutes -5.5.
- #4091: Hachimura 1 assist in 32 min (32.6 projected) on the over. Variance.
- #4092: Nugent-Hopkins (model list, Medium) 3 shots in 21:10 (19.5 projected). Variance.
- #4094: Eriksson Ek +1 in a 5-4 game (model list). Variance.
- #4097: Terry 1 assist in 14:50. Variance.
- #4098: Panarin 2 shots in 23:03 on the over. Variance.
- #4100: Faber 1 assist, priced at 44% for this side. Variance.
- #4101: Fehervary +1 in WSH's 3-0 shutout of VAN: root of eight Washington plus/minus unders published together, all lost to one result. New rule L37: one plus/minus leg per team and side in a game.
- #4102: Brock Nelson took 24 faceoffs and won 11 (8.5 line). More draws than usual. Variance.
- #4103: Byfield scored a goal in 21:32. Variance.
- #4105: Wilson +1 in the same WSH 3-0 shutout as #4101 (L37).
- #4106: Hutson +2 in the same WSH 3-0 shutout as #4101 (L37).
- #4112: Dubois +1 in the same WSH 3-0 shutout as #4101 (L37).
- #4114: Tuch +2 in the same WSH 3-0 shutout as #4101 (L37).
- #4115: Protas +1 in the same WSH 3-0 shutout as #4101 (L37).
- #4116: St. Ivany +2 in the same WSH 3-0 shutout as #4101 (L37).
- #4117: Matt Roy +1 in the same WSH 3-0 shutout as #4101 (L37).
- #4122: McAvoy 3 shots in 27:09 (25.6 projected). Variance.

Detail from the feeds:
- #4092 Ryan Nugent-Hopkins: error=HTTPError
- #4094 Joel Eriksson Ek: error=HTTPError
- #4097 Troy Terry: error=HTTPError
- #4098 Artemi Panarin: error=HTTPError
- #4100 Brock Faber: error=HTTPError
- #4101 Martin Fehervary: error=HTTPError
- #4102 Brock Nelson: error=HTTPError
- #4103 Quinton Byfield: error=HTTPError
- #4105 Tom Wilson: error=HTTPError
- #4106 Cole Hutson: error=HTTPError
- #4112 Pierre-Luc Dubois: error=HTTPError
- #4114 Alex Tuch: error=HTTPError
- #4115 Aliaksei Protas: error=HTTPError
- #4116 Jack St. Ivany: error=HTTPError
- #4117 Matt Roy: error=HTTPError
- #4122 Charlie McAvoy: error=HTTPError

## 2026-11-30: 36 losses from 14 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 3925 | Brandon Miller pra under 28.5 | 33.0 | 0.5524 (Medium) | pass | model 60%, market 52% | variance | variance | root leg of a 4-leg script loss: #3925, #3926, #3928, #3967; logged as a PASS: no money on it; reviewed for calibration |
| 3926 | Brandon Miller pts under 20.5 | 24.0 | 0.5588 (Medium) | pass | model 59%, market 52% | correlated | correlated | same game script as #3925 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3928 | AJ Dybantsa pts under 16.5 | 17.0 | 0.5498 (Medium) | pass | model 55%, market 52% | correlated | variance | same game script as #3925 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3937 | Alex Caruso pts under 8.0 | 16.0 | 0.5421 (Medium) | pass | model 57%, market 51% | variance | variance | root leg of a 4-leg script loss: #3937, #3939, #3943, #3980; logged as a PASS: no money on it; reviewed for calibration |
| 3939 | Micah Peavy reb over 3.5 | 1.0 | 0.547 (Medium) | pass | model 66%, market 55% | correlated | role/lineup | same game script as #3937 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3942 | Alperen Şengün ast under 6.5 | 8.0 | 0.5483 (Medium) | pass | model 59%, market 52% | variance | role/lineup | root leg of a 3-leg script loss: #3942, #3944, #3971; logged as a PASS: no money on it; reviewed for calibration |
| 3943 | Ajay Mitchell ast under 4.0 | 7.0 | 0.547 (Medium) | pass | model 58%, market 52% | correlated | role/lineup | same game script as #3937 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3944 | Fred VanVleet ast under 5.0 | 10.0 | 0.5716 (Medium) | lean | model 57%, market 55% | correlated | variance | same game script as #3942 (variance); own read: variance |
| 3951 | Julian Champagnie pra under 23.5 | 36.0 | 0.5599 (Medium) | lean | model 55%, market 54% | variance | variance | root leg of a 2-leg script loss: #3951, #3952 |
| 3952 | Julian Champagnie pts under 14.5 | 27.0 | 0.55 (Medium) | pass | model 54%, market 52% | correlated | correlated | same game script as #3951 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3958 | Darius Acuff Jr. pra under 36.5 | 41.0 | 0.5476 (Medium) | pass | model 59%, market 52% | variance | role/lineup | root leg of a 4-leg script loss: #3958, #3960, #3972, #3979; logged as a PASS: no money on it; reviewed for calibration |
| 3960 | Keegan Murray pr under 17.5 | 21.0 | 0.5452 (Medium) | pass | model 56%, market 53% | correlated | variance | same game script as #3958 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3967 | Coby White pa under 23.5 | 34.0 | 0.4735 (Low) | pass | model 62%, market 51% | correlated | role/lineup | same game script as #3925 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3971 | Austin Reaves pr over 23.5 | 18.0 | 0.4931 (Low) | pass | model 40% (against), market 52% | correlated | variance | same game script as #3942 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3972 | Zion Williamson pra under 32.5 | 51.0 | 0.5021 (Low) | pass | model 51%, market 48% (against) | correlated | variance | same game script as #3958 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3979 | Saddiq Bey ast over 2.5 | 0.0 | 0.5116 (Low) | pass | model 60%, market 52% | correlated | role/lineup | same game script as #3958 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3980 | Micah Peavy tpm over 0.5 | 0.0 | 0.5017 (Low) | pass | model 53% | correlated | correlated | same game script as #3937 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3981 | Jack Quinn nhl_sog under 2.5 | 5.0 | 0.5197 (Low) | pass | model 49% (against) | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 3983 | Alexis Lafreniere nhl_sog under 2.0 | 3.0 | 0.5836 (Medium) | pass | model 61%, market 55% | variance | variance | root leg of a 4-leg script loss: #3983, #3984, #3993, #4011; logged as a PASS: no money on it; reviewed for calibration |
| 3984 | Alexis Lafreniere nhl_points over 0.5 | 0.0 | 0.5886 (Medium) | lean | model 51%, market 53% | correlated | variance | same game script as #3983 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 3989 | Wyatt Johnston nhl_sog under 2.5 | 6.0 | 0.5212 (Low) | pass | model 50% (against) | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 3990 | Juraj Slafkovský nhl_points over 0.5 | 0.0 | 0.5946 (Low) | pass | model 47% (against), market 55% | variance | variance | root leg of a 3-leg script loss: #3990, #4000, #4007; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3993 | Adam Fox nhl_assists over 0.5 | 0.0 | 0.5758 (Low) | pass | model 54%, market 54% | correlated | correlated | same game script as #3983 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3996 | Sidney Crosby nhl_assists under 0.5 | 1.0 | 0.4474 (Low) | pass | model 66%, market 52% | variance | variance | root leg of a 4-leg script loss: #3996, #4005, #4008, #4010; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3999 | Nick Seeler nhl_blocks over 1.5 | 1.0 | 0.4171 (Low) | pass | model 52%, market 51% | variance | variance | root leg of a 3-leg script loss: #3999, #4002, #4003; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4000 | Noah Dobson nhl_blocks under 1.5 | 2.0 | 0.4305 (Low) | pass | model 52%, market 50% | correlated | variance | same game script as #3990 (variance); own read: variance; we priced this side at 43%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4002 | Cam York nhl_blocks over 1.5 | 1.0 | 0.4237 (Low) | pass | model 51%, market 52% | correlated | variance | same game script as #3999 (variance); own read: variance; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4003 | Tyson Foerster nhl_points under 0.5 | 1.0 | 0.5081 (Low) | pass | model 55%, market 49% (against) | correlated | variance | same game script as #3999 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4005 | Matthew Knies nhl_points under 0.5 | 2.0 | 0.4612 (Low) | pass | model 47% (against), market 45% (against) | correlated | variance | same game script as #3996 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4007 | Clayton Keller nhl_sog under 2.5 | 5.0 | 0.5226 (Low) | pass | model 55%, market 49% (against) | correlated | variance | same game script as #3990 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 4008 | Adam Fantilli nhl_fow over 8.0 | 5.0 | 0.517 (Low) | pass | model 74% | correlated | role/lineup | same game script as #3996 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 4009 | Mark Scheifele nhl_toi over 20.75 | 20.07 | 0.5115 (Low) | pass | model 70% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 4010 | Valeri Nichushkin nhl_hits over 1.5 | 1.0 | 0.495 (Low) | pass | model 51% | correlated | variance | same game script as #3996 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4011 | Jaccob Slavin nhl_sog over 1.5 | 0.0 | 0.4777 (Low) | pass | model 50%, market 50% (against) | correlated | role/lineup | same game script as #3983 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 4014 | Seth Jones nhl_sog over 1.5 | 1.0 | 0.5013 (Low) | pass | model 62% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 4015 | Justin Faulk nhl_sog under 1.5 | 3.0 | 0.5151 (Low) | pass | model 46% (against) | variance | variance | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #3925: B. Miller 24-3-6 = 33 in 32 min (27.7 projected): +4.3 min helped, 2-of-10 from three. Mostly variance.
- #3926: Same B. Miller game as #3925 (24 pts vs 20.5).
- #3928: Dybantsa 17 pts vs 16.5 in 33 min (34.8 projected): missed by half a point. Variance.
- #3937: Caruso 16 pts on 3-of-4 threes in 25 min (21.3 projected) off the bench. Shooting night. Variance.
- #3939: Peavy played 15 min vs 23.6 projected (1 rebound) on the over: minutes -8.6.
- #3942: Sengun played 36 min vs 28.5 projected (8 ast vs 6.5): minutes +7.5 on an under.
- #3943: Ajay Mitchell played 35 min vs 28.7 projected (7 ast vs 4.0): minutes +6.3 on an under.
- #3944: VanVleet (model list top) 10 assists in 32 min (28.2 projected): assist rate doubled. Mostly variance.
- #3951: Champagnie (model list) 27-5-4 = 36 on 7-of-12 threes in 35 min (31.7 projected). A shooting night more than minutes. Variance.
- #3952: Same Champagnie game as #3951 (27 pts vs 14.5): history-list leg.
- #3958: Acuff played 40 min vs 32.7 projected (32-2-7 = 41): minutes +7.3 on an under.
- #3960: K. Murray 14 + 7 = 21 in 34 min (30.2 projected). Variance.
- #3967: Coby White played 31 min vs 22.8 projected and scored 32 on 7-of-12 threes: minutes +8.2. The L28 WARN (24 vs 27) pointed this way.
- #3971: Reaves 18 pts and 0 rebounds in 40 min on the over, priced at 49%. Got the minutes, not the stats. Variance.
- #3972: Zion 34-12-5 = 51 in 38 min (36.0 projected). Minutes held, monster game. Variance.
- #3979: Bey came off the bench for 29 min (35.1 projected), 0 assists on the over. The L28 WARN (the over needed minutes he hadn't been getting) was right.
- #3980: Same Peavy game as #3939: 0-of-2 from three in 15 min. Likely-list leg, same minutes cause.
- #3983: Lafreniere 3 shots in 16:11 (19.3 projected) on the under in a 5-0 NYR loss. Variance.
- #3984: Lafreniere (model list, Medium) 0 points: NYR were shut out 5-0. Variance.
- #3990: Slafkovsky 0 points in a 1-0 game. Variance.
- #3993: Fox 0 assists in the same NYR 5-0 shutout as #3984.
- #3996: Crosby 1 assist on the under side priced at 45%. Variance.
- #3999: Seeler 1 block on the over, priced at 42%. Variance.
- #4000: Dobson 2 blocks on the under, priced at 43%. Variance.
- #4002: York 1 block on the over, priced at 42%. Variance.
- #4003: Foerster 1 assist in 15:08 (19.1 projected). Variance.
- #4005: Knies 1 goal, 1 assist on the under side priced at 46% (the published over won). Variance.
- #4007: Keller 5 shots in 20:04 (19.0 projected). Ice time held, shot more. Variance.
- #4008: Fantilli played 16:31 vs 22.3 projected and won 5 of 13 faceoffs on an over 8: ice time -5.8.
- #4009: Scheifele 20:04 vs a 20.75 time-on-ice over. Missed by 0.7 minutes. Variance.
- #4010: Nichushkin 1 hit on the over 1.5. Variance.
- #4011: Slavin played 17:54 vs 22.1 projected in CAR's 5-0 win, 0 shots on the over: blowout ice time.
- #4014: 21:42 TOI vs 24.0 projected, 1 shot: shot rate, nothing to change
- #4015: 23:08 TOI vs 22.3 projected, 3 shots: shot volume, nothing to change

Detail from the feeds:
- #3981 Jack Quinn: error=HTTPError
- #3983 Alexis Lafreniere: error=HTTPError
- #3984 Alexis Lafreniere: error=HTTPError
- #3989 Wyatt Johnston: error=HTTPError
- #3990 Juraj Slafkovský: error=HTTPError
- #3993 Adam Fox: error=HTTPError
- #3996 Sidney Crosby: error=HTTPError
- #3999 Nick Seeler: error=HTTPError
- #4000 Noah Dobson: error=HTTPError
- #4002 Cam York: error=HTTPError
- #4003 Tyson Foerster: error=HTTPError
- #4005 Matthew Knies: error=HTTPError
- #4007 Clayton Keller: error=HTTPError
- #4008 Adam Fantilli: error=HTTPError
- #4009 Mark Scheifele: error=HTTPError
- #4010 Valeri Nichushkin: error=HTTPError
- #4011 Jaccob Slavin: error=HTTPError
- #4014 Seth Jones: error=HTTPError
- #4015 Justin Faulk: error=HTTPError

## 2026-11-29: 41 losses from 12 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 3849 | Derrick White pra under 20.5 | 24.0 | 0.5469 (Medium) | pass | model 58%, market 52% | variance | variance | root leg of a 9-leg script loss: #3849, #3850, #3851, #3852, #3854, #3855, #3856, #3857, #3858; logged as a PASS: no money on it; reviewed for calibration |
| 3850 | Julian Champagnie pra under 16.5 | 24.0 | 0.5939 (Medium) | pass | model 58%, market 58% | correlated | role/lineup | same game script as #3849 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3851 | Dylan Harper pts under 13.5 | 21.0 | 0.5452 (Medium) | pass | model 55%, market 52% | correlated | variance | same game script as #3849 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3852 | Derrick White pts under 12.5 | 14.0 | 0.5474 (Medium) | pass | model 57%, market 51% | correlated | correlated | same game script as #3849 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3854 | Neemias Queta pts under 10.5 | 12.0 | 0.5528 (Medium) | pass | model 51%, market 54% | correlated | variance | same game script as #3849 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3855 | Julian Champagnie pts under 9.5 | 14.0 | 0.5513 (Medium) | pass | model 53%, market 53% | correlated | correlated | same game script as #3849 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3856 | Sam Hauser pts under 7.0 | 8.0 | 0.6181 (Medium) | lean | model 49% (against), market 62% | correlated | role/lineup | same game script as #3849 (variance); own read: variance |
| 3857 | Stephon Castle ast under 6.0 | 9.0 | 0.5567 (Medium) | pass | model 55%, market 53% | correlated | variance | same game script as #3849 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3858 | Paul George tpm over 2.5 | 1.0 | 0.5449 (Medium) | pass | model 51%, market 54% | correlated | variance | same game script as #3849 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3860 | Jaylen Wells pra under 15.5 | 18.0 | 0.5684 (Medium) | lean | model 61%, market 54% | variance | variance | root leg of a 5-leg script loss: #3860, #3866, #3891, #3897, #3906 |
| 3866 | Kris Murray ast under 1.5 | 3.0 | 0.56 (Medium) | pass | model 58%, market 52% | correlated | role/lineup | same game script as #3860 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3868 | Keyonte George pts under 21.5 | 32.0 | 0.5482 (Medium) | pass | model 56%, market 52% | variance | role/lineup | root leg of a 2-leg script loss: #3868, #3870; logged as a PASS: no money on it; reviewed for calibration |
| 3870 | Jalen Green pts under 14.5 | 15.0 | 0.5428 (Medium) | pass | model 50%, market 52% | correlated | variance | same game script as #3868 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3874 | Javonte Green pr over 11.5 | 10.0 | 0.5407 (Medium) | pass | model 65%, market 54% | variance | role/lineup | logged as a PASS: no money on it; reviewed for calibration |
| 3876 | Jalen Brunson reb over 3.0 | 2.0 | 0.5471 (Medium) | pass | model 58%, market 54% | variance | role/lineup | root leg of a 2-leg script loss: #3876, #3877; logged as a PASS: no money on it; reviewed for calibration |
| 3877 | Kingston Flemings reb over 2.5 | 2.0 | 0.5428 (Medium) | pass | model 59%, market 53% | correlated | variance | same game script as #3876 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3881 | Jrue Holiday tpm over 2.5 | 2.0 | 0.5452 (Medium) | pass | model 58%, market 52% | variance | variance | root leg of a 3-leg script loss: #3881, #3882, #3894; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3882 | Trey Murphy III ast under 2.5 | 3.0 | 0.5413 (Medium) | pass | model 53%, market 51% | correlated | role/lineup | same game script as #3881 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3883 | Ja'Kobe Walter pts under 13.5 | 15.0 | 0.5575 (Low) | pass | model 54%, market 53% | variance | role/lineup | logged as a PASS: no money on it; reviewed for calibration |
| 3884 | Brook Lopez pra under 19.5 | 23.0 | 0.5532 (Medium) | pass | model 58%, market 52% | variance | role/lineup | root leg of a 5-leg script loss: #3884, #3885, #3890, #3896, #3905; logged as a PASS: no money on it; reviewed for calibration |
| 3885 | Kris Dunn pts under 5.5 | 9.0 | 0.5618 (Medium) | lean | model 52%, market 55% | correlated | variance | same game script as #3884 (variance); own read: variance |
| 3890 | Keaton Wagler pra over 12.5 | 10.0 | 0.4143 (Low) | pass | model 54%, market 50% (against) | correlated | variance | same game script as #3884 (variance); own read: variance; we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3891 | Kris Murray pa under 8.5 | 18.0 | 0.4882 (Low) | pass | model 66%, market 52% | correlated | correlated | same game script as #3860 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3893 | Bones Hyland reb under 2.5 | 4.0 | 0.4557 (Low) | pass | model 57%, market 53% | variance | variance | root leg of a 4-leg script loss: #3893, #3898, #3909, #3911; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3894 | Scoot Henderson pra under 20.5 | 29.0 | 0.5029 (Low) | pass | model 42% (against), market 50% (against) | correlated | role/lineup | same game script as #3881 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3896 | Draymond Green pr under 10.5 | 11.0 | 0.5323 (Low) | pass | model 62%, market 53% | correlated | variance | same game script as #3884 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3897 | Ziaire Williams pa over 6.5 | 5.0 | 0.5016 (Low) | pass | model 57%, market 53% | correlated | variance | same game script as #3860 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3898 | Ayo Dosunmu ra under 9.5 | 12.0 | 0.4513 (Low) | pass | model 54%, market 47% (against) | correlated | variance | same game script as #3893 (variance); own read: model bias; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3905 | Brook Lopez ra under 7.5 | 9.0 | 0.5261 (Low) | pass | model 59%, market 55% | correlated | correlated | same game script as #3884 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3906 | Austin Reaves ast under 4.5 | 6.0 | 0.5212 (Low) | pass | model 62%, market 52% | correlated | role/lineup | same game script as #3860 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3909 | Darius Acuff Jr. pr under 28.5 | 37.0 | 0.5152 (Low) | pass | model 54%, market 50% | correlated | variance | same game script as #3893 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3911 | Jaden McDaniels ast over 3.5 | 2.0 | 0.5081 (Low) | pass | model 63%, market 51% | correlated | role/lineup | same game script as #3893 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3913 | Valeri Nichushkin nhl_sog under 1.5 | 3.0 | 0.5091 (Low) | pass | model 43% (against) | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 3914 | Viggo Bjorck nhl_sog under 1.5 | 3.0 | 0.5525 (Low) | pass | model 64% | variance | **untagged** | root leg of a 2-leg script loss: #3914, #3915; logged as a PASS: no money on it; reviewed for calibration |
| 3915 | Kyle Connor nhl_goals over 0.5 | 0.0 | 0.5129 (Low) | pass | model 55%, market 50% | correlated | **untagged** | same game script as #3914 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3917 | Jake DeBrusk nhl_sog over 2.0 | 1.0 | 0.5843 (Medium) | pass | model 61%, market 60% | variance | variance | root leg of a 6-leg script loss: #3917, #3918, #3920, #3921, #3922, #3924; logged as a PASS: no money on it; reviewed for calibration |
| 3918 | Casey Mittelstadt nhl_points over 0.5 | 0.0 | 0.6176 (Medium) | lean | model 55%, market 55% | correlated | variance | same game script as #3917 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 3920 | Charlie McAvoy nhl_assists under 0.5 | 1.0 | 0.3499 (Low) | pass | model 47% (against), market 43% (against) | correlated | variance | same game script as #3917 (variance); own read: variance; we priced this side at 35%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3921 | Drew O'Connor nhl_sog under 1.5 | 2.0 | 0.5497 (Low) | pass | model 61%, market 51% | correlated | role/lineup | same game script as #3917 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3922 | Pavel Zacha nhl_pm under 0.5 | 1.0 | 0.6027 (Low) | pass | model 57% | correlated | variance | same game script as #3917 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3924 | Elias Lindholm nhl_fow over 11.0 | 3.0 | 0.5143 (Low) | pass | model 67% | correlated | role/lineup | same game script as #3917 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #3849: D. White 14-5-5 = 24 in 27 min (28.3 projected) in a 21-point BOS loss. Minutes held. Variance.
- #3850: Champagnie played 30 min vs 25.4 projected and grabbed 10 rebounds (14-10-0 = 24): minutes +4.6 on an under.
- #3851: Harper 21 pts on 3-of-5 threes in 27 min (24.9 projected) off the bench. Mostly rate. Variance.
- #3852: Same D. White game as #3849 (14 pts vs 12.5).
- #3854: Queta 12 pts in only 21 min (26.1 projected). Fewer minutes, efficient. Variance.
- #3855: Same Champagnie game as #3850 (14 pts vs 9.5).
- #3856: Hauser (model list, top Medium) played 27 min vs 22.6 projected and scored 8 vs 7.0 on 2-of-6 threes: minutes +4.4 in a 21-point loss tipped it.
- #3857: Castle 9 assists in 31 min (28.1 projected). Rate, not volume. Variance.
- #3858: P. George 1-of-5 from three in 26 min on the over. Variance.
- #3860: Wells (model list) 13-4-1 = 18 in 27 min (23.1 projected): +3.9 min helped, mostly a normal night. Variance.
- #3866: K. Murray played 33 min vs 22.4 projected (3 assists vs 1.5): minutes +10.6 on an under.
- #3868: K. George played 39 min vs 31.0 projected and made 7 of 12 threes (32 pts): minutes +8 on an under.
- #3870: Jalen Green 15 pts vs 14.5 in 24 min (27.5 projected): missed by half a point on fewer minutes. Variance.
- #3874: Javonte Green played 18 min vs 26.1 projected on an over (9 + 1 = 10): minutes -8.
- #3876: Brunson played 31 min vs 35.9 projected in NY's 24-point loss, 2 rebounds on the over: blowout minutes.
- #3877: Flemings 2 rebounds in 30 min (24.7 projected) on the over. Got the minutes, not the boards. Variance.
- #3881: Holiday 2-of-9 from three on the over. Attempts there, makes not. Variance.
- #3882: Murphy III played 35 min vs 26.5 projected (30 pts, 3 ast vs 2.5): minutes +8.5 on an under.
- #3883: Walter played 36 min vs 30.8 projected (15 pts vs 13.5): minutes +5.2 on an under.
- #3884: Lopez played 28 min vs 23.3 projected (14-6-3 = 23): minutes +4.7 on an under.
- #3885: Dunn (model list) 9 pts in 21 min (21.1 projected), 4-of-5 shooting. Minutes held, efficient night. Variance.
- #3890: Wagler 4-2-4 = 10 in 19 min on the over, priced at 41%. Variance.
- #3891: Same K. Murray game as #3866 (15 pts + 3 ast = 18): history-list leg, same minutes cause.
- #3893: Hyland 4 rebounds in 24 min (25.1 projected), priced at 46%. Variance.
- #3894: Henderson played 34 min vs 29.4 projected off the bench (20-5-4 = 29): minutes +4.6 on an under.
- #3896: Draymond 6 + 5 = 11 vs 10.5 in 26 min (23.1 projected): missed by half a point. Variance.
- #3897: Z. Williams 5 pts + 0 ast in 20 min (18.6 projected) on the over. Variance.
- #3898: Dosunmu 6 reb + 6 ast = 12 in 38 min (35.1 projected), priced at 45%. Variance.
- #3905: Same Lopez game as #3884 (6 reb + 3 ast = 9): likely-list leg, same minutes cause.
- #3906: Reaves played 37 min vs 28.9 projected (6 ast vs 4.5): minutes +8.1. The L28 WARN (projected 30 vs 35 in last 5) was right.
- #3909: Acuff 31 pts + 6 reb = 37 in 38 min (35.7 projected). Minutes held, big scoring night. Variance.
- #3911: McDaniels played 29 min vs 35.4 projected in MIN's 18-point win, 2 assists on the over: blowout minutes.
- #3917: DeBrusk 1 shot in 19:18 with 7:20 on the power play (17.4 projected) on the over. Variance.
- #3918: Mittelstadt (model list, Medium) 3 shots, 0 points in 17:59 (16.4 projected) in a 4-3 win. Variance.
- #3920: McAvoy 1 assist on the under side priced at 35% (the published over 0.5 assists won). Variance.
- #3921: O'Connor played 19:37 vs 15.3 projected with 4:26 on the power play, 2 shots vs 1.5: ice time +4.3 on an under.
- #3922: Zacha +1 (a goal and an assist) in a 4-3 BOS win. Variance.
- #3924: Lindholm played only 5:37 (18.6 projected) and took 4 faceoffs on an over 11: left the game early.

Detail from the feeds:
- #3913 Valeri Nichushkin: error=HTTPError
- #3914 Viggo Bjorck: error=HTTPError
- #3915 Kyle Connor: error=HTTPError
- #3917 Jake DeBrusk: error=HTTPError
- #3918 Casey Mittelstadt: error=HTTPError
- #3920 Charlie McAvoy: error=HTTPError
- #3921 Drew O'Connor: error=HTTPError
- #3922 Pavel Zacha: error=HTTPError
- #3924 Elias Lindholm: error=HTTPError

## 2026-11-28: 55 losses from 18 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 3739 | Trae Young pra under 27.5 | 29.0 | 0.6031 (Medium) | pass | model 56%, market 58% | variance | variance | root leg of a 9-leg script loss: #3739, #3741, #3748, #3749, #3752, #3754, #3758, #3759, #3797; logged as a PASS: no money on it; reviewed for calibration |
| 3741 | Trae Young pa under 25.5 | 26.0 | 0.5578 (Medium) | pass | model 57%, market 61% | correlated | correlated | same game script as #3739 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3748 | Trae Young pr under 19.5 | 22.0 | 0.5808 (Medium) | pass | model 57%, market 58% | correlated | correlated | same game script as #3739 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3749 | Tristan da Silva pr under 18.5 | 26.0 | 0.6293 (Medium) | pass | model 57%, market 64% | correlated | variance | same game script as #3739 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3752 | Trae Young pts under 16.5 | 19.0 | 0.5959 (Medium) | pass | model 54%, market 58% | correlated | correlated | same game script as #3739 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3754 | Tristan da Silva pts under 13.5 | 22.0 | 0.6153 (Medium) | pass | model 52%, market 62% | correlated | correlated | same game script as #3739 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3758 | Bilal Coulibaly pts under 7.5 | 15.0 | 0.5537 (Medium) | pass | model 55%, market 52% | correlated | variance | same game script as #3739 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3759 | Franz Wagner reb over 6.5 | 4.0 | 0.5464 (Medium) | pass | model 55%, market 55% | correlated | role/lineup | same game script as #3739 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3761 | Michael Porter Jr. pra under 27.5 | 33.0 | 0.5425 (Medium) | pass | model 55%, market 50% | variance | role/lineup | root leg of a 6-leg script loss: #3761, #3762, #3763, #3766, #3796, #3798; logged as a PASS: no money on it; reviewed for calibration |
| 3762 | Coby White pra under 25.5 | 44.0 | 0.5433 (Medium) | pass | model 56%, market 50% | correlated | role/lineup | same game script as #3761 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3763 | Julius Randle pts under 20.0 | 28.0 | 0.5409 (Medium) | pass | model 49% (against), market 52% | correlated | variance | same game script as #3761 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3766 | Mikel Brown Jr. ast under 3.5 | 5.0 | 0.5622 (Medium) | pass | model 56%, market 53% | correlated | variance | same game script as #3761 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3767 | Matas Buzelis pra under 25.5 | 29.0 | 0.5468 (Medium) | pass | model 56%, market 51% | variance | role/lineup | root leg of a 5-leg script loss: #3767, #3770, #3788, #3790, #3791; logged as a PASS: no money on it; reviewed for calibration |
| 3770 | Buddy Hield pts under 14.5 | 19.0 | 0.5515 (Medium) | pass | model 57%, market 52% | correlated | role/lineup | same game script as #3767 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3773 | Ajay Mitchell pra under 26.5 | 34.0 | 0.5526 (Medium) | pass | model 53%, market 52% | variance | role/lineup | root leg of a 7-leg script loss: #3773, #3774, #3776, #3778, #3780, #3787, #3792; logged as a PASS: no money on it; reviewed for calibration |
| 3774 | Ajay Mitchell pts under 18.5 | 24.0 | 0.5587 (Medium) | pass | model 55%, market 53% | correlated | correlated | same game script as #3773 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3776 | Micah Peavy pra under 12.5 | 16.0 | 0.5604 (Medium) | pass | model 57%, market 52% | correlated | variance | same game script as #3773 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3778 | Shai Gilgeous-Alexander ast under 5.5 | 8.0 | 0.561 (Medium) | lean | model 56%, market 53% | correlated | variance | same game script as #3773 (variance); own read: variance |
| 3780 | Ryan Rollins reb over 4.5 | 4.0 | 0.5478 (Medium) | pass | model 61%, market 53% | correlated | variance | same game script as #3773 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3781 | Amen Thompson pra under 26.5 | 30.0 | 0.5476 (Medium) | pass | model 52%, market 52% | variance | variance | root leg of a 5-leg script loss: #3781, #3782, #3783, #3784, #3794; logged as a PASS: no money on it; reviewed for calibration |
| 3782 | Jabari Smith Jr. pra under 22.5 | 23.0 | 0.5535 (Medium) | pass | model 54%, market 52% | correlated | variance | same game script as #3781 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3783 | Tyrese Maxey ast under 6.0 | 7.0 | 0.5445 (Medium) | pass | model 51%, market 52% | correlated | variance | same game script as #3781 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3784 | VJ Edgecombe ast under 5.0 | 7.0 | 0.5726 (Medium) | pass | model 53%, market 55% | correlated | variance | same game script as #3781 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3787 | Ryan Rollins pra under 27.5 | 38.0 | 0.5139 (Low) | pass | model 52%, market 48% (against) | correlated | role/lineup | same game script as #3773 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3788 | Tre Jones pra under 23.5 | 29.0 | 0.5133 (Low) | pass | model 73%, market 51% | correlated | role/lineup | same game script as #3767 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3790 | Buddy Hield pa under 17.5 | 27.0 | 0.4738 (Low) | pass | model 56%, market 51% | correlated | correlated | same game script as #3767 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3791 | Ivica Zubac pa under 16.5 | 18.0 | 0.4692 (Low) | pass | model 58%, market 50% | correlated | role/lineup | same game script as #3767 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3792 | Kel'el Ware pts under 13.5 | 30.0 | 0.5334 (Low) | pass | model 49% (against), market 51% | correlated | variance | same game script as #3773 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3794 | Kentavious Caldwell-Pope pa under 10.5 | 18.0 | 0.4611 (Low) | pass | model 61%, market 48% (against) | correlated | variance | same game script as #3781 (variance); own read: model bias; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3796 | Christian Anderson Jr. pra under 12.5 | 15.0 | 0.5137 (Low) | pass | model 40% (against), market 51% | correlated | variance | same game script as #3761 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3797 | Jevon Carter pra under 9.5 | 25.0 | 0.5261 (Low) | pass | model 49% (against) | correlated | role/lineup | same game script as #3739 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3798 | Danny Wolf pr over 11.5 | 5.0 | 0.5183 (Low) | pass | model 64%, market 52% | correlated | variance | same game script as #3761 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3800 | Kevin Fiala nhl_sog under 2.0 | 4.0 | 0.6133 (Medium) | lean | model 71%, market 57% | variance | variance | root leg of a 2-leg script loss: #3800, #3815 |
| 3805 | Dylan Cozens nhl_sog under 2.0 | 3.0 | 0.6165 (Medium) | lean | model 62%, market 60% | variance | variance |  |
| 3810 | Logan Cooley nhl_sog under 2.0 | 4.0 | 0.6064 (Medium) | lean | model 71%, market 56% | variance | variance | root leg of a 2-leg script loss: #3810, #3817 |
| 3813 | Shea Theodore nhl_points under 0.5 | 1.0 | 0.5743 (Low) | pass | model 72%, market 50% | variance | variance | root leg of a 2-leg script loss: #3813, #3826; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3814 | Ryan McDonagh nhl_blocks under 1.5 | 2.0 | 0.4691 (Low) | pass | model 60%, market 51% | variance | variance | root leg of a 2-leg script loss: #3814, #3825; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3815 | Jackson LaCombe nhl_points over 0.5 | 0.0 | 0.5834 (Low) | pass | model 45% (against), market 55% | correlated | variance | same game script as #3800 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3817 | Clayton Keller nhl_assists over 0.5 | 0.0 | 0.5324 (Low) | pass | model 43% (against), market 53% | correlated | variance | same game script as #3810 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3819 | Mathew Barzal nhl_assists under 0.5 | 1.0 | 0.4173 (Low) | pass | model 64%, market 45% (against) | model bias | variance | root leg of a 2-leg script loss: #3819, #3836; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3820 | Ross Johnston nhl_hits over 3.5 | 1.0 | 0.5039 (Low) | pass | model 43% (against) | variance | variance | root leg of a 2-leg script loss: #3820, #3834; logged as a PASS: no money on it; reviewed for calibration |
| 3821 | Sidney Crosby nhl_assists under 0.5 | 1.0 | 0.47 (Low) | pass | model 67%, market 51% | variance | variance | root leg of a 3-leg script loss: #3821, #3827, #3835; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3825 | Zemgus Girgensons nhl_hits under 3.0 | 4.0 | 0.5805 (Low) | pass | model 74% | correlated | role/lineup | same game script as #3814 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3826 | Ivan Barbashev nhl_hits under 2.0 | 4.0 | 0.5776 (Low) | pass | model 73% | correlated | role/lineup | same game script as #3813 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3827 | Sidney Crosby nhl_toi under 19.75 | 22.0 | 0.576 (Low) | pass | model 70% | correlated | role/lineup | same game script as #3821 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3829 | Vasily Podkolzin nhl_hits over 3.0 | 2.0 | 0.5675 (Low) | pass | model 73% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 3833 | Morgan Frost nhl_sog under 1.5 | 3.0 | 0.5367 (Low) | pass | model 62% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 3834 | Philip Broberg nhl_sog over 1.5 | 0.0 | 0.5321 (Low) | pass | model 61%, market 55% | correlated | variance | same game script as #3820 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3835 | John Tavares nhl_hits over 0.5 | 0.0 | 0.5295 (Low) | pass | model 55% | correlated | variance | same game script as #3821 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3836 | Matthew Schaefer nhl_toi over 26.5 | 23.97 | 0.5254 (Low) | pass | model 67% | correlated | role/lineup | same game script as #3819 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3838 | Jack Hughes nhl_toi over 20.25 | 20.08 | 0.5242 (Low) | pass | model 66% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3843 | J.T. Compher nhl_blocks under 0.5 | 1.0 | 0.4645 (Low) | pass | model 62% | variance | variance | root leg of a 2-leg script loss: #3843, #3844; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3844 | Marco Kasper nhl_blocks under 0.5 | 1.0 | 0.4516 (Low) | pass | model 56% | correlated | correlated | same game script as #3843 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3846 | Tristan Schoolkate tennis_games under 23.0 | 32.0 | 0.5587 (Low) | pass | model 59% | variance | variance | root leg of a 2-leg script loss: #3846, #3847; logged as a PASS: no money on it; reviewed for calibration |
| 3847 | Dane Sweeny tennis_games_won under 12.5 | 16.0 | 0.6072 (Low) | pass | model 59% | correlated | correlated | same game script as #3846 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #3739: Trae Young 19-3-7 = 29 in 31 min (31.5 projected) in a 25-point WSH loss, 4-of-6 from three. Minutes held, efficient night. Variance.
- #3741: Same Trae Young game as #3739 (19 pts + 7 ast = 26 vs 25.5).
- #3748: Same Trae Young game as #3739 (19 + 3 = 22).
- #3749: Da Silva 22 pts on 6-of-11 threes in 27 min (29.7 projected) off the bench. Fewer minutes, hot shooting. Variance.
- #3752: Same Trae Young game as #3739 (19 pts vs 16.5): four unders on one player, one cause.
- #3754: Same da Silva game as #3749.
- #3758: Coulibaly 15 pts on 4-of-10 threes in 27 min (24.3 projected). Mostly shooting, +2.7 min. Variance.
- #3759: F. Wagner played 30 min vs 35.7 projected in ORL's 25-point win and had 4 rebounds on the over: blowout minutes.
- #3761: Porter Jr. played 37 min vs 31.2 projected (23-7-3 = 33) in a 2-point game: minutes +5.8 on an under.
- #3762: Coby White played 31 min vs 22.6 projected and scored 37 (withdrawn before tip: line moved). Minutes +8.4.
- #3763: Randle 28 pts in 35 min (33.7 projected) on 3-of-5 threes. Minutes held, scoring night. Variance.
- #3766: Brown Jr. 5 assists in 26 min (25.0 projected). Rate, not volume. Variance.
- #3767: Buzelis played 35 min vs 28.3 projected (22-7-0 = 29): minutes +6.7 on an under.
- #3770: Hield played 32 min vs 25.1 projected (19 pts, 8 ast): minutes +6.9 on an under.
- #3773: Ajay Mitchell played 33 min vs 28.5 projected (24-4-6 = 34): minutes +4.5 on an under.
- #3774: Same Ajay Mitchell game as #3773 (24 pts).
- #3776: Peavy 9 rebounds in 24 min (22.4 projected): a rebounding night. Variance.
- #3778: Gilgeous-Alexander 8 assists in 35 min (33.6 projected), model-list leg. Minutes held, assist rate high. Variance.
- #3780: Rollins 4 rebounds in 38 min on the over: got the minutes, not the boards. Variance.
- #3781: A. Thompson 20-5-5 = 30 in 26 min (30.0 projected) in HOU's 38-point win. Fewer minutes, still over. Variance.
- #3782: J. Smith Jr. 17 + 6 = 23 vs 22.5 in 27 min (29.7 projected): missed by half a point. Variance.
- #3783: Maxey 7 assists in only 26 min (35.3 projected) in a 38-point loss. Rate, not volume. Variance.
- #3784: Edgecombe 7 assists in 31 min (37.2 projected). Rate, not volume. Variance.
- #3787: Rollins played 38 min vs 29.7 projected and made 7 of 12 threes (28-4-6 = 38): minutes +8.3 on an under. He was 18/18 under before tonight; the minutes jump broke it.
- #3788: Tre Jones played 36 min vs 19.6 projected (19 pts, 8 ast = 29): minutes +16.4, the biggest miss of the night.
- #3790: Same Hield game as #3770 (19 pts + 8 ast = 27): history-list leg, same minutes cause.
- #3791: Zubac played 34 min vs 25.5 projected (14 pts + 4 ast = 18): minutes +8.5 on an under.
- #3792: Ware 30 pts and 13 reb off the bench in 31 min (26.3 projected): +4.7 min but mostly a scoring explosion. Variance.
- #3794: Caldwell-Pope 14 pts + 4 ast = 18 in 25 min (30.3 projected), 2-of-2 from three. Fewer minutes, efficient night. Variance.
- #3796: C. Anderson Jr. 8 assists in 17 min (21.3 projected): fewer minutes, high assist rate. Variance.
- #3797: J. Carter played 26 min vs 18.1 projected and scored 17 on 5-of-7 threes (withdrawn before tip). Minutes +7.9.
- #3798: Wolf 3 pts + 2 reb in 24 min (24.8 projected) on the over. Minutes held, no production. Variance.
- #3800: Fiala 4 shots (1 goal) in 16:51 (15.4 projected), Medium likely-list leg. Ice time near projection. Variance.
- #3805: Cozens 3 shots in 16:42 (17.7 projected), model-list leg. Fewer minutes, more shots. Variance.
- #3810: Cooley 4 shots and 2 goals in 17:47 (19.3 projected). Fewer minutes, more shots. Variance.
- #3813: Theodore 1 assist in VGK's 6-2 win, 24:41 with 5:26 on the power play (23.0 projected). Variance.
- #3814: McDonagh 2 blocks in 20:13, priced at 47% for this side. Variance.
- #3815: LaCombe 0 points in 28:14 (24.1 projected) on the over. More ice time, no points. Variance.
- #3817: Keller 0 assists in 18:20 (19.6 projected) on the over. Variance.
- #3819: Barzal 1 assist in 18:45, priced at 42% for this side. Variance.
- #3820: R. Johnston 1 hit in 10:09 on the over 3.5. Variance.
- #3821: Crosby 1 assist in 22:00, priced at 47% for this side. Variance.
- #3825: Girgensons played 17:55 vs 13.3 projected and had 4 hits vs 3.0: ice time +4.6 on a hits under.
- #3826: Barbashev played 17:18 vs 13.2 projected and had 4 hits vs 2.0: ice time +4.1 on a hits under.
- #3827: Crosby played 22:00 vs 18.7 projected on a time-on-ice under 19.75: ice time +3.3.
- #3829: Podkolzin 2 hits in 23:25 (21.0 projected) on the over. Variance.
- #3833: Frost 3 shots in 14:08 (13.7 projected). Ice time held. Variance.
- #3834: Broberg 0 shots in 23:41 (27.5 projected) on the over. Fewer minutes, no shots. Variance.
- #3835: Tavares 0 hits in 15:11 on the over 0.5 (he scored a goal and an assist). Variance.
- #3836: Schaefer played 23:58 vs 27.6 projected on a time-on-ice over 26.5. Ice time -3.6.
- #3838: J. Hughes 20:05 vs 20.25: missed the time-on-ice over by 10 seconds. Variance.
- #3843: Compher 1 block in 15:41, priced at 46% for this side. Variance.
- #3844: Kasper 1 block in 13:15 in the same DET game as #3843; priced at 45%.
- #3846: Schoolkate and Sweeny's Playford final went 32 games (three sets) vs the 23.0 under. Third straight Playford games under lost to a deciding set.
- #3847: Same final as #3846: Sweeny won 16 games because it went three sets.

Detail from the feeds:
- #3800 Kevin Fiala: error=HTTPError
- #3805 Dylan Cozens: error=HTTPError
- #3810 Logan Cooley: error=HTTPError
- #3813 Shea Theodore: error=HTTPError
- #3814 Ryan McDonagh: error=HTTPError
- #3815 Jackson LaCombe: error=HTTPError
- #3817 Clayton Keller: error=HTTPError
- #3819 Mathew Barzal: error=HTTPError
- #3820 Ross Johnston: error=HTTPError
- #3821 Sidney Crosby: error=HTTPError
- #3825 Zemgus Girgensons: error=HTTPError
- #3826 Ivan Barbashev: error=HTTPError
- #3827 Sidney Crosby: error=HTTPError
- #3829 Vasily Podkolzin: error=HTTPError
- #3833 Morgan Frost: error=HTTPError
- #3834 Philip Broberg: error=HTTPError
- #3835 John Tavares: error=HTTPError
- #3836 Matthew Schaefer: error=HTTPError
- #3838 Jack Hughes: error=HTTPError
- #3843 J.T. Compher: error=HTTPError
- #3844 Marco Kasper: error=HTTPError

## 2026-11-27: 50 losses from 20 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 3613 | Mikal Bridges pra under 19.5 | 24.0 | 0.5496 (Medium) | pass | model 51%, market 52% | variance | variance | root leg of a 3-leg script loss: #3613, #3616, #3678; logged as a PASS: no money on it; reviewed for calibration |
| 3616 | Josh Hart ast under 5.5 | 8.0 | 0.5791 (Medium) | lean | model 59%, market 53% | correlated | variance | same game script as #3613 (variance); own read: variance |
| 3619 | Mikel Brown Jr. pra under 20.5 | 25.0 | 0.5439 (Medium) | pass | model 57%, market 50% | variance | variance | root leg of a 3-leg script loss: #3619, #3621, #3674; logged as a PASS: no money on it; reviewed for calibration |
| 3621 | Julius Randle ast under 4.5 | 5.0 | 0.5527 (Medium) | pass | model 51%, market 52% | correlated | correlated | same game script as #3619 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3623 | Jaime Jaquez Jr. pra under 20.5 | 30.0 | 0.5428 (Medium) | pass | model 54%, market 51% | variance | role/lineup | root leg of a 4-leg script loss: #3623, #3624, #3626, #3675; logged as a PASS: no money on it; reviewed for calibration |
| 3624 | Myles Turner pra under 16.5 | 20.0 | 0.5541 (Medium) | pass | model 55%, market 52% | correlated | role/lineup | same game script as #3623 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3626 | Tyler Herro tpm over 2.5 | 2.0 | 0.5611 (Medium) | pass | model 54%, market 53% | correlated | variance | same game script as #3623 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3631 | Tyrese Maxey ast under 5.5 | 6.0 | 0.5475 (Medium) | pass | model 52%, market 51% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3632 | Jalen Johnson pra under 34.5 | 39.0 | 0.5491 (Medium) | pass | model 53%, market 52% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 3640 | Bones Hyland pra under 21.5 | 24.0 | 0.5519 (Medium) | pass | model 58%, market 51% | variance | role/lineup | root leg of a 6-leg script loss: #3640, #3641, #3643, #3670, #3671, #3672; logged as a PASS: no money on it; reviewed for calibration |
| 3641 | Ayo Dosunmu ra under 10.0 | 12.0 | 0.5713 (Medium) | lean | model 60%, market 60% | correlated | variance | same game script as #3640 (variance); own read: variance |
| 3643 | Jonathan Kuminga ast over 2.5 | 1.0 | 0.5411 (Medium) | pass | model 68%, market 54% | correlated | variance | same game script as #3640 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3645 | Cooper Flagg ra under 13.5 | 15.0 | 0.5454 (Medium) | pass | model 70%, market 55% | variance | role/lineup | root leg of a 4-leg script loss: #3645, #3647, #3685, #3694; logged as a PASS: no money on it; reviewed for calibration |
| 3647 | Miles Bridges tpm over 1.5 | 1.0 | 0.5405 (Medium) | pass | model 49% (against), market 51% | correlated | variance | same game script as #3645 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3649 | De'Anthony Melton pr under 15.5 | 24.0 | 0.5449 (Medium) | pass | model 66%, market 55% | variance | role/lineup | root leg of a 2-leg script loss: #3649, #3669; logged as a PASS: no money on it; reviewed for calibration |
| 3651 | Yves Missi pra under 16.5 | 18.0 | 0.5488 (Medium) | pass | model 57%, market 51% | variance | role/lineup | root leg of a 5-leg script loss: #3651, #3654, #3668, #3688, #3692; logged as a PASS: no money on it; reviewed for calibration |
| 3654 | Kris Dunn tpm over 0.5 | 0.0 | 0.5509 (Medium) | pass | model 52%, market 52% | correlated | variance | same game script as #3651 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3658 | Julian Champagnie tpm over 2.5 | 1.0 | 0.544 (Medium) | pass | model 50%, market 52% | variance | opportunity | root leg of a 2-leg script loss: #3658, #3679; logged as a PASS: no money on it; reviewed for calibration |
| 3660 | Keyonte George pra under 31.5 | 33.0 | 0.5407 (Medium) | pass | model 50% (against), market 52% | variance | role/lineup | root leg of a 4-leg script loss: #3660, #3663, #3666, #3693; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3663 | Christian Braun pra under 19.5 | 31.0 | 0.5426 (Medium) | pass | model 50%, market 52% | correlated | variance | same game script as #3660 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3666 | Spencer Jones tpm over 0.5 | 0.0 | 0.5545 (Medium) | pass | model 57%, market 51% | correlated | variance | same game script as #3660 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3668 | Darius Garland ast under 7.0 | 9.0 | 0.5681 (Medium) | lean | model 54%, market 53% | correlated | variance | same game script as #3651 (variance); own read: variance |
| 3669 | Scoot Henderson pra under 20.5 | 31.0 | 0.5248 (Low) | pass | model 51%, market 49% (against) | correlated | variance | same game script as #3649 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3670 | Terrence Shannon Jr. pra under 23.5 | 24.0 | 0.4704 (Low) | pass | model 56%, market 47% (against) | correlated | variance | same game script as #3640 (variance); own read: model bias; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3671 | Kris Murray ast under 1.5 | 2.0 | 0.5302 (Low) | pass | model 68%, market 53% | correlated | role/lineup | same game script as #3640 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3672 | Bones Hyland pr under 16.5 | 20.0 | 0.5176 (Low) | pass | model 57%, market 50% | correlated | correlated | same game script as #3640 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3674 | Allen Graves pra under 16.5 | 19.0 | 0.5233 (Low) | pass | model 54%, market 48% (against) | correlated | role/lineup | same game script as #3619 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3675 | Javonte Green reb under 3.5 | 11.0 | 0.4428 (Low) | pass | model 50%, market 52% | correlated | variance | same game script as #3623 (variance); own read: variance; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3678 | Josh Hart ra under 14.5 | 17.0 | 0.4909 (Low) | pass | model 62%, market 50% (against) | correlated | correlated | same game script as #3613 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3679 | Ziaire Williams pra over 9.5 | 5.0 | 0.431 (Low) | pass | model 60% | correlated | role/lineup | same game script as #3658 (variance); own read: variance; we priced this side at 43%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3685 | Cooper Flagg pa under 32.5 | 42.0 | 0.5192 (Low) | pass | model 75%, market 52% | correlated | correlated | same game script as #3645 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3688 | Herbert Jones pr under 10.5 | 13.0 | 0.5087 (Low) | pass | model 62%, market 51% | correlated | role/lineup | same game script as #3651 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3692 | Zion Williamson pra under 30.5 | 37.0 | 0.501 (Low) | pass | model 65%, market 50% | correlated | variance | same game script as #3651 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3693 | Darryn Peterson pr under 21.5 | 25.0 | 0.5 (Low) | pass | model 67%, market 50% (against) | correlated | role/lineup | same game script as #3660 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3694 | Naji Marshall pr under 14.5 | 16.0 | 0.5 (Low) | pass | model 60%, market 50% (against) | correlated | role/lineup | same game script as #3645 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3695 | Nicolas Roy nhl_sog under 1.5 | 2.0 | 0.5758 (Low) | pass | model 62%, market 55% | variance | variance | root leg of a 3-leg script loss: #3695, #3705, #3722; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3699 | Ryan McLeod nhl_points under 0.5 | 1.0 | 0.6 (Medium) | lean | model 70%, market 54% | variance | role/lineup | root leg of a 3-leg script loss: #3699, #3713, #3725; closest possible loss (missed by the minimum) |
| 3701 | Will Smith nhl_points under 0.5 | 1.0 | 0.5731 (Low) | pass | model 58%, market 53% | variance | **untagged** | root leg of a 2-leg script loss: #3701, #3731; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3705 | Brock Faber nhl_blocks under 1.5 | 2.0 | 0.4469 (Low) | pass | model 58%, market 50% (against) | correlated | variance | same game script as #3695 (variance); own read: model bias; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3706 | Artemi Panarin nhl_sog over 2.5 | 2.0 | 0.4734 (Low) | pass | model 50% (against), market 50% (against) | variance | variance | we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3713 | Josh Doan nhl_points under 0.5 | 1.0 | 0.5701 (Low) | pass | model 63%, market 52% | correlated | correlated | same game script as #3699 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3716 | Cole Smith nhl_hits under 2.5 | 9.0 | 0.5157 (Low) | pass | model 50% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 3722 | Brock Faber nhl_points under 0.5 | 1.0 | 0.5436 (Low) | pass | model 58%, market 50% (against) | correlated | variance | same game script as #3695 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3723 | Matty Beniers nhl_fow under 8.0 | 13.0 | 0.5371 (Low) | pass | model 62% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 3725 | Rickard Rakell nhl_sog over 2.5 | 0.0 | 0.5064 (Low) | pass | model 55%, market 53% | correlated | variance | same game script as #3699 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3729 | Juraj Slafkovský nhl_points under 0.5 | 1.0 | 0.5417 (Low) | pass | model 56% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3730 | Jack Hughes nhl_sog under 3.5 | 7.0 | 0.5118 (Low) | pass | model 48% (against) | variance | **untagged** | root leg of a 2-leg script loss: #3730, #3732; logged as a PASS: no money on it; reviewed for calibration |
| 3731 | Nazem Kadri nhl_points over 0.5 | 0.0 | 0.555 (Low) | pass | model 44% (against), market 52% | correlated | **untagged** | same game script as #3701 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3732 | Dawson Mercer nhl_sog over 1.5 | 0.0 | 0.4431 (Low) | pass | model 44% (against), market 47% (against) | correlated | **untagged** | same game script as #3730 (variance); own read: variance; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3736 | Tristan Schoolkate tennis_games under 22.5 | 27.0 | 0.5503 (Low) | pass | model 58% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #3613: Bridges 16-6-2 = 24 in 34 min (31.9 projected) in a 3-point NY loss: minutes close to projection, scored at his normal rate. Variance.
- #3616: Hart 8 assists in 32 min (34.5 projected): fewer minutes than projected, more assists. Rate, not volume. Variance.
- #3619: Brown Jr. 21 pts on 4-of-6 threes in 25 min (26.8 projected), TOR won by 24. Hot shooting on normal minutes. Variance.
- #3621: Randle 5 assists in 31 min (34.6 projected), missed by one in the BKN blowout. Same script as #3619.
- #3623: Jaquez played 35 min vs 25.9 projected (16-11-3 = 30). Minutes +9 over projection on an under: the recurring minutes gap.
- #3624: Turner 29 min vs 24.3 projected, 12 rebounds: under lost on extra minutes (+4.7).
- #3626: Herro took only 4 threes (2 made) in 35 min. Volume of attempts low; variance on the over.
- #3631: Maxey 6 assists in 29 min (31.2 projected) in a 24-point PHI win: missed by the minimum. Variance.
- #3632: J. Johnson 24-12-3 = 39 in 36 min (33.1 projected) in a 1-point game: +2.9 min plus a 12-rebound night. Variance.
- #3640: Hyland 28 min off the bench vs 21.3 projected (16-4-4 = 24): minutes +6.7 on an under.
- #3641: Dosunmu 4 reb + 8 ast = 12 in 37 min (36.0 projected): minutes held, assist rate high (27 pts too). Variance.
- #3643: Kuminga 1 assist in 40 min (33.9 projected) on the over: got the minutes, not the assists. Variance.
- #3645: Flagg played 42 min vs 29.0 projected (34-7-8): a 13-minute miss on minutes. The projection was far below his recent workload.
- #3647: M. Bridges 1-of-5 from three on the over: attempts there, makes not. Variance.
- #3649: Melton 27 min vs 21.6 projected, 17-7 on 5-of-10 threes in a 22-point POR win: minutes +5.4 plus hot shooting.
- #3651: Missi played 31 min vs 21.9 projected (2 pts, 12 reb, 4 ast = 18): minutes +9.1 on an under.
- #3654: Dunn 0-of-3 from three in 22 min on the over. Variance.
- #3658: Champagnie took only 2 threes in 31 min (1 made) on an over 2.5: the attempts weren't there.
- #3660: George 38 min vs 31.5 projected (25-4-4 = 33, missed by 1.5) in a 13-point loss: minutes +6.5 on an under.
- #3663: Braun 20-8-3 = 31 in 32 min (31.4 projected): minutes held, big rate night. Variance.
- #3666: S. Jones 0-of-2 from three in 17 min (21.2 projected) on the over. Variance with slightly fewer minutes.
- #3668: Garland 9 assists in 32 min (29.3 projected) in a 1-point game. Rate, not volume. Variance.
- #3669: Henderson 18-6-7 = 31 in 31 min (29.8 projected) off the bench: minutes held, efficient night. Variance.
- #3670: Shannon 14-6-4 = 24 vs 23.5 in 30 min: missed by half a point; priced at 47%. Variance.
- #3671: K. Murray 29 min vs 19.7 projected, 2 assists vs 1.5: minutes +9.3 on an under.
- #3672: Same game and cause as #3640: Hyland's extra 6.7 minutes (16 pts + 4 reb = 20).
- #3674: Graves 33 min vs 25.2 projected (9-9-1 = 19) in TOR's 24-point win: minutes +7.8 on an under.
- #3675: J. Green 11 rebounds in 28 min (25.4 projected) vs a 3.5 line, priced at 44%. Outlier rebounding night. Variance.
- #3678: Same game as #3616: Hart's 9 reb + 8 ast = 17. One cause (his assist night).
- #3679: Z. Williams played 16 min vs 21.8 projected on an over (0 pts): minutes -5.8 sank it.
- #3685: Same as #3645: Flagg's 42 minutes (34 pts + 8 ast = 42).
- #3688: H. Jones played 34 min vs 22.2 projected (7 pts + 6 reb = 13): minutes +11.8. The L28 WARN (projected 23 vs 27 in last 5) pointed this way.
- #3692: Zion 25-7-5 = 37 in 31 min (28.6 projected): +2.4 min and a strong rate. Variance (the L28 WARN flagged 29 vs 33).
- #3693: Peterson 34 min vs 25.8 projected (20 + 5 = 25): minutes +8.2 on an under.
- #3694: Marshall 31 min off the bench vs 21.4 projected (14 pts + 2 reb = 16): minutes +9.6 on an under.
- #3695: Roy 2 shots in 15:40 (15.8 projected): minutes held, missed by one. Variance.
- #3699: McLeod played 19:43 vs 13.3 projected and had an assist in BUF's 6-3 loss: ice time +6.4 on a points under.
- #3705: Faber 2 blocks in 29:10 (26.6 projected), priced at 45% for this side. Variance.
- #3706: Panarin 2 shots in 17:16 (19.7 projected) on the over: fewer minutes, missed by one. Variance.
- #3713: Doan 1 assist in 17:23 (14.5 projected) in the same BUF 6-3 game as #3699.
- #3716: Cole Smith 9 hits in 16:46 (14.8 projected) vs a 2.5 line: an outlier physical night. Variance.
- #3722: Faber 1 assist in 29:10 (26.6 projected) in a 4-3 game. Variance.
- #3723: Beniers won 13 of 19 faceoffs in 21:13 (18.4 projected): more draws and a high win rate. Variance.
- #3725: Rakell 0 shots in 17:28 (20.0 projected) on the over, same BUF-PIT game. Variance.
- #3736: Schoolkate's semifinal vs Jasika went 27 games (a deciding set) vs the 22.5 under. Same third-set risk as Thursday; priced in. Variance.

Detail from the feeds:
- #3695 Nicolas Roy: error=HTTPError
- #3699 Ryan McLeod: error=HTTPError
- #3701 Will Smith: error=HTTPError
- #3705 Brock Faber: error=HTTPError
- #3706 Artemi Panarin: error=HTTPError
- #3713 Josh Doan: error=HTTPError
- #3716 Cole Smith: error=HTTPError
- #3722 Brock Faber: error=HTTPError
- #3723 Matty Beniers: error=HTTPError
- #3725 Rickard Rakell: error=HTTPError
- #3729 Juraj Slafkovský: error=HTTPError
- #3730 Jack Hughes: error=HTTPError
- #3731 Nazem Kadri: error=HTTPError
- #3732 Dawson Mercer: error=HTTPError

## 2026-11-26: 10 losses from 6 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 3591 | Jackson LaCombe nhl_sog under 1.5 | 2.0 | 0.5526 (Low) | pass | model 72% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3594 | Timo Meier nhl_pm under 0.5 | 3.0 | 0.6128 (Low) | pass | model 60% | variance | variance | root leg of a 2-leg script loss: #3594, #3595; logged as a PASS: no money on it; reviewed for calibration |
| 3595 | Jesper Bratt nhl_assists over 0.5 | 0.0 | 0.5147 (Low) | pass | model 47% (against) | correlated | variance | same game script as #3594 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3596 | Jake Neighbours nhl_sog under 1.5 | 2.0 | 0.5248 (Low) | pass | model 60% | variance | **untagged** | root leg of a 2-leg script loss: #3596, #3597; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3597 | Tyler Seguin nhl_sog over 1.5 | 1.0 | 0.4929 (Low) | pass | model 54%, market 52% | correlated | **untagged** | same game script as #3596 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3600 | Kailer Yamamoto nhl_sog over 1.5 | 0.0 | 0.4634 (Low) | pass | model 53%, market 48% (against) | model bias | **untagged** | root leg of a 2-leg script loss: #3600, #3602; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3602 | Clayton Keller nhl_sog under 2.5 | 4.0 | 0.523 (Low) | pass | model 51%, market 52% | correlated | **untagged** | same game script as #3600 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3606 | Dane Sweeny tennis_games under 22.5 | 29.0 | 0.5867 (Low) | pass | model 60% | variance | variance | logged as a PASS: no money on it; reviewed for calibration |
| 3607 | Tristan Schoolkate tennis_games under 21.5 | 34.0 | 0.5883 (Low) | pass | model 60% | variance | variance | root leg of a 2-leg script loss: #3607, #3608; logged as a PASS: no money on it; reviewed for calibration |
| 3608 | Tristan Schoolkate tennis_games_won under 12.5 | 18.0 | 0.5812 (Low) | pass | model 56% | correlated | correlated | same game script as #3607 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #3594: Meier was +3 in NJ's 5-3 win over CGY (1 G, 1 A, 16:37 TOI vs 18.5 projected): on ice for three net even-strength goals. Minutes were below projection, so no volume miss; a +/- under at 0.5 loses to any good night. Pass, no change.
- #3595: Bratt 0 points in a 5-goal NJ game: 16:17 TOI (17.0 projected), 2:27 PP, 0 shots on goal. Volume held; he just wasn't on the scoresheet. Logged at 51% against a 47% model read, so it was a coin flip either way. Pass, no change.
- #3606: Sweeny (1.20 favorite) beat Overbeck 6-4 4-6 6-3 = 29 games. The under needed straight sets; the match went to a decider, about a 1-in-3 event even for a heavy favorite. Tennis games unders are 14-15 vs 54.7% predicted on 29 legs: not enough to call bias; edge learn holds the segment bias.
- #3607: Schoolkate (1.23 favorite) beat Bouzige 5-7 6-3 7-6(5) = 34 games: lost the first set and needed a deciding tiebreak. Same decider cause as #3606; it is already priced (the decider share is in the match simulation), so no new rule. Watch tennis games unders at 40 graded legs.
- #3608: Same match as #3607: Schoolkate won 18 games because the match went 3 sets with a tiebreak. Both unders on one match ride on straight sets; linked legs, one cause.

Detail from the feeds:
- #3591 Jackson LaCombe: error=HTTPError
- #3594 Timo Meier: error=HTTPError
- #3595 Jesper Bratt: error=HTTPError
- #3596 Jake Neighbours: error=HTTPError
- #3597 Tyler Seguin: error=HTTPError
- #3600 Kailer Yamamoto: error=HTTPError
- #3602 Clayton Keller: error=HTTPError

## 2026-11-25: 50 losses from 18 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 3484 | LeBron James pra under 32.5 | 47.0 | 0.59 (Medium) | pass | model 63%, market 55% | variance | role/lineup | root leg of a 8-leg script loss: #3484, #3485, #3486, #3488, #3490, #3491, #3493, #3494; logged as a PASS: no money on it; reviewed for calibration |
| 3485 | LeBron James pr under 25.5 | 35.0 | 0.5444 (Medium) | pass | model 63%, market 54% | correlated | **untagged** | same game script as #3484 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3486 | VJ Edgecombe pra under 24.5 | 29.0 | 0.5785 (Medium) | pass | model 51%, market 56% | correlated | **untagged** | same game script as #3484 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3488 | VJ Edgecombe pr under 20.5 | 24.0 | 0.5411 (Medium) | pass | model 54%, market 54% | correlated | **untagged** | same game script as #3484 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3490 | LeBron James pts under 18.5 | 25.0 | 0.557 (Medium) | pass | model 59%, market 53% | correlated | **untagged** | same game script as #3484 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3491 | LeBron James ast under 7.0 | 12.0 | 0.6118 (Medium) | lean | model 61%, market 57% | correlated | role/lineup | same game script as #3484 (variance); own read: variance |
| 3493 | Jabari Walker reb over 5.0 | 2.0 | 0.5459 (Medium) | pass | model 50%, market 57% | correlated | **untagged** | same game script as #3484 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3494 | VJ Edgecombe ast under 4.0 | 5.0 | 0.634 (Low) | pass | model 47% (against), market 63% | correlated | **untagged** | same game script as #3484 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3499 | LaMelo Ball pra under 29.5 | 34.0 | 0.5454 (Medium) | pass | model 51%, market 52% | variance | **untagged** | root leg of a 5-leg script loss: #3499, #3500, #3505, #3506, #3537; logged as a PASS: no money on it; reviewed for calibration |
| 3500 | Rudy Gobert pts under 8.5 | 9.0 | 0.5445 (Medium) | pass | model 59%, market 52% | correlated | **untagged** | same game script as #3499 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3504 | Jalen Brunson tpm over 2.5 | 2.0 | 0.5612 (Low) | pass | model 52%, market 53% | variance | **untagged** | root leg of a 4-leg script loss: #3504, #3528, #3530, #3534; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3505 | LaMelo Ball ast under 6.0 | 8.0 | 0.5787 (Medium) | lean | model 56%, market 54% | correlated | variance | same game script as #3499 (variance); own read: variance |
| 3506 | Isaiah Hartenstein ast under 4.0 | 6.0 | 0.5765 (Medium) | pass | model 60%, market 53% | correlated | **untagged** | same game script as #3499 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3507 | Julius Randle pra under 33.5 | 40.0 | 0.5517 (Medium) | pass | model 55%, market 52% | variance | **untagged** | root leg of a 4-leg script loss: #3507, #3508, #3509, #3513; logged as a PASS: no money on it; reviewed for calibration |
| 3508 | Day'Ron Sharpe pra under 22.5 | 30.0 | 0.5514 (Medium) | pass | model 52%, market 52% | correlated | **untagged** | same game script as #3507 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3509 | Jaime Jaquez Jr. pra under 19.5 | 30.0 | 0.5702 (Medium) | pass | model 60%, market 53% | correlated | **untagged** | same game script as #3507 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3513 | Tyler Herro reb over 4.0 | 2.0 | 0.5928 (Low) | pass | model 39% (against), market 65% | correlated | **untagged** | same game script as #3507 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3514 | Rui Hachimura pra under 19.5 | 31.0 | 0.5462 (Medium) | pass | model 55%, market 51% | variance | **untagged** | root leg of a 6-leg script loss: #3514, #3516, #3517, #3518, #3519, #3544; logged as a PASS: no money on it; reviewed for calibration |
| 3516 | Kris Murray pra under 10.5 | 15.0 | 0.5459 (Medium) | pass | model 79%, market 55% | correlated | role/lineup | same game script as #3514 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3517 | Keaton Wagler pts under 9.5 | 12.0 | 0.5541 (Medium) | pass | model 57%, market 54% | correlated | **untagged** | same game script as #3514 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3518 | Javon Small ast over 3.5 | 1.0 | 0.5421 (Medium) | pass | model 75%, market 54% | correlated | variance | same game script as #3514 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3519 | Kris Dunn tpm over 0.5 | 0.0 | 0.5854 (Medium) | lean | model 50% (against), market 58% | correlated | variance | same game script as #3514 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 3521 | Jalen Green pra under 20.5 | 25.0 | 0.5525 (Medium) | pass | model 54%, market 52% | variance | **untagged** | root leg of a 2-leg script loss: #3521, #3522; logged as a PASS: no money on it; reviewed for calibration |
| 3522 | Khaman Maluach pts under 6.5 | 12.0 | 0.5518 (Medium) | pass | model 57%, market 53% | correlated | **untagged** | same game script as #3521 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3523 | Devin Vassell pts under 13.5 | 18.0 | 0.5519 (Medium) | pass | model 59%, market 53% | variance | **untagged** | root leg of a 3-leg script loss: #3523, #3524, #3538; logged as a PASS: no money on it; reviewed for calibration |
| 3524 | Deni Avdija ast under 6.0 | 7.0 | 0.5545 (Medium) | lean | model 56%, market 51% | correlated | role/lineup | same game script as #3523 (variance); own read: variance |
| 3526 | De'Anthony Melton pr under 16.5 | 28.0 | 0.5441 (Medium) | pass | model 69%, market 54% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 3528 | Meleek Thomas pts over 8.5 | 8.0 | 0.4542 (Low) | pass | model 58%, market 47% (against) | correlated | variance | same game script as #3504 (variance); own read: model bias; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3530 | Mikal Bridges pra under 19.5 | 29.0 | 0.5162 (Low) | pass | model 65%, market 52% | correlated | role/lineup | same game script as #3504 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3534 | Josh Hart pa under 15.5 | 26.0 | 0.4851 (Low) | pass | model 63%, market 50% (against) | correlated | role/lineup | same game script as #3504 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3537 | Isaiah Hartenstein pa under 13.5 | 14.0 | 0.479 (Low) | pass | model 56%, market 51% | correlated | variance | same game script as #3499 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3538 | Stephon Castle pra under 32.5 | 35.0 | 0.4939 (Low) | pass | model 64%, market 49% (against) | correlated | variance | same game script as #3523 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3540 | Brandon Miller tpm under 3.5 | 4.0 | 0.5114 (Low) | pass | model 69%, market 52% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3544 | Max Strus pts over 7.5 | 0.0 | 0.5027 (Low) | pass | model 63%, market 52% | correlated | variance | same game script as #3514 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3548 | Dylan Cozens nhl_sog under 2.0 | 6.0 | 0.5934 (Medium) | pass | model 57%, market 59% | variance | **untagged** | root leg of a 2-leg script loss: #3548, #3586; logged as a PASS: no money on it; reviewed for calibration |
| 3553 | Joel Hanley nhl_hits over 0.5 | 0.0 | 0.5319 (Low) | pass | model 61% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3554 | Taylor Hall nhl_sog over 1.5 | 0.0 | 0.4943 (Low) | pass | model 52%, market 54% | variance | **untagged** | root leg of a 4-leg script loss: #3554, #3563, #3564, #3570; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3555 | Clayton Keller nhl_assists over 0.5 | 0.0 | 0.5467 (Low) | pass | model 50%, market 53% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3563 | Logan Stankoven nhl_sog over 2.0 | 0.0 | 0.5122 (Low) | pass | model 58%, market 54% | correlated | **untagged** | same game script as #3554 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3564 | Jalen Chatfield nhl_blocks under 1.5 | 2.0 | 0.5082 (Low) | pass | model 70%, market 55% | correlated | **untagged** | same game script as #3554 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3565 | Filip Chytil nhl_blocks over 0.5 | 0.0 | 0.4078 (Low) | pass | model 53% | variance | **untagged** | root leg of a 2-leg script loss: #3565, #3578; we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3566 | Martin Necas nhl_toi under 20.0 | 20.07 | 0.5807 (Low) | pass | model 75% | variance | **untagged** | root leg of a 2-leg script loss: #3566, #3581; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3570 | Jaccob Slavin nhl_toi under 21.5 | 24.8 | 0.5468 (Low) | pass | model 60% | correlated | **untagged** | same game script as #3554 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3574 | Josh Doan nhl_hits over 0.5 | 0.0 | 0.5312 (Low) | pass | model 61% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3577 | Cutter Gauthier nhl_sog over 4.0 | 2.0 | 0.5217 (Low) | pass | model 66%, market 53% | variance | **untagged** | root leg of a 2-leg script loss: #3577, #3585; logged as a PASS: no money on it; reviewed for calibration |
| 3578 | Andrew Copp nhl_hits over 0.5 | 0.0 | 0.5184 (Low) | pass | model 55% | correlated | **untagged** | same game script as #3565 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3581 | Brent Burns nhl_sog under 1.5 | 2.0 | 0.5094 (Low) | pass | model 52%, market 49% (against) | correlated | **untagged** | same game script as #3566 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3582 | Timo Meier nhl_sog over 3.0 | 2.0 | 0.4934 (Low) | pass | model 66%, market 50% (against) | variance | **untagged** | we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3585 | Alexander Wennberg nhl_blocks over 0.5 | 0.0 | 0.4156 (Low) | pass | model 57% | correlated | **untagged** | same game script as #3577 (variance); own read: variance; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3586 | Tim Stutzle nhl_blocks over 0.5 | 0.0 | 0.4066 (Low) | pass | model 53% | correlated | **untagged** | same game script as #3548 (variance); own read: variance; we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #3484: LeBron 35 min vs 28 projected (L28 minutes warning fired): 25-10-12
- #3491: LeBron 35 min vs 28 projected (warning fired): 12 ast
- #3505: 8 ast in 29 min (as projected)
- #3516: Kris Murray 32 min vs 14 projected
- #3518: 1 ast in 17 min (fewer than projected)
- #3519: 0-1 from three in 22 min
- #3524: Avdija 36 min vs 30 projected; 7 ast
- #3528: 8 vs 8.5 in 16 min; priced 45%
- #3530: Mikal Bridges 37 min vs 30 projected
- #3534: Hart 36 min vs 30 projected; 11 ast
- #3537: 14 vs 13.5 in 31 min (vs 25 projected)
- #3538: 35 vs 32.5 in 34 min
- #3540: 4-9 from three in 34 min
- #3544: 0 pts on 0-5 in 21 min

Detail from the feeds:
- #3548 Dylan Cozens: error=HTTPError
- #3553 Joel Hanley: error=HTTPError
- #3554 Taylor Hall: error=HTTPError
- #3555 Clayton Keller: error=HTTPError
- #3563 Logan Stankoven: error=HTTPError
- #3564 Jalen Chatfield: error=HTTPError
- #3565 Filip Chytil: error=HTTPError
- #3566 Martin Necas: error=HTTPError
- #3570 Jaccob Slavin: error=HTTPError
- #3574 Josh Doan: error=HTTPError
- #3577 Cutter Gauthier: error=HTTPError
- #3578 Andrew Copp: error=HTTPError
- #3581 Brent Burns: error=HTTPError
- #3582 Timo Meier: error=HTTPError
- #3585 Alexander Wennberg: error=HTTPError
- #3586 Tim Stutzle: error=HTTPError

## 2026-11-24: 23 losses from 12 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 3428 | Desmond Bane pra under 24.5 | 27.0 | 0.5543 (Medium) | pass | model 53%, market 52% | variance | **untagged** | root leg of a 3-leg script loss: #3428, #3446, #3455; logged as a PASS: no money on it; reviewed for calibration |
| 3434 | Paul George pra under 28.5 | 41.0 | 0.5749 (Medium) | lean | model 60%, market 53% | variance | role/lineup | root leg of a 4-leg script loss: #3434, #3435, #3436, #3438 |
| 3435 | Trae Young pra under 25.5 | 29.0 | 0.5689 (Medium) | pass | model 57%, market 53% | correlated | **untagged** | same game script as #3434 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3436 | Trae Young ast under 7.5 | 12.0 | 0.5466 (Medium) | pass | model 56%, market 50% (against) | correlated | **untagged** | same game script as #3434 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3438 | Jayson Tatum ast under 6.5 | 8.0 | 0.5412 (Medium) | pass | model 53%, market 50% (against) | correlated | **untagged** | same game script as #3434 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3440 | Christian Braun pra under 20.5 | 21.0 | 0.5518 (Medium) | lean | model 54%, market 51% | variance | variance | root leg of a 6-leg script loss: #3440, #3441, #3442, #3451, #3453, #3454; closest possible loss (missed by the minimum) |
| 3441 | Daniel Gafford pts under 9.5 | 13.0 | 0.5429 (Medium) | pass | model 60%, market 52% | correlated | **untagged** | same game script as #3440 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3442 | Nikola Jokić ast over 9.5 | 5.0 | 0.5441 (Medium) | pass | model 57%, market 55% | correlated | **untagged** | same game script as #3440 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3446 | Isaiah Joe reb under 2.5 | 4.0 | 0.4692 (Low) | pass | model 68% | correlated | role/lineup | same game script as #3428 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3451 | Daniel Gafford ra under 8.5 | 9.0 | 0.5343 (Low) | pass | model 63%, market 55% | correlated | variance | same game script as #3440 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3453 | Cameron Johnson pa under 15.5 | 20.0 | 0.501 (Low) | pass | model 52%, market 55% | correlated | role/lineup | same game script as #3440 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3454 | Jamal Murray pts over 22.5 | 20.0 | 0.5139 (Low) | pass | model 63%, market 52% | correlated | variance | same game script as #3440 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3455 | Isaiah Joe pra under 15.5 | 25.0 | 0.5 (Low) | pass | model 63%, market 50% (against) | correlated | role/lineup | same game script as #3428 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3456 | Nikita Kucherov nhl_sog under 2.5 | 3.0 | 0.5233 (Low) | pass | model 59% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3458 | Filip Forsberg nhl_sog under 2.5 | 3.0 | 0.5155 (Low) | pass | model 55% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3470 | Tage Thompson nhl_sog over 3.5 | 2.0 | 0.4695 (Low) | pass | model 54% | variance | **untagged** | root leg of a 2-leg script loss: #3470, #3474; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3472 | Dylan Guenther nhl_sog under 2.5 | 3.0 | 0.5115 (Low) | pass | model 53% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3473 | Bobby McMann nhl_sog under 2.5 | 3.0 | 0.5071 (Low) | pass | model 51% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3474 | Rasmus Dahlin nhl_sog over 2.5 | 2.0 | 0.4564 (Low) | pass | model 48% (against) | correlated | **untagged** | same game script as #3470 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3477 | Fraser Minten nhl_sog under 1.5 | 2.0 | 0.508 (Low) | pass | model 51% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3478 | Jakob Chychrun nhl_sog over 2.5 | 2.0 | 0.4693 (Low) | pass | model 54% | variance | **untagged** | we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3479 | Anton Shepp tennis_games under 22.5 | 23.0 | 0.5818 (Low) | pass | model 58% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3481 | Matthew Dellavedova tennis_games under 21.5 | 29.0 | 0.5479 (Low) | pass | model 54% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #3434: Paul George 33 min vs 27 projected; 28 pts on 6-9 from three, 9 ast
- #3440: 21 vs 20.5 in 29 min
- #3446: Isaiah Joe 30 min vs 17 projected
- #3451: 27 min vs 22 projected; 9 vs 8.5
- #3453: Cameron Johnson 34 min vs 28 projected
- #3454: 6-17 FG in 36 min (as projected)
- #3455: Isaiah Joe 30 min vs 17 projected; 21 pts

Detail from the feeds:
- #3456 Nikita Kucherov: error=HTTPError
- #3458 Filip Forsberg: error=HTTPError
- #3470 Tage Thompson: error=HTTPError
- #3472 Dylan Guenther: error=HTTPError
- #3473 Bobby McMann: error=HTTPError
- #3474 Rasmus Dahlin: error=HTTPError
- #3477 Fraser Minten: error=HTTPError
- #3478 Jakob Chychrun: error=HTTPError

## 2026-11-23: 60 losses from 20 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 3306 | Coby White pra under 24.5 | 26.0 | 0.5511 (Medium) | pass | model 50% (against), market 51% | variance | **untagged** | root leg of a 2-leg script loss: #3306, #3309; logged as a PASS: no money on it; reviewed for calibration |
| 3309 | Naz Reid reb over 8.0 | 6.0 | 0.5462 (Medium) | pass | model 55%, market 55% | correlated | **untagged** | same game script as #3306 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3313 | Donovan Clingan pra under 24.5 | 38.0 | 0.5568 (Medium) | pass | model 53%, market 51% | variance | **untagged** | root leg of a 6-leg script loss: #3313, #3314, #3315, #3320, #3321, #3387; logged as a PASS: no money on it; reviewed for calibration |
| 3314 | VJ Edgecombe pra under 22.5 | 26.0 | 0.5759 (Medium) | lean | model 58%, market 52% | correlated | role/lineup | same game script as #3313 (variance); own read: variance |
| 3315 | Jrue Holiday pra under 21.5 | 25.0 | 0.5431 (Medium) | pass | model 48% (against), market 50% | correlated | **untagged** | same game script as #3313 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3320 | Donovan Clingan pts under 11.5 | 15.0 | 0.5487 (Medium) | pass | model 52%, market 54% | correlated | **untagged** | same game script as #3313 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3321 | Deni Avdija ast under 6.0 | 7.0 | 0.5535 (Medium) | pass | model 51%, market 50% (against) | correlated | **untagged** | same game script as #3313 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3325 | Danny Wolf pra under 16.5 | 20.0 | 0.556 (Medium) | pass | model 49% (against), market 52% | variance | **untagged** | root leg of a 5-leg script loss: #3325, #3326, #3328, #3329, #3381; logged as a PASS: no money on it; reviewed for calibration |
| 3326 | Jaden McDaniels ra under 9.0 | 16.0 | 0.554 (Medium) | pass | model 51%, market 60% | correlated | **untagged** | same game script as #3325 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3328 | Ayo Dosunmu ast under 4.0 | 5.0 | 0.6086 (Medium) | lean | model 59%, market 55% | correlated | variance | same game script as #3325 (variance); own read: variance |
| 3329 | Day'Ron Sharpe ast under 3.5 | 7.0 | 0.5722 (Medium) | pass | model 50% (against), market 53% | correlated | **untagged** | same game script as #3325 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3330 | Ivica Zubac pra under 22.5 | 30.0 | 0.5596 (Medium) | pass | model 54%, market 51% | variance | **untagged** | root leg of a 4-leg script loss: #3330, #3331, #3332, #3372; logged as a PASS: no money on it; reviewed for calibration |
| 3331 | Kelly Oubre Jr. pra under 18.5 | 26.0 | 0.5548 (Medium) | pass | model 56%, market 50% (against) | correlated | **untagged** | same game script as #3330 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3332 | Ivica Zubac pts under 11.5 | 14.0 | 0.5436 (Medium) | pass | model 57%, market 52% | correlated | **untagged** | same game script as #3330 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3333 | Jakob Poeltl pra under 20.5 | 28.0 | 0.5564 (Medium) | pass | model 56%, market 50% | variance | **untagged** | root leg of a 10-leg script loss: #3333, #3334, #3337, #3338, #3339, #3340, #3342, #3343, #3344, #3345; logged as a PASS: no money on it; reviewed for calibration |
| 3334 | Brayden Burries pra under 19.5 | 28.0 | 0.5652 (Medium) | pass | model 58%, market 51% | correlated | **untagged** | same game script as #3333 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3337 | Myles Turner pra under 14.5 | 39.0 | 0.5549 (Medium) | pass | model 56%, market 50% (against) | correlated | **untagged** | same game script as #3333 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3338 | Kyle Kuzma pts under 11.5 | 18.0 | 0.5492 (Medium) | pass | model 56%, market 53% | correlated | **untagged** | same game script as #3333 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3339 | Jamal Shead pts under 8.5 | 11.0 | 0.5488 (Medium) | pass | model 58%, market 53% | correlated | **untagged** | same game script as #3333 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3340 | Scottie Barnes reb over 7.0 | 5.0 | 0.5448 (Medium) | pass | model 58%, market 54% | correlated | **untagged** | same game script as #3333 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3342 | Scottie Barnes ast under 5.5 | 8.0 | 0.5405 (Medium) | pass | model 49% (against), market 49% (against) | correlated | variance | same game script as #3333 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3343 | Tyler Herro ast under 4.0 | 8.0 | 0.5596 (Medium) | pass | model 57%, market 49% (against) | correlated | **untagged** | same game script as #3333 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3344 | Immanuel Quickley reb over 3.5 | 3.0 | 0.5407 (Medium) | pass | model 57%, market 54% | correlated | **untagged** | same game script as #3333 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3345 | Brayden Burries ast under 2.5 | 4.0 | 0.5627 (Medium) | pass | model 54%, market 50% | correlated | **untagged** | same game script as #3333 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3346 | Miles Bridges pra under 23.5 | 30.0 | 0.5515 (Medium) | pass | model 53%, market 50% | variance | **untagged** | root leg of a 6-leg script loss: #3346, #3348, #3349, #3350, #3354, #3355; logged as a PASS: no money on it; reviewed for calibration |
| 3348 | Jalen Green pra under 21.5 | 28.0 | 0.5631 (Medium) | pass | model 55%, market 51% | correlated | **untagged** | same game script as #3346 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3349 | Dillon Brooks pra under 21.5 | 28.0 | 0.586 (Medium) | pass | model 55%, market 54% | correlated | **untagged** | same game script as #3346 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3350 | Dillon Brooks pr under 19.5 | 21.0 | 0.5464 (Medium) | pass | model 57%, market 55% | correlated | **untagged** | same game script as #3346 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3354 | Devin Booker ast under 6.0 | 8.0 | 0.5726 (Medium) | pass | model 57%, market 51% | correlated | **untagged** | same game script as #3346 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3355 | Jordan Goodwin reb over 4.5 | 2.0 | 0.5505 (Medium) | pass | model 61%, market 54% | correlated | **untagged** | same game script as #3346 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3357 | Buddy Hield pra under 19.5 | 22.0 | 0.5703 (Medium) | lean | model 55%, market 52% | variance | variance | root leg of a 3-leg script loss: #3357, #3358, #3374 |
| 3358 | Meleek Thomas tpm over 1.5 | 1.0 | 0.54 (Medium) | pass | model 58%, market 52% | correlated | **untagged** | same game script as #3357 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3359 | Darius Garland pra under 27.5 | 35.0 | 0.5594 (Medium) | pass | model 51%, market 52% | variance | **untagged** | root leg of a 3-leg script loss: #3359, #3368, #3385; logged as a PASS: no money on it; reviewed for calibration |
| 3361 | De'Andre Hunter pts under 14.5 | 15.0 | 0.5436 (Medium) | pass | model 51%, market 54% | variance | **untagged** | root leg of a 2-leg script loss: #3361, #3379; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3366 | Jake LaRavia pra under 11.5 | 26.0 | 0.5499 (Medium) | pass | model 49% (against), market 51% | variance | **untagged** | root leg of a 3-leg script loss: #3366, #3367, #3376; logged as a PASS: no money on it; reviewed for calibration |
| 3367 | Collin Sexton ast under 2.5 | 4.0 | 0.5681 (Low) | pass | model 46% (against), market 53% | correlated | **untagged** | same game script as #3366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3368 | Keaton Wagler pra over 13.5 | 5.0 | 0.422 (Low) | pass | model 63%, market 48% (against) | correlated | variance | same game script as #3359 (variance); own read: model bias; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3372 | Isaiah Hartenstein pa under 13.5 | 21.0 | 0.4847 (Low) | pass | model 55%, market 51% | correlated | variance | same game script as #3330 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3374 | Jarrett Allen pts under 14.5 | 16.0 | 0.4989 (Low) | pass | model 54%, market 48% (against) | correlated | variance | same game script as #3357 (variance); own read: model bias; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3376 | Darryn Peterson ra under 9.5 | 11.0 | 0.5314 (Low) | pass | model 74%, market 53% | correlated | variance | same game script as #3366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3379 | Darius Acuff Jr. ra over 9.5 | 5.0 | 0.4473 (Low) | pass | model 52%, market 49% (against) | correlated | variance | same game script as #3361 (variance); own read: model bias; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3381 | Mikel Brown Jr. pts under 13.5 | 17.0 | 0.5125 (Low) | pass | model 61%, market 51% | correlated | role/lineup | same game script as #3325 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3385 | Kevin Durant pra under 30.5 | 45.0 | 0.5092 (Low) | pass | model 65%, market 51% | correlated | variance | same game script as #3359 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3387 | Sidy Cissoko pts over 6.0 | 5.0 | 0.5057 (Low) | pass | model 61%, market 53% | correlated | variance | same game script as #3313 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3390 | Chandler Stephenson nhl_points over 0.5 | 0.0 | 0.5788 (Low) | pass | model 45% (against), market 54% | variance | **untagged** | root leg of a 2-leg script loss: #3390, #3401; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3393 | Matt Boldy nhl_pm under 0.5 | 3.0 | 0.6126 (Low) | pass | model 63% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 3395 | Nic Dowd nhl_hits under 3.0 | 6.0 | 0.5809 (Low) | pass | model 72% | variance | **untagged** | root leg of a 3-leg script loss: #3395, #3396, #3422; logged as a PASS: no money on it; reviewed for calibration |
| 3396 | Colton Dach nhl_hits under 2.5 | 4.0 | 0.5423 (Low) | pass | model 62% | correlated | **untagged** | same game script as #3395 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3398 | Kent Johnson nhl_points over 0.5 | 0.0 | 0.5626 (Low) | pass | model 48% (against), market 51% | variance | **untagged** | root leg of a 2-leg script loss: #3398, #3404; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3399 | Matias Maccelli nhl_points over 0.5 | 0.0 | 0.555 (Low) | pass | model 48% (against), market 50% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3400 | Yegor Sharangovich nhl_sog under 1.5 | 2.0 | 0.4819 (Low) | pass | model 55%, market 48% (against) | model bias | **untagged** | root leg of a 2-leg script loss: #3400, #3418; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3401 | Bobby McMann nhl_points under 0.5 | 1.0 | 0.523 (Low) | pass | model 62%, market 48% (against) | correlated | **untagged** | same game script as #3390 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3403 | Jack McBain nhl_blocks under 0.5 | 1.0 | 0.4507 (Low) | pass | model 56% | variance | **untagged** | root leg of a 2-leg script loss: #3403, #3409; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3404 | Adam Fantilli nhl_fow over 8.5 | 8.0 | 0.498 (Low) | pass | model 53% | correlated | **untagged** | same game script as #3398 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3408 | Brandt Clarke nhl_sog under 1.5 | 2.0 | 0.484 (Low) | pass | model 46% (against) | variance | **untagged** | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3409 | Dawson Mercer nhl_sog over 1.5 | 0.0 | 0.4753 (Low) | pass | model 48% (against), market 52% | correlated | **untagged** | same game script as #3403 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3418 | Tim Stutzle nhl_blocks over 0.5 | 0.0 | 0.4067 (Low) | pass | model 52% | correlated | **untagged** | same game script as #3400 (model bias); own read: variance; we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3422 | Mark Stone nhl_hits over 0.5 | 0.0 | 0.5236 (Low) | pass | model 66% | correlated | **untagged** | same game script as #3395 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3425 | Dane Sweeny tennis_games over 22.0 | 19.0 | 0.4464 (Low) | pass | model 44% (against) | variance | **untagged** | we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3426 | Laura Samson tennis_games over 18.5 | 18.0 | 0.6052 (Low) | pass | model 60% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #3314: Edgecombe 35 min vs 29 projected (L28 minutes warning fired)
- #3328: 5 ast in 30 min (as projected)
- #3342: 38 min vs 34 projected; 8 ast
- #3357: 27 min vs 24 projected; 22 vs 19.5
- #3368: 17 min, 2 pts; priced 42%
- #3372: 30 min vs 26 projected; 18 pts on 7-12
- #3374: 6-7 FG for 16
- #3376: 29 min vs 26 projected; 11 vs 9.5
- #3379: 1 reb in 33 min; priced 45%
- #3381: Mikel Brown Jr. 29 min vs 24 projected; 4-6 from three
- #3385: Durant 32-9-4 in 33 min (vs 28 projected); 11-19 FG
- #3387: 1-3 FG in 24 min

Detail from the feeds:
- #3390 Chandler Stephenson: error=HTTPError
- #3393 Matt Boldy: error=HTTPError
- #3395 Nic Dowd: error=HTTPError
- #3396 Colton Dach: error=HTTPError
- #3398 Kent Johnson: error=HTTPError
- #3399 Matias Maccelli: error=HTTPError
- #3400 Yegor Sharangovich: error=HTTPError
- #3401 Bobby McMann: error=HTTPError
- #3403 Jack McBain: error=HTTPError
- #3404 Adam Fantilli: error=HTTPError
- #3408 Brandt Clarke: error=HTTPError
- #3409 Dawson Mercer: error=HTTPError
- #3418 Tim Stutzle: error=HTTPError
- #3422 Mark Stone: error=HTTPError

## 2026-11-22: 40 losses from 12 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 3216 | Jared McCain pra under 24.5 | 25.0 | 0.5775 (Medium) | lean | model 60%, market 52% | variance | variance | root leg of a 6-leg script loss: #3216, #3218, #3260, #3267, #3270, #3271; closest possible loss (missed by the minimum) |
| 3218 | Isaiah Hartenstein reb over 10.5 | 8.0 | 0.5444 (Medium) | pass | model 58%, market 52% | correlated | **untagged** | same game script as #3216 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3224 | Kyrie Irving ast under 4.5 | 8.0 | 0.5747 (Medium) | pass | model 56%, market 51% | variance | variance | root leg of a 5-leg script loss: #3224, #3225, #3226, #3239, #3272; logged as a PASS: no money on it; reviewed for calibration |
| 3225 | Brice Sensabaugh reb over 3.5 | 3.0 | 0.5492 (Medium) | pass | model 58%, market 52% | correlated | **untagged** | same game script as #3224 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3226 | Naji Marshall ast under 3.5 | 4.0 | 0.6035 (Medium) | lean | model 60%, market 54% | correlated | variance | same game script as #3224 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 3227 | Matas Buzelis pra under 25.5 | 29.0 | 0.577 (Medium) | lean | model 58%, market 52% | variance | role/lineup | root leg of a 6-leg script loss: #3227, #3228, #3229, #3230, #3231, #3262 |
| 3228 | Aaron Gordon pra under 21.5 | 31.0 | 0.5646 (Medium) | pass | model 52%, market 52% | correlated | **untagged** | same game script as #3227 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3229 | Christian Braun pra under 20.5 | 32.0 | 0.5441 (Medium) | pass | model 52%, market 50% (against) | correlated | **untagged** | same game script as #3227 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3230 | Buddy Hield pra under 17.5 | 46.0 | 0.5522 (Medium) | pass | model 53%, market 51% | correlated | **untagged** | same game script as #3227 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3231 | Jamal Murray ast under 6.0 | 7.0 | 0.546 (Medium) | pass | model 50% (against), market 49% (against) | correlated | **untagged** | same game script as #3227 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3236 | Goga Bitadze reb over 4.5 | 4.0 | 0.582 (Medium) | lean | model 62%, market 55% | variance | variance | root leg of a 3-leg script loss: #3236, #3237, #3242; closest possible loss (missed by the minimum) |
| 3237 | Bilal Coulibaly reb over 3.5 | 3.0 | 0.5425 (Medium) | pass | model 55%, market 52% | correlated | **untagged** | same game script as #3236 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3239 | Darryn Peterson ast under 4.5 | 5.0 | 0.6035 (Medium) | pass | model 59%, market 54% | correlated | **untagged** | same game script as #3224 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3242 | Kyshawn George reb over 4.0 | 3.0 | 0.5632 (Medium) | pass | model 52%, market 56% | correlated | **untagged** | same game script as #3236 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3249 | Andrew Nembhard ast under 7.0 | 8.0 | 0.5614 (Medium) | pass | model 52%, market 50% | variance | **untagged** | root leg of a 2-leg script loss: #3249, #3254; logged as a PASS: no money on it; reviewed for calibration |
| 3251 | Gui Santos pra under 14.5 | 21.0 | 0.5796 (Medium) | lean | model 58%, market 53% | variance | variance | root leg of a 4-leg script loss: #3251, #3252, #3253, #3273 |
| 3252 | Draymond Green pts under 5.0 | 9.0 | 0.552 (Medium) | pass | model 69%, market 55% | correlated | role/lineup | same game script as #3251 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3253 | Gui Santos ra under 6.0 | 8.0 | 0.5521 (Medium) | pass | model 58%, market 58% | correlated | **untagged** | same game script as #3251 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3254 | Josh Hart reb under 8.5 | 11.0 | 0.4632 (Low) | pass | model 75%, market 49% (against) | correlated | role/lineup | same game script as #3249 (variance); own read: model bias; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3260 | Davion Mitchell pts over 14.5 | 14.0 | 0.4573 (Low) | pass | model 50% (against), market 49% (against) | correlated | variance | same game script as #3216 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3262 | Josh Giddey pr under 18.5 | 37.0 | 0.4805 (Low) | pass | model 47% (against), market 49% (against) | correlated | role/lineup | same game script as #3227 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3267 | Bam Adebayo pr under 29.5 | 39.0 | 0.5312 (Low) | pass | model 74%, market 53% | correlated | **untagged** | same game script as #3216 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3270 | Pelle Larsson pr under 14.5 | 24.0 | 0.5163 (Low) | pass | model 64%, market 52% | correlated | variance | same game script as #3216 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3271 | Bobby Portis Jr. pr under 13.5 | 18.0 | 0.5127 (Low) | pass | model 48% (against), market 52% | correlated | variance | same game script as #3216 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3272 | Ace Bailey pts under 14.5 | 16.0 | 0.5104 (Low) | pass | model 65%, market 51% | correlated | role/lineup | same game script as #3224 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3273 | Brandin Podziemski ra under 8.5 | 9.0 | 0.5018 (Low) | pass | model 61%, market 51% | correlated | role/lineup | same game script as #3251 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3282 | Mikko Rantanen nhl_pm under 0.5 | 1.0 | 0.5734 (Low) | pass | model 60% | variance | **untagged** | root leg of a 5-leg script loss: #3282, #3291, #3298, #3299, #3301; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3287 | Rasmus Dahlin nhl_toi over 25.0 | 21.95 | 0.4753 (Low) | pass | model 60% | variance | **untagged** | root leg of a 2-leg script loss: #3287, #3289; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3289 | John Carlson nhl_assists under 0.5 | 1.0 | 0.4229 (Low) | pass | model 60%, market 49% (against) | correlated | **untagged** | same game script as #3287 (variance); own read: model bias; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3290 | Tyler Bertuzzi nhl_sog under 1.5 | 4.0 | 0.4682 (Low) | pass | model 51%, market 51% | variance | **untagged** | root leg of a 2-leg script loss: #3290, #3296; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3291 | Rutger McGroarty nhl_blocks over 0.5 | 0.0 | 0.3724 (Low) | pass | model 35% (against) | correlated | **untagged** | same game script as #3282 (variance); own read: variance; we priced this side at 37%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3294 | Leon Draisaitl nhl_fow under 9.5 | 14.0 | 0.5048 (Low) | pass | model 58% | variance | **untagged** | root leg of a 2-leg script loss: #3294, #3297; logged as a PASS: no money on it; reviewed for calibration |
| 3296 | Frank Nazar nhl_hits over 0.5 | 0.0 | 0.5251 (Low) | pass | model 64% | correlated | **untagged** | same game script as #3290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3297 | Leon Draisaitl nhl_sog over 3.0 | 2.0 | 0.5162 (Low) | pass | model 64%, market 56% | correlated | **untagged** | same game script as #3294 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3298 | Sidney Crosby nhl_toi over 19.5 | 17.97 | 0.5076 (Low) | pass | model 74% | correlated | **untagged** | same game script as #3282 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3299 | Kaedan Korczak nhl_blocks under 1.5 | 2.0 | 0.4846 (Low) | pass | model 63%, market 55% | correlated | **untagged** | same game script as #3282 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3301 | Trevor van Riemsdyk nhl_blocks under 1.5 | 2.0 | 0.4546 (Low) | pass | model 56%, market 52% | correlated | **untagged** | same game script as #3282 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3303 | Matt Boldy nhl_sog under 3.5 | 5.0 | 0.4388 (Low) | pass | model 41% (against) | variance | **untagged** | root leg of a 2-leg script loss: #3303, #3304; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3304 | Will Smith nhl_sog over 2.5 | 1.0 | 0.4112 (Low) | pass | model 38% (against) | correlated | **untagged** | same game script as #3303 (variance); own read: variance; we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3305 | Rebeka Masarova tennis_first_set under 9.5 | 10.0 | 0.5849 (Low) | pass | model 58% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #3216: 25 vs 24.5 at projected minutes
- #3224: 8 ast in 27 min (fewer than projected)
- #3226: 4 vs 3.5 in 25 min
- #3227: Buzelis 38 min vs 29 projected in a 151-145 game
- #3236: 4 reb in 15 min
- #3251: 23 min vs 19 projected; 3-5 from three
- #3252: Draymond 27 min vs 21 projected; 3-6 from three
- #3254: Hart 39 min vs 30 projected
- #3260: 14 vs 14.5; priced 46%
- #3262: Giddey 41 min vs 30 projected in a 151-145 game; 23 pts, 14 reb, 22 ast
- #3270: 30 min vs 26 projected; 9-14 FG
- #3271: 21 min vs 19 projected; 8 reb
- #3272: Bailey 33 min vs 25 projected
- #3273: Podziemski 38 min vs 28 projected; 9 vs 8.5

Detail from the feeds:
- #3282 Mikko Rantanen: error=HTTPError
- #3287 Rasmus Dahlin: error=HTTPError
- #3289 John Carlson: error=HTTPError
- #3290 Tyler Bertuzzi: error=HTTPError
- #3291 Rutger McGroarty: error=HTTPError
- #3294 Leon Draisaitl: error=HTTPError
- #3296 Frank Nazar: error=HTTPError
- #3297 Leon Draisaitl: error=HTTPError
- #3298 Sidney Crosby: error=HTTPError
- #3299 Kaedan Korczak: error=HTTPError
- #3301 Trevor van Riemsdyk: error=HTTPError
- #3303 Matt Boldy: error=HTTPError
- #3304 Will Smith: error=HTTPError

## 2026-11-21: 33 losses from 14 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 3135 | Jrue Holiday pra under 21.5 | 29.0 | 0.5446 (Medium) | pass | model 54%, market 50% | variance | **untagged** | root leg of a 3-leg script loss: #3135, #3163, #3165; logged as a PASS: no money on it; reviewed for calibration |
| 3140 | Joan Beringer reb over 5.5 | 4.0 | 0.5595 (Medium) | lean | model 56%, market 55% | variance | variance |  |
| 3147 | Daniel Gafford ra under 8.5 | 13.0 | 0.5683 (Medium) | pass | model 70%, market 57% | variance | **untagged** | root leg of a 5-leg script loss: #3147, #3148, #3150, #3164, #3172; logged as a PASS: no money on it; reviewed for calibration |
| 3148 | Cooper Flagg ast under 6.0 | 8.0 | 0.5582 (Medium) | pass | model 56%, market 50% (against) | correlated | **untagged** | same game script as #3147 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3150 | Kyrie Irving reb under 4.0 | 6.0 | 0.5933 (Medium) | lean | model 60%, market 68% | correlated | variance | same game script as #3147 (variance); own read: variance |
| 3154 | Domantas Sabonis pra under 29.5 | 36.0 | 0.5436 (Medium) | pass | model 68%, market 54% | variance | **untagged** | root leg of a 4-leg script loss: #3154, #3155, #3169, #3171; logged as a PASS: no money on it; reviewed for calibration |
| 3155 | De'Andre Hunter pts under 13.5 | 20.0 | 0.5563 (Medium) | pass | model 52%, market 56% | correlated | **untagged** | same game script as #3154 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3163 | Deni Avdija pa over 27.5 | 25.0 | 0.457 (Low) | pass | model 32% (against), market 52% | correlated | variance | same game script as #3135 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3164 | Derrick Jones Jr. pa over 10.5 | 5.0 | 0.4774 (Low) | pass | model 50% (against), market 50% | correlated | variance | same game script as #3147 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3165 | Josh Hart ra under 11.0 | 14.0 | 0.47 (Low) | pass | model 70%, market 47% (against) | correlated | role/lineup | same game script as #3135 (variance); own read: model bias; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3169 | Darius Acuff Jr. pa over 29.5 | 29.0 | 0.4506 (Low) | pass | model 38% (against), market 50% (against) | correlated | variance | same game script as #3154 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3171 | Zach LaVine ra over 5.5 | 3.0 | 0.4898 (Low) | pass | model 50% (against), market 56% | correlated | variance | same game script as #3154 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3172 | Daniel Gafford pra under 17.5 | 23.0 | 0.5312 (Low) | pass | model 65%, market 53% | correlated | role/lineup | same game script as #3147 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3173 | Keldon Johnson reb over 5.0 | 4.0 | 0.5148 (Low) | pass | model 70%, market 52% | variance | opportunity | logged as a PASS: no money on it; reviewed for calibration |
| 3174 | Zach Werenski nhl_toi under 27.5 | 31.97 | 0.5818 (Low) | pass | model 83% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 3175 | Quinton Byfield nhl_fow under 9.5 | 10.0 | 0.5707 (Low) | pass | model 71% | variance | **untagged** | root leg of a 4-leg script loss: #3175, #3180, #3181, #3205; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3176 | Matt Kiersted nhl_pm under 0.5 | 1.0 | 0.5767 (Low) | pass | model 62% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3178 | Dylan Strome nhl_fow under 8.0 | 10.0 | 0.5678 (Low) | pass | model 69% | variance | **untagged** | root leg of a 2-leg script loss: #3178, #3206; logged as a PASS: no money on it; reviewed for calibration |
| 3179 | Victor Olofsson nhl_points over 0.5 | 0.0 | 0.5181 (Low) | pass | model 47% (against), market 50% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3180 | Quinton Byfield nhl_points under 0.5 | 1.0 | 0.539 (Low) | pass | model 66%, market 49% (against) | correlated | **untagged** | same game script as #3175 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3181 | Artem Zub nhl_blocks under 1.5 | 2.0 | 0.4923 (Low) | pass | model 59%, market 54% | correlated | **untagged** | same game script as #3175 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3183 | Nico Hischier nhl_fow under 11.5 | 12.0 | 0.5301 (Low) | pass | model 52% | variance | **untagged** | root leg of a 2-leg script loss: #3183, #3184; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3184 | Philip Broberg nhl_blocks under 1.5 | 3.0 | 0.4456 (Low) | pass | model 54%, market 49% (against) | correlated | **untagged** | same game script as #3183 (variance); own read: model bias; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3188 | Nick Seeler nhl_blocks over 1.5 | 1.0 | 0.4196 (Low) | pass | model 58% | variance | **untagged** | root leg of a 2-leg script loss: #3188, #3203; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3191 | Kevin Stenlund nhl_fow under 9.0 | 10.0 | 0.5536 (Low) | pass | model 63% | variance | **untagged** | root leg of a 4-leg script loss: #3191, #3192, #3193, #3211; logged as a PASS: no money on it; reviewed for calibration |
| 3192 | Andrew Peeke nhl_blocks under 1.5 | 3.0 | 0.4664 (Low) | pass | model 62% | correlated | **untagged** | same game script as #3191 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3193 | Jackson LaCombe nhl_assists over 0.5 | 0.0 | 0.4727 (Low) | pass | model 40% (against), market 51% | correlated | **untagged** | same game script as #3191 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3203 | Travis Konecny nhl_sog over 1.5 | 1.0 | 0.4694 (Low) | pass | model 60%, market 52% | correlated | **untagged** | same game script as #3188 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3205 | Tim Stutzle nhl_toi over 21.75 | 19.42 | 0.4609 (Low) | pass | model 64% | correlated | **untagged** | same game script as #3175 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3206 | Elias Lindholm nhl_blocks under 0.5 | 1.0 | 0.4596 (Low) | pass | model 59% | correlated | **untagged** | same game script as #3178 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3208 | Viktor Arvidsson nhl_sog over 2.5 | 2.0 | 0.4417 (Low) | pass | model 55%, market 50% (against) | model bias | **untagged** | root leg of a 2-leg script loss: #3208, #3210; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3210 | Victor Eklund nhl_blocks over 0.5 | 0.0 | 0.4109 (Low) | pass | model 54% | correlated | **untagged** | same game script as #3208 (model bias); own read: variance; we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3211 | Vincent Trocheck nhl_blocks over 0.5 | 0.0 | 0.4076 (Low) | pass | model 52% | correlated | **untagged** | same game script as #3191 (variance); own read: variance; we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #3140: 4 reb in 16 min
- #3150: 6 reb in 35 min (vs 30 projected)
- #3163: 25 vs 27.5 in 36 min; priced 46%
- #3164: 1-7 FG; priced 48%
- #3165: Hart 35 min vs 27 projected; 8 reb, 6 ast
- #3169: 29 vs 29.5 (7-23 FG); priced 45%
- #3171: 3 reb + ast in 30 min
- #3172: Gafford 31 min vs 20 projected; 10 reb
- #3173: Keldon Johnson 23 min vs 29 projected in a 23-point win

Detail from the feeds:
- #3174 Zach Werenski: error=HTTPError
- #3175 Quinton Byfield: error=HTTPError
- #3176 Matt Kiersted: error=HTTPError
- #3178 Dylan Strome: error=HTTPError
- #3179 Victor Olofsson: error=HTTPError
- #3180 Quinton Byfield: error=HTTPError
- #3181 Artem Zub: error=HTTPError
- #3183 Nico Hischier: error=HTTPError
- #3184 Philip Broberg: error=HTTPError
- #3188 Nick Seeler: error=HTTPError
- #3191 Kevin Stenlund: error=HTTPError
- #3192 Andrew Peeke: error=HTTPError
- #3193 Jackson LaCombe: error=HTTPError
- #3203 Travis Konecny: error=HTTPError
- #3205 Tim Stutzle: error=HTTPError
- #3206 Elias Lindholm: error=HTTPError
- #3208 Viktor Arvidsson: error=HTTPError
- #3210 Victor Eklund: error=HTTPError
- #3211 Vincent Trocheck: error=HTTPError

## 2026-11-20: 42 losses from 18 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 3039 | Dyson Daniels pra under 24.0 | 29.0 | 0.5557 (Medium) | pass | model 52%, market 53% | variance | **untagged** | root leg of a 4-leg script loss: #3039, #3041, #3043, #3045; logged as a PASS: no money on it; reviewed for calibration |
| 3041 | Aaron Wiggins pra under 19.5 | 24.0 | 0.5461 (Medium) | pass | model 56%, market 51% | correlated | **untagged** | same game script as #3039 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3043 | Dyson Daniels ast under 5.5 | 10.0 | 0.5492 (Medium) | pass | model 47% (against), market 50% | correlated | **untagged** | same game script as #3039 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3045 | Luguentz Dort tpm over 1.5 | 0.0 | 0.5418 (Medium) | pass | model 54%, market 52% | correlated | **untagged** | same game script as #3039 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3051 | Desmond Bane pts under 19.5 | 21.0 | 0.5516 (Medium) | pass | model 59%, market 53% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 3060 | Kelly Oubre Jr. pts under 12.5 | 17.0 | 0.5517 (Medium) | pass | model 60%, market 53% | variance | **untagged** | root leg of a 3-leg script loss: #3060, #3093, #3096; logged as a PASS: no money on it; reviewed for calibration |
| 3061 | Shai Gilgeous-Alexander pts under 32.5 | 40.0 | 0.5407 (Medium) | pass | model 59%, market 52% | variance | **untagged** | root leg of a 5-leg script loss: #3061, #3062, #3065, #3066, #3068; logged as a PASS: no money on it; reviewed for calibration |
| 3062 | Jeremiah Fears pra under 27.5 | 33.0 | 0.5592 (Medium) | pass | model 59%, market 52% | correlated | **untagged** | same game script as #3061 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3065 | Herbert Jones pr under 11.5 | 16.0 | 0.5443 (Medium) | pass | model 54%, market 54% | correlated | **untagged** | same game script as #3061 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3066 | Herbert Jones pts under 8.5 | 14.0 | 0.5456 (Medium) | pass | model 53%, market 54% | correlated | **untagged** | same game script as #3061 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3068 | Kenrich Williams ast under 1.5 | 4.0 | 0.564 (Medium) | pass | model 50%, market 52% | correlated | **untagged** | same game script as #3061 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3071 | Nic Claxton pr under 16.5 | 18.0 | 0.6078 (Medium) | lean | model 71%, market 61% | variance | role/lineup | root leg of a 4-leg script loss: #3071, #3073, #3074, #3076 |
| 3073 | Isaac Okoro pra under 15.5 | 17.0 | 0.5451 (Medium) | pass | model 54%, market 52% | correlated | **untagged** | same game script as #3071 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3074 | Kyshawn George ast under 4.5 | 5.0 | 0.5839 (Medium) | pass | model 50%, market 54% | correlated | **untagged** | same game script as #3071 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3076 | AJ Dybantsa ast under 2.5 | 6.0 | 0.5723 (Medium) | pass | model 51%, market 52% | correlated | **untagged** | same game script as #3071 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3081 | Khaman Maluach pra under 13.5 | 16.0 | 0.5435 (Medium) | pass | model 55%, market 51% | variance | **untagged** | root leg of a 4-leg script loss: #3081, #3095, #3102, #3103; logged as a PASS: no money on it; reviewed for calibration |
| 3085 | Keegan Murray ast under 1.5 | 4.0 | 0.5668 (Low) | pass | model 58% | variance | **untagged** | root leg of a 3-leg script loss: #3085, #3101, #3104; logged as a PASS: no money on it; reviewed for calibration |
| 3086 | Jamal Murray ast under 5.5 | 7.0 | 0.574 (Low) | pass | model 49% (against), market 53% | variance | **untagged** | root leg of a 2-leg script loss: #3086, #3088; logged as a PASS: no money on it; reviewed for calibration |
| 3088 | Jamal Murray tpm over 2.5 | 1.0 | 0.5419 (Medium) | pass | model 57%, market 51% | correlated | **untagged** | same game script as #3086 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3091 | Kevin Huerter pra under 19.5 | 26.0 | 0.4939 (Low) | pass | model 59%, market 49% (against) | model bias | role/lineup | root leg of a 2-leg script loss: #3091, #3099; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3093 | Kelly Oubre Jr. ra under 5.5 | 6.0 | 0.5333 (Low) | pass | model 67%, market 54% | correlated | variance | same game script as #3060 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3095 | Svi Mykhailiuk pts under 7.5 | 11.0 | 0.4965 (Low) | pass | model 43% (against), market 50% (against) | correlated | variance | same game script as #3081 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3096 | Sam Merrill pra over 10.5 | 8.0 | 0.4459 (Low) | pass | model 64%, market 51% | correlated | variance | same game script as #3060 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3099 | Javonte Green pr under 10.5 | 13.0 | 0.5217 (Low) | pass | model 57%, market 50% | correlated | role/lineup | same game script as #3091 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3101 | Luka Dončić tpm over 4.5 | 2.0 | 0.4667 (Low) | pass | model 47% (against), market 44% (against) | correlated | variance | same game script as #3085 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3102 | Collin Gillespie ra under 6.5 | 9.0 | 0.5215 (Low) | pass | model 50% (against), market 56% | correlated | variance | same game script as #3081 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3103 | Jordan Goodwin pts over 7.5 | 5.0 | 0.5139 (Low) | pass | model 55%, market 55% | correlated | variance | same game script as #3081 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3104 | Keegan Murray pts under 11.5 | 13.0 | 0.5134 (Low) | pass | model 67%, market 51% | correlated | role/lineup | same game script as #3085 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3105 | Matthew Tkachuk nhl_assists over 0.5 | 0.0 | 0.4935 (Low) | pass | model 56% | variance | **untagged** | we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3106 | Zayne Parekh nhl_points under 0.5 | 1.0 | 0.5941 (Medium) | lean | model 68%, market 55% | variance | **untagged** | root leg of a 3-leg script loss: #3106, #3107, #3116; closest possible loss (missed by the minimum) |
| 3107 | Roman Kantserov nhl_points under 0.5 | 2.0 | 0.5902 (Medium) | pass | model 61%, market 57% | correlated | **untagged** | same game script as #3106 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3108 | Logan Stankoven nhl_points under 0.5 | 2.0 | 0.5254 (Low) | pass | model 55%, market 50% (against) | model bias | **untagged** | root leg of a 2-leg script loss: #3108, #3122; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3112 | Charlie McAvoy nhl_assists under 0.5 | 3.0 | 0.4683 (Low) | pass | model 62% | variance | **untagged** | we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3113 | Sidney Crosby nhl_assists under 0.5 | 1.0 | 0.5272 (Low) | pass | model 63%, market 57% | variance | **untagged** | root leg of a 2-leg script loss: #3113, #3119; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3114 | Cam York nhl_blocks over 1.5 | 1.0 | 0.3933 (Low) | pass | model 45% (against) | variance | **untagged** | we priced this side at 39%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3116 | Mikael Backlund nhl_points under 0.5 | 1.0 | 0.575 (Low) | pass | model 62%, market 55% | correlated | **untagged** | same game script as #3106 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3118 | Bo Horvat nhl_sog over 2.5 | 2.0 | 0.4421 (Low) | pass | model 54% | variance | **untagged** | we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3119 | Erik Karlsson nhl_points over 0.5 | 0.0 | 0.5763 (Low) | pass | model 55%, market 56% | correlated | **untagged** | same game script as #3113 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3122 | Shayne Gostisbehere nhl_sog over 1.5 | 0.0 | 0.4414 (Low) | pass | model 54%, market 50% (against) | correlated | **untagged** | same game script as #3108 (model bias); own read: model bias; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3126 | Laura Samson tennis_games over 21.5 | 17.0 | 0.5047 (Low) | pass | model 44% (against), market 50% (against) | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 3133 | Ben Shelton tennis_games_won under 10.5 | 15.0 | 0.5542 (Low) | pass | model 52% | variance | **untagged** | root leg of a 2-leg script loss: #3133, #3134; logged as a PASS: no money on it; reviewed for calibration |
| 3134 | Carlos Alcaraz tennis_tiebreaks under 0.5 | 1.0 | 0.5876 (Low) | pass | model 59% | correlated | **untagged** | same game script as #3133 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #3071: Claxton 29 min vs 18.5 projected
- #3091: Huerter 36 min vs 28 projected (L28 minutes warning fired)
- #3093: 6 vs 5.5 at projected minutes (warning fired)
- #3095: 28 min vs 24 projected; 3-4 from three
- #3096: 2-7 FG; priced 45%
- #3099: Javonte Green 23 min vs 19 projected; 3-4 from three
- #3101: 2-9 from three
- #3102: 27 min vs 24.5 projected; 5 ast
- #3103: 2-8 FG in 28 min (more than projected)
- #3104: Murray 40 min vs 24 projected

Detail from the feeds:
- #3105 Matthew Tkachuk: error=HTTPError
- #3106 Zayne Parekh: error=HTTPError
- #3107 Roman Kantserov: error=HTTPError
- #3108 Logan Stankoven: error=HTTPError
- #3112 Charlie McAvoy: error=HTTPError
- #3113 Sidney Crosby: error=HTTPError
- #3114 Cam York: error=HTTPError
- #3116 Mikael Backlund: error=HTTPError
- #3118 Bo Horvat: error=HTTPError
- #3119 Erik Karlsson: error=HTTPError
- #3122 Shayne Gostisbehere: error=HTTPError

## 2026-11-18: 60 losses from 19 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 2915 | Ivica Zubac ast under 1.5 | 4.0 | 0.5463 (Medium) | pass | model 51%, market 49% (against) | model bias | **untagged** | root leg of a 2-leg script loss: #2915, #3007; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2917 | Brayden Burries pts under 12.5 | 20.0 | 0.5512 (Medium) | pass | model 57%, market 53% | variance | **untagged** | root leg of a 3-leg script loss: #2917, #2919, #2920; logged as a PASS: no money on it; reviewed for calibration |
| 2919 | Bam Adebayo reb over 8.0 | 4.0 | 0.5532 (Medium) | pass | model 50%, market 55% | correlated | **untagged** | same game script as #2917 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2920 | Myles Turner tpm over 1.5 | 0.0 | 0.5557 (Medium) | pass | model 56%, market 53% | correlated | **untagged** | same game script as #2917 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2922 | Wendell Carter Jr. pts under 11.5 | 15.0 | 0.5511 (Medium) | pass | model 59%, market 53% | variance | **untagged** | root leg of a 6-leg script loss: #2922, #2923, #2924, #2925, #2932, #2999; logged as a PASS: no money on it; reviewed for calibration |
| 2923 | Joel Embiid reb over 7.5 | 6.0 | 0.5492 (Medium) | pass | model 55%, market 53% | correlated | **untagged** | same game script as #2922 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2924 | Franz Wagner ast under 6.5 | 11.0 | 0.5414 (Medium) | pass | model 50%, market 49% (against) | correlated | **untagged** | same game script as #2922 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2925 | Anfernee Simons ast under 1.5 | 2.0 | 0.5688 (Medium) | pass | model 52%, market 52% | correlated | **untagged** | same game script as #2922 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2926 | Donovan Mitchell pra under 35.5 | 41.0 | 0.5441 (Medium) | pass | model 53%, market 52% | variance | **untagged** | root leg of a 7-leg script loss: #2926, #2929, #2930, #2931, #2990, #2991, #3003; logged as a PASS: no money on it; reviewed for calibration |
| 2929 | James Harden ast under 6.5 | 9.0 | 0.5604 (Medium) | pass | model 52%, market 51% | correlated | variance | same game script as #2926 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2930 | Donovan Mitchell tpm over 2.5 | 2.0 | 0.5484 (Medium) | pass | model 55%, market 52% | correlated | **untagged** | same game script as #2926 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2931 | Jaylen Wells ast under 1.5 | 2.0 | 0.5738 (Medium) | pass | model 54%, market 52% | correlated | **untagged** | same game script as #2926 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2932 | LeBron James reb over 6.5 | 3.0 | 0.5575 (Medium) | pass | model 50%, market 56% | correlated | **untagged** | same game script as #2922 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2935 | Kyshawn George pra under 23.5 | 26.0 | 0.5422 (Medium) | pass | model 52%, market 52% | variance | **untagged** | root leg of a 2-leg script loss: #2935, #2936; logged as a PASS: no money on it; reviewed for calibration |
| 2936 | Bilal Coulibaly pra under 11.5 | 13.0 | 0.5445 (Medium) | pass | model 53%, market 52% | correlated | **untagged** | same game script as #2935 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2940 | Matas Buzelis pra under 23.5 | 34.0 | 0.54 (Medium) | pass | model 55%, market 51% | variance | **untagged** | root leg of a 6-leg script loss: #2940, #2941, #2943, #2944, #2946, #2997; logged as a PASS: no money on it; reviewed for calibration |
| 2941 | Mikel Brown Jr. pra under 16.5 | 20.0 | 0.5495 (Medium) | pass | model 53%, market 52% | correlated | **untagged** | same game script as #2940 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2943 | Josh Giddey pts under 12.5 | 18.0 | 0.5449 (Medium) | pass | model 58%, market 52% | correlated | **untagged** | same game script as #2940 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2944 | Josh Giddey ast under 8.5 | 9.0 | 0.5741 (Medium) | pass | model 56%, market 51% | correlated | **untagged** | same game script as #2940 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2946 | Tre Jones ast under 4.0 | 6.0 | 0.5995 (Medium) | lean | model 57%, market 54% | correlated | variance | same game script as #2940 (variance); own read: variance |
| 2950 | Herbert Jones pts under 8.5 | 9.0 | 0.5561 (Medium) | pass | model 58%, market 54% | variance | **untagged** | root leg of a 3-leg script loss: #2950, #2953, #2994; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2953 | Kevin Huerter ast under 4.0 | 7.0 | 0.5665 (Medium) | pass | model 69%, market 57% | correlated | **untagged** | same game script as #2950 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2954 | Kenrich Williams pts under 8.5 | 10.0 | 0.5454 (Medium) | pass | model 53%, market 53% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 2956 | P.J. Washington pr under 19.5 | 26.0 | 0.5451 (Medium) | pass | model 70%, market 55% | variance | **untagged** | root leg of a 4-leg script loss: #2956, #2957, #2960, #2962; logged as a PASS: no money on it; reviewed for calibration |
| 2957 | Gui Santos pra under 14.5 | 18.0 | 0.5622 (Medium) | pass | model 57%, market 53% | correlated | **untagged** | same game script as #2956 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2960 | Morez Johnson Jr. reb over 4.5 | 1.0 | 0.5585 (Medium) | pass | model 54%, market 55% | correlated | **untagged** | same game script as #2956 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2962 | Gui Santos ast under 1.5 | 6.0 | 0.5472 (Medium) | pass | model 48% (against), market 50% (against) | correlated | **untagged** | same game script as #2956 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2968 | DeMar DeRozan pra under 13.5 | 22.0 | 0.547 (Medium) | pass | model 53%, market 52% | variance | **untagged** | root leg of a 4-leg script loss: #2968, #2969, #2970, #3006; logged as a PASS: no money on it; reviewed for calibration |
| 2969 | Christian Braun pts under 11.5 | 15.0 | 0.5483 (Medium) | pass | model 56%, market 53% | correlated | **untagged** | same game script as #2968 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2970 | Christian Braun ra under 6.5 | 8.0 | 0.5426 (Medium) | pass | model 57%, market 57% | correlated | **untagged** | same game script as #2968 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2978 | Dillon Brooks pts under 14.5 | 29.0 | 0.544 (Medium) | pass | model 57%, market 52% | variance | **untagged** | root leg of a 3-leg script loss: #2978, #2981, #2983; logged as a PASS: no money on it; reviewed for calibration |
| 2981 | Oso Ighodaro reb over 5.0 | 4.0 | 0.5536 (Medium) | pass | model 60%, market 53% | correlated | variance | same game script as #2978 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2983 | Dillon Brooks ast under 1.5 | 5.0 | 0.5469 (Medium) | pass | model 44% (against), market 51% | correlated | **untagged** | same game script as #2978 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2985 | Keyonte George ast under 7.0 | 10.0 | 0.5522 (Medium) | pass | model 53%, market 49% (against) | model bias | **untagged** | root leg of a 3-leg script loss: #2985, #2986, #2995; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2986 | Jake LaRavia tpm over 0.5 | 0.0 | 0.5409 (Medium) | pass | model 51%, market 52% | correlated | **untagged** | same game script as #2985 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2990 | Cam Spencer pa under 21.5 | 33.0 | 0.4422 (Low) | pass | model 58%, market 48% (against) | correlated | variance | same game script as #2926 (variance); own read: model bias; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2991 | Javon Small ra under 8.5 | 9.0 | 0.4988 (Low) | pass | model 55%, market 52% | correlated | variance | same game script as #2926 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2994 | Daniss Jenkins ra under 11.5 | 13.0 | 0.5086 (Low) | pass | model 62%, market 52% | correlated | variance | same game script as #2950 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2995 | Luka Dončić tpm over 4.5 | 2.0 | 0.4913 (Low) | pass | model 39% (against), market 49% (against) | correlated | variance | same game script as #2985 (model bias); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2997 | Josh Giddey pr under 18.5 | 32.0 | 0.4929 (Low) | pass | model 61%, market 49% (against) | correlated | variance | same game script as #2940 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2999 | Tristan da Silva pra over 16.0 | 14.0 | 0.4222 (Low) | pass | model 55%, market 50% | correlated | variance | same game script as #2922 (variance); own read: variance; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3003 | Jarrett Allen pra under 24.5 | 32.0 | 0.5338 (Low) | pass | model 56%, market 50% (against) | correlated | variance | same game script as #2926 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3006 | Derrick White pra under 21.5 | 23.0 | 0.5232 (Low) | pass | model 64%, market 52% | correlated | role/lineup | same game script as #2968 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3007 | Kelly Oubre Jr. pts under 12.5 | 17.0 | 0.5062 (Low) | pass | model 65%, market 51% | correlated | variance | same game script as #2915 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3011 | Kevin Stenlund nhl_fow under 9.0 | 15.0 | 0.578 (Low) | pass | model 74% | variance | **untagged** | root leg of a 4-leg script loss: #3011, #3019, #3026, #3033; logged as a PASS: no money on it; reviewed for calibration |
| 3013 | Evan Bouchard nhl_sog under 2.5 | 4.0 | 0.4597 (Low) | pass | model 64% | variance | **untagged** | we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3019 | Lawson Crouse nhl_hits under 2.5 | 4.0 | 0.4778 (Low) | pass | model 46% (against) | correlated | **untagged** | same game script as #3011 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3021 | Lane Hutson nhl_sog over 1.5 | 0.0 | 0.4609 (Low) | pass | model 56%, market 52% | variance | **untagged** | root leg of a 3-leg script loss: #3021, #3024, #3029; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3022 | Elias Lindholm nhl_points over 0.5 | 0.0 | 0.5221 (Low) | pass | model 46% (against), market 51% | variance | **untagged** | root leg of a 5-leg script loss: #3022, #3023, #3027, #3030, #3031; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3023 | Pavel Zacha nhl_sog under 1.5 | 3.0 | 0.4231 (Low) | pass | model 51%, market 49% (against) | correlated | **untagged** | same game script as #3022 (variance); own read: model bias; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 3024 | Arseny Gritsyuk nhl_points over 0.5 | 0.0 | 0.5135 (Low) | pass | model 45% (against), market 50% | correlated | **untagged** | same game script as #3021 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3026 | Nazem Kadri nhl_hits under 0.5 | 1.0 | 0.5164 (Low) | pass | model 64% | correlated | **untagged** | same game script as #3011 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3027 | Connor Clifton nhl_hits over 2.5 | 1.0 | 0.5135 (Low) | pass | model 65% | correlated | **untagged** | same game script as #3022 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 3029 | Jack Hughes nhl_assists over 0.5 | 0.0 | 0.5038 (Low) | pass | model 52%, market 52% | correlated | **untagged** | same game script as #3021 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3030 | Elias Lindholm nhl_hits over 0.5 | 0.0 | 0.4867 (Low) | pass | model 52% | correlated | **untagged** | same game script as #3022 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3031 | Alex DeBrincat nhl_blocks under 0.5 | 2.0 | 0.469 (Low) | pass | model 63% | correlated | **untagged** | same game script as #3022 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3033 | Brock Nelson nhl_blocks over 0.5 | 0.0 | 0.4093 (Low) | pass | model 53% | correlated | **untagged** | same game script as #3011 (variance); own read: variance; we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 3034 | Rickard Rakell nhl_sog under 2.5 | 7.0 | 0.432 (Low) | pass | model 51% | variance | **untagged** | we priced this side at 43%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3035 | William Nylander nhl_sog over 2.5 | 1.0 | 0.4161 (Low) | pass | model 41% (against) | variance | **untagged** | we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 3038 | Pierre-Hugues Herbert tennis_games under 23.5 | 33.0 | 0.5774 (Low) | pass | model 61% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #2929: 36 min vs 32 projected; 9 ast
- #2946: 6 ast in 16 min (fewer minutes than projected)
- #2981: 4 reb in 21 min
- #2990: 26 pts on 9-11; priced 44%
- #2991: 9 vs 8.5 in 21 min
- #2994: 36 min as projected; 9 ast
- #2995: 2-12 from three
- #2997: 28 min as projected; 14 reb, 9 ast
- #2999: 14 vs 16; priced 42%
- #3003: 30 min vs 27 projected; 19 pts
- #3006: Derrick White 35 min vs 26 projected
- #3007: 23 min as projected; 7-10 FG

Detail from the feeds:
- #3011 Kevin Stenlund: error=HTTPError
- #3013 Evan Bouchard: error=HTTPError
- #3019 Lawson Crouse: error=HTTPError
- #3021 Lane Hutson: error=HTTPError
- #3022 Elias Lindholm: error=HTTPError
- #3023 Pavel Zacha: error=HTTPError
- #3024 Arseny Gritsyuk: error=HTTPError
- #3026 Nazem Kadri: error=HTTPError
- #3027 Connor Clifton: error=HTTPError
- #3029 Jack Hughes: error=HTTPError
- #3030 Elias Lindholm: error=HTTPError
- #3031 Alex DeBrincat: error=HTTPError
- #3033 Brock Nelson: error=HTTPError
- #3034 Rickard Rakell: error=HTTPError
- #3035 William Nylander: error=HTTPError

## 2026-11-17: 35 losses from 15 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 2834 | Ja'Kobe Walter pts under 11.0 | 25.0 | 0.5512 (Medium) | pass | model 57%, market 53% | variance | **untagged** | root leg of a 4-leg script loss: #2834, #2835, #2862, #2867; logged as a PASS: no money on it; reviewed for calibration |
| 2835 | Immanuel Quickley ast under 5.0 | 7.0 | 0.5818 (Medium) | lean | model 59%, market 51% | correlated | role/lineup | same game script as #2834 (variance); own read: variance |
| 2839 | Dylan Harper pr under 21.5 | 24.0 | 0.5537 (Medium) | pass | model 57%, market 54% | variance | **untagged** | root leg of a 7-leg script loss: #2839, #2841, #2842, #2843, #2855, #2864, #2870; logged as a PASS: no money on it; reviewed for calibration |
| 2841 | Dylan Harper pts under 16.5 | 20.0 | 0.5476 (Medium) | pass | model 56%, market 53% | correlated | **untagged** | same game script as #2839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2842 | Keldon Johnson pts over 8.5 | 4.0 | 0.559 (Medium) | pass | model 66%, market 56% | correlated | **untagged** | same game script as #2839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2843 | Stephon Castle ast under 5.5 | 7.0 | 0.5759 (Medium) | lean | model 53%, market 52% | correlated | role/lineup | same game script as #2839 (variance); own read: variance |
| 2846 | Keyonte George pts under 22.5 | 30.0 | 0.5469 (Medium) | lean | model 52%, market 54% | variance | variance | root leg of a 3-leg script loss: #2846, #2854, #2858 |
| 2848 | Naz Reid pts under 17.5 | 23.0 | 0.5443 (Medium) | pass | model 57%, market 52% | variance | **untagged** | root leg of a 3-leg script loss: #2848, #2850, #2861; logged as a PASS: no money on it; reviewed for calibration |
| 2850 | Quentin Grimes pts under 13.5 | 47.0 | 0.5544 (Medium) | pass | model 60%, market 53% | correlated | variance | same game script as #2848 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2854 | Mo Bamba ra under 11.5 | 13.0 | 0.4963 (Low) | pass | model 77%, market 50% (against) | correlated | role/lineup | same game script as #2846 (variance); own read: model bias; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2855 | Javonte Green pr under 10.5 | 12.0 | 0.494 (Low) | pass | model 44% (against) | correlated | variance | same game script as #2839 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2857 | Jaden McDaniels reb over 5.5 | 5.0 | 0.5081 (Low) | pass | model 52%, market 49% (against) | model bias | variance | logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2858 | Brice Sensabaugh pra under 20.5 | 56.0 | 0.5272 (Low) | pass | model 55%, market 50% (against) | correlated | role/lineup | same game script as #2846 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2861 | Ziaire Williams pa over 10.5 | 1.0 | 0.4807 (Low) | pass | model 60%, market 49% (against) | correlated | variance | same game script as #2848 (variance); own read: model bias; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2862 | Scottie Barnes pts over 21.5 | 20.0 | 0.4268 (Low) | pass | model 36% (against), market 46% (against) | correlated | variance | same game script as #2834 (variance); own read: variance; we priced this side at 43%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2864 | Paul Reed pra under 20.5 | 21.0 | 0.4906 (Low) | pass | model 30% (against), market 52% | correlated | variance | same game script as #2839 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2867 | Karl-Anthony Towns pts over 20.5 | 16.0 | 0.4884 (Low) | pass | model 48% (against), market 51% | correlated | variance | same game script as #2834 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2870 | Keldon Johnson reb over 5.0 | 2.0 | 0.5093 (Low) | pass | model 60%, market 51% | correlated | role/lineup | same game script as #2839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2872 | Mikhail Sergachev nhl_sog over 2.5 | 2.0 | 0.4525 (Low) | pass | model 49% (against) | variance | **untagged** | we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2877 | Joel Eriksson Ek nhl_pm under 0.5 | 3.0 | 0.5844 (Low) | pass | model 63% | variance | **untagged** | root leg of a 2-leg script loss: #2877, #2897; logged as a PASS: no money on it; reviewed for calibration |
| 2879 | Victor Olofsson nhl_points over 0.5 | 0.0 | 0.5125 (Low) | pass | model 41% (against), market 52% | variance | **untagged** | root leg of a 2-leg script loss: #2879, #2880; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2880 | Mitch Marner nhl_assists over 0.5 | 0.0 | 0.52 (Low) | pass | model 49% (against), market 52% | correlated | **untagged** | same game script as #2879 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2886 | Connor Bedard nhl_assists over 0.5 | 0.0 | 0.5059 (Low) | pass | model 49% (against), market 50% | variance | **untagged** | root leg of a 3-leg script loss: #2886, #2891, #2893; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2887 | Josh Morrissey nhl_toi under 24.25 | 25.92 | 0.4934 (Low) | pass | model 51% | variance | **untagged** | root leg of a 2-leg script loss: #2887, #2902; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2891 | Darren Raddysh nhl_sog under 2.5 | 3.0 | 0.4487 (Low) | pass | model 50%, market 54% | correlated | **untagged** | same game script as #2886 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2892 | Michael Misa nhl_sog under 1.5 | 3.0 | 0.3915 (Low) | pass | model 49% (against), market 48% (against) | variance | **untagged** | we priced this side at 39%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2893 | Artyom Levshunov nhl_hits under 1.5 | 2.0 | 0.4725 (Low) | pass | model 50% | correlated | **untagged** | same game script as #2886 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2894 | David Pastrnak nhl_assists over 0.5 | 0.0 | 0.5443 (Low) | pass | model 53%, market 54% | variance | **untagged** | root leg of a 2-leg script loss: #2894, #2899; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2896 | Rasmus Dahlin nhl_assists under 0.5 | 1.0 | 0.5338 (Low) | pass | model 60%, market 52% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2897 | Matt Boldy nhl_assists under 0.5 | 1.0 | 0.5274 (Low) | pass | model 61%, market 51% | correlated | **untagged** | same game script as #2877 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2899 | Michael Eyssimont nhl_sog over 1.5 | 1.0 | 0.4823 (Low) | pass | model 54%, market 52% | correlated | **untagged** | same game script as #2894 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2900 | Bo Horvat nhl_toi over 20.75 | 17.82 | 0.4712 (Low) | pass | model 62% | variance | **untagged** | root leg of a 2-leg script loss: #2900, #2901; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2901 | Mathieu Olivier nhl_sog over 1.5 | 0.0 | 0.4542 (Low) | pass | model 55%, market 49% (against) | correlated | **untagged** | same game script as #2900 (variance); own read: model bias; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2902 | Tim Stutzle nhl_toi over 21.5 | 21.08 | 0.4542 (Low) | pass | model 54% | correlated | **untagged** | same game script as #2887 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2904 | Ryan Shea nhl_blocks over 1.5 | 0.0 | 0.4274 (Low) | pass | model 50%, market 52% | variance | **untagged** | we priced this side at 43%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #2835: Quickley 34 min vs 27 projected (L28 minutes warning fired)
- #2843: Castle 31 min vs 26 projected
- #2846: 35 min as projected; 30 pts
- #2850: Grimes 47 pts on 10-14 from three in 42 min (vs 32 projected): a career night
- #2854: Bamba 31 min vs 24 projected
- #2855: 23 min as projected; 12 vs 10.5
- #2857: 37 min (the over got its minutes); 5 reb
- #2858: Sensabaugh 35 min vs 23 projected; 40 pts on 16-21
- #2861: 0 pts in 24 min
- #2862: 20 vs 21.5; priced 43%
- #2864: 21 vs 20.5 in 25 min (fewer than projected)
- #2867: 7-9 FG for 16; 16 reb
- #2870: Keldon Johnson 15 min vs 25 projected

Detail from the feeds:
- #2872 Mikhail Sergachev: error=HTTPError
- #2877 Joel Eriksson Ek: error=HTTPError
- #2879 Victor Olofsson: error=HTTPError
- #2880 Mitch Marner: error=HTTPError
- #2886 Connor Bedard: error=HTTPError
- #2887 Josh Morrissey: error=HTTPError
- #2891 Darren Raddysh: error=HTTPError
- #2892 Michael Misa: error=HTTPError
- #2893 Artyom Levshunov: error=HTTPError
- #2894 David Pastrnak: error=HTTPError
- #2896 Rasmus Dahlin: error=HTTPError
- #2897 Matt Boldy: error=HTTPError
- #2899 Michael Eyssimont: error=HTTPError
- #2900 Bo Horvat: error=HTTPError
- #2901 Mathieu Olivier: error=HTTPError
- #2902 Tim Stutzle: error=HTTPError
- #2904 Ryan Shea: error=HTTPError

## 2026-11-16: 49 losses from 16 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 2720 | Cedric Coward pra under 27.5 | 32.0 | 0.5498 (Medium) | pass | model 50% (against), market 52% | variance | **untagged** | root leg of a 5-leg script loss: #2720, #2721, #2724, #2725, #2774; logged as a PASS: no money on it; reviewed for calibration |
| 2721 | Cam Spencer pra under 24.5 | 27.0 | 0.5453 (Medium) | pass | model 56%, market 50% (against) | correlated | role/lineup | same game script as #2720 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2724 | Trae Young ast under 8.5 | 12.0 | 0.5702 (Medium) | pass | model 54%, market 50% | correlated | **untagged** | same game script as #2720 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2725 | Cam Spencer ast under 7.5 | 9.0 | 0.59 (Medium) | lean | model 59%, market 51% | correlated | role/lineup | same game script as #2720 (variance); own read: variance |
| 2726 | Paul George pra under 26.5 | 33.0 | 0.5817 (Medium) | pass | model 60%, market 53% | variance | **untagged** | root leg of a 6-leg script loss: #2726, #2727, #2728, #2731, #2737, #2798; logged as a PASS: no money on it; reviewed for calibration |
| 2727 | Payton Pritchard pra under 21.5 | 30.0 | 0.5437 (Medium) | pass | model 64%, market 54% | correlated | **untagged** | same game script as #2726 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2728 | Payton Pritchard pts under 13.5 | 21.0 | 0.5504 (Medium) | pass | model 59%, market 52% | correlated | role/lineup | same game script as #2726 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2731 | Desmond Bane ast under 3.0 | 5.0 | 0.5738 (Medium) | pass | model 73%, market 57% | correlated | **untagged** | same game script as #2726 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2733 | Tre Jones pra under 17.5 | 24.0 | 0.5554 (Medium) | pass | model 53%, market 52% | variance | **untagged** | root leg of a 2-leg script loss: #2733, #2734; logged as a PASS: no money on it; reviewed for calibration |
| 2734 | Isaac Okoro pts under 8.5 | 13.0 | 0.5439 (Medium) | pass | model 51%, market 54% | correlated | **untagged** | same game script as #2733 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2737 | Anthony Black ast under 4.0 | 7.0 | 0.5407 (Medium) | pass | model 48% (against), market 48% (against) | correlated | **untagged** | same game script as #2726 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2738 | Jaylen Brown pra under 33.5 | 48.0 | 0.5455 (Medium) | pass | model 54%, market 50% | variance | **untagged** | root leg of a 7-leg script loss: #2738, #2742, #2743, #2744, #2779, #2786, #2795; logged as a PASS: no money on it; reviewed for calibration |
| 2742 | Tyrese Maxey ast under 6.0 | 9.0 | 0.601 (Medium) | lean | model 50%, market 55% | correlated | variance | same game script as #2738 (variance); own read: variance |
| 2743 | Day'Ron Sharpe ast under 3.5 | 5.0 | 0.5572 (Medium) | pass | model 52%, market 49% (against) | correlated | **untagged** | same game script as #2738 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2744 | Mikel Brown Jr. ast under 3.5 | 5.0 | 0.5523 (Medium) | pass | model 64%, market 55% | correlated | **untagged** | same game script as #2738 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2747 | Bobby Portis Jr. pra under 13.5 | 22.0 | 0.5499 (Medium) | pass | model 54%, market 51% | variance | **untagged** | root leg of a 4-leg script loss: #2747, #2749, #2777, #2789; logged as a PASS: no money on it; reviewed for calibration |
| 2749 | Giannis Antetokounmpo ast under 5.0 | 6.0 | 0.5632 (Medium) | pass | model 53%, market 50% (against) | correlated | **untagged** | same game script as #2747 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2751 | Deni Avdija pra under 36.5 | 39.0 | 0.5531 (Medium) | pass | model 56%, market 51% | variance | **untagged** | root leg of a 3-leg script loss: #2751, #2753, #2788; logged as a PASS: no money on it; reviewed for calibration |
| 2753 | Rudy Gobert pra under 21.5 | 36.0 | 0.5593 (Medium) | pass | model 52%, market 52% | correlated | **untagged** | same game script as #2751 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2757 | Saddiq Bey pra under 26.0 | 32.0 | 0.5432 (Medium) | pass | model 51%, market 51% | variance | **untagged** | root leg of a 6-leg script loss: #2757, #2758, #2759, #2760, #2787, #2794; logged as a PASS: no money on it; reviewed for calibration |
| 2758 | Derik Queen pra under 19.5 | 27.0 | 0.563 (Medium) | pass | model 52%, market 53% | correlated | **untagged** | same game script as #2757 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2759 | Will Richard pra under 11.5 | 15.0 | 0.5423 (Medium) | pass | model 55%, market 50% (against) | correlated | **untagged** | same game script as #2757 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2760 | Jeremiah Fears ra under 11.0 | 20.0 | 0.5793 (Medium) | pass | model 61%, market 60% | correlated | **untagged** | same game script as #2757 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2763 | Nikola Jokić pra under 47.5 | 50.0 | 0.5664 (Medium) | pass | model 56%, market 52% | variance | **untagged** | root leg of a 4-leg script loss: #2763, #2764, #2767, #2773; logged as a PASS: no money on it; reviewed for calibration |
| 2764 | Devin Booker pra under 31.5 | 32.0 | 0.5656 (Medium) | pass | model 59%, market 52% | correlated | **untagged** | same game script as #2763 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2767 | Jalen Green pra under 17.5 | 24.0 | 0.5618 (Medium) | pass | model 52%, market 53% | correlated | **untagged** | same game script as #2763 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2773 | Cameron Johnson reb over 3.5 | 0.0 | 0.5404 (Medium) | pass | model 55%, market 53% | correlated | **untagged** | same game script as #2763 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2774 | Javon Small ra under 8.5 | 17.0 | 0.5325 (Low) | pass | model 56%, market 56% | correlated | variance | same game script as #2720 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2777 | Giannis Antetokounmpo pr over 39.5 | 33.0 | 0.4559 (Low) | pass | model 37% (against), market 50% | correlated | variance | same game script as #2747 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2779 | Egor Dëmin ast under 2.5 | 4.0 | 0.4899 (Low) | pass | model 58%, market 49% (against) | correlated | role/lineup | same game script as #2738 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2786 | Joel Embiid pa under 25.5 | 38.0 | 0.4329 (Low) | pass | model 51%, market 49% (against) | correlated | variance | same game script as #2738 (variance); own read: model bias; we priced this side at 43%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2787 | Saddiq Bey pr under 23.5 | 29.0 | 0.5092 (Low) | pass | model 54%, market 52% | correlated | variance | same game script as #2757 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2788 | Ayo Dosunmu pa over 20.5 | 10.0 | 0.5338 (Low) | pass | model 57%, market 56% | correlated | variance | same game script as #2751 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2789 | Andrew Wiggins pts under 9.5 | 17.0 | 0.528 (Low) | pass | model 51%, market 52% | correlated | role/lineup | same game script as #2747 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2794 | Al Horford reb under 4.5 | 5.0 | 0.5166 (Low) | pass | model 72%, market 55% | correlated | variance | same game script as #2757 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2795 | Jaylen Brown ra under 10.5 | 17.0 | 0.5145 (Low) | pass | model 54%, market 54% | correlated | variance | same game script as #2738 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2798 | Jayson Tatum ra under 13.5 | 16.0 | 0.5067 (Low) | pass | model 65% | correlated | role/lineup | same game script as #2726 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2800 | Brayden Schenn nhl_sog over 1.5 | 1.0 | 0.4682 (Low) | pass | model 50% (against) | variance | **untagged** | we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2801 | Mika Zibanejad nhl_toi under 20.5 | 20.67 | 0.55 (Low) | pass | model 64% | variance | **untagged** | root leg of a 4-leg script loss: #2801, #2802, #2811, #2816; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2802 | Nick Suzuki nhl_toi under 20.25 | 21.42 | 0.5521 (Low) | pass | model 65% | correlated | **untagged** | same game script as #2801 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2803 | Matt Boldy nhl_sog over 3.5 | 3.0 | 0.4802 (Low) | pass | model 56% | variance | **untagged** | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2804 | Thomas Chabot nhl_sog over 1.5 | 1.0 | 0.4734 (Low) | pass | model 52% | variance | **untagged** | we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2808 | Dmitri Simashev nhl_pm under 0.5 | 1.0 | 0.5626 (Low) | pass | model 55% | variance | **untagged** | root leg of a 2-leg script loss: #2808, #2810; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2809 | Dylan Strome nhl_sog over 1.5 | 1.0 | 0.4802 (Low) | pass | model 56% | variance | **untagged** | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2810 | MacKenzie Weegar nhl_pm under 0.5 | 1.0 | 0.5538 (Low) | pass | model 51% | correlated | **untagged** | same game script as #2808 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2811 | Nick Suzuki nhl_fow over 9.5 | 7.0 | 0.4741 (Low) | pass | model 39% (against) | correlated | **untagged** | same game script as #2801 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2816 | Lane Hutson nhl_blocks under 1.5 | 4.0 | 0.4945 (Low) | pass | model 62%, market 53% | correlated | **untagged** | same game script as #2801 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2822 | Varvara Lepchenko tennis_games_won over 11.5 | 8.0 | 0.6316 (Low) | pass | model 61% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 2824 | Alicia Herrero Linana tennis_games_won over 11.5 | 4.0 | 0.7393 (Low) | pass | model 72% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #2721: Spencer 32 min vs 27 projected
- #2725: Spencer 32 min vs 27 projected; 9 ast
- #2728: Pritchard 32 min vs 24 projected
- #2742: 9 ast at projected minutes (35)
- #2774: 29 min vs 26 projected; 12 ast
- #2777: 33 in 29 min; priced 46%
- #2779: Demin 26 min vs 20 projected: the L35 minutes-outlier warning fired
- #2786: 37 pts; priced 43%
- #2787: 33 min as projected; 5-8 from three
- #2788: 3-11 FG in 30 min
- #2789: Wiggins 34 min vs 25 projected
- #2794: 5 vs 4.5 in 14 min
- #2795: 13 reb at projected minutes (33)
- #2798: Tatum 36 min vs 29 projected; 12 reb

Detail from the feeds:
- #2800 Brayden Schenn: error=HTTPError
- #2801 Mika Zibanejad: error=HTTPError
- #2802 Nick Suzuki: error=HTTPError
- #2803 Matt Boldy: error=HTTPError
- #2804 Thomas Chabot: error=HTTPError
- #2808 Dmitri Simashev: error=HTTPError
- #2809 Dylan Strome: error=HTTPError
- #2810 MacKenzie Weegar: error=HTTPError
- #2811 Nick Suzuki: error=HTTPError
- #2816 Lane Hutson: error=HTTPError

## 2026-11-15: 66 losses from 17 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 2577 | Quentin Grimes pra under 18.5 | 29.0 | 0.5998 (Medium) | pass | model 68%, market 60% | variance | **untagged** | root leg of a 11-leg script loss: #2577, #2579, #2580, #2581, #2582, #2583, #2586, #2587, #2588, #2589, #2658; logged as a PASS: no money on it; reviewed for calibration |
| 2579 | Khaman Maluach reb over 5.5 | 4.0 | 0.5545 (Medium) | pass | model 58%, market 51% | correlated | **untagged** | same game script as #2577 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2580 | Sandro Mamukelashvili reb over 4.5 | 2.0 | 0.5544 (Medium) | pass | model 54%, market 52% | correlated | **untagged** | same game script as #2577 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2581 | Collin Gillespie ast under 3.5 | 4.0 | 0.5642 (Medium) | pass | model 45% (against), market 49% (against) | correlated | **untagged** | same game script as #2577 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2582 | Miles Bridges ast under 2.5 | 3.0 | 0.5929 (Medium) | pass | model 50%, market 52% | correlated | **untagged** | same game script as #2577 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2583 | Collin Sexton ast under 2.5 | 3.0 | 0.582 (Medium) | pass | model 49% (against), market 51% | correlated | **untagged** | same game script as #2577 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2586 | Jake LaRavia ast under 2.5 | 3.0 | 0.6019 (Low) | pass | model 61% | correlated | **untagged** | same game script as #2577 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2587 | Oso Ighodaro reb over 5.0 | 2.0 | 0.5563 (Medium) | pass | model 55%, market 52% | correlated | **untagged** | same game script as #2577 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2588 | Devin Booker ast under 5.0 | 7.0 | 0.5659 (Medium) | pass | model 46% (against), market 49% (against) | correlated | **untagged** | same game script as #2577 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2589 | Jake LaRavia reb over 4.0 | 3.0 | 0.5463 (Medium) | pass | model 55%, market 50% | correlated | **untagged** | same game script as #2577 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2590 | Sion James pra under 13.5 | 15.0 | 0.5452 (Medium) | pass | model 57%, market 50% (against) | model bias | **untagged** | root leg of a 7-leg script loss: #2590, #2591, #2594, #2595, #2596, #2665, #2675; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2591 | Moussa Diabaté ra under 11.5 | 14.0 | 0.543 (Medium) | pass | model 64%, market 55% | correlated | **untagged** | same game script as #2590 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2594 | Kris Dunn pts under 6.5 | 7.0 | 0.5434 (Medium) | pass | model 56%, market 52% | correlated | **untagged** | same game script as #2590 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2595 | Max Strus reb over 3.5 | 3.0 | 0.5577 (Medium) | pass | model 58%, market 51% | correlated | **untagged** | same game script as #2590 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2596 | Keaton Wagler ast under 2.5 | 5.0 | 0.6085 (Medium) | lean | model 49% (against), market 54% | correlated | role/lineup | same game script as #2590 (model bias); own read: variance |
| 2598 | Dylan Harper pra under 29.5 | 44.0 | 0.6688 (High) | pass | model 76%, market 67% | variance | **untagged** | root leg of a 8-leg script loss: #2598, #2599, #2600, #2601, #2602, #2603, #2605, #2670; logged as a PASS: no money on it; reviewed for calibration |
| 2599 | Stephon Castle pra under 28.5 | 33.0 | 0.5796 (Medium) | pass | model 71%, market 58% | correlated | **untagged** | same game script as #2598 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2600 | Dylan Harper pa under 23.5 | 35.0 | 0.6187 (Medium) | pass | model 72%, market 66% | correlated | **untagged** | same game script as #2598 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2601 | Stephon Castle pr under 22.5 | 24.0 | 0.5969 (Medium) | pass | model 71%, market 60% | correlated | role/lineup | same game script as #2598 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2602 | Dylan Harper pts under 18.5 | 31.0 | 0.6426 (Medium) | pass | model 73%, market 64% | correlated | **untagged** | same game script as #2598 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2603 | Stephon Castle pts under 16.5 | 20.0 | 0.5651 (Medium) | pass | model 67%, market 56% | correlated | **untagged** | same game script as #2598 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2605 | Mo Bamba pts under 7.5 | 26.0 | 0.5503 (Medium) | pass | model 54%, market 53% | correlated | **untagged** | same game script as #2598 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2607 | Karl-Anthony Towns pra under 36.5 | 48.0 | 0.5523 (Medium) | pass | model 58%, market 50% | variance | **untagged** | root leg of a 4-leg script loss: #2607, #2609, #2611, #2673; logged as a PASS: no money on it; reviewed for calibration |
| 2609 | Immanuel Quickley ast under 5.0 | 6.0 | 0.5968 (Low) | pass | model 48% (against), market 52% | correlated | **untagged** | same game script as #2607 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2611 | Ja'Kobe Walter reb over 3.5 | 2.0 | 0.5579 (Medium) | pass | model 56%, market 52% | correlated | **untagged** | same game script as #2607 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2616 | Zaccharie Risacher pra under 11.5 | 23.0 | 0.5525 (Medium) | pass | model 53%, market 52% | variance | **untagged** | root leg of a 3-leg script loss: #2616, #2617, #2621; logged as a PASS: no money on it; reviewed for calibration |
| 2617 | Zaccharie Risacher pts under 7.5 | 18.0 | 0.5527 (Medium) | pass | model 60%, market 52% | correlated | **untagged** | same game script as #2616 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2621 | Payton Pritchard ast under 4.0 | 6.0 | 0.6082 (Medium) | pass | model 54%, market 52% | correlated | **untagged** | same game script as #2616 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2623 | Amen Thompson pra under 29.5 | 40.0 | 0.5676 (Medium) | pass | model 58%, market 52% | variance | **untagged** | root leg of a 9-leg script loss: #2623, #2625, #2629, #2630, #2631, #2633, #2635, #2636, #2637; logged as a PASS: no money on it; reviewed for calibration |
| 2625 | AJ Dybantsa pra under 23.5 | 24.0 | 0.558 (Medium) | pass | model 56%, market 52% | correlated | **untagged** | same game script as #2623 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2629 | Amen Thompson pts under 17.5 | 26.0 | 0.5591 (Medium) | pass | model 58%, market 53% | correlated | **untagged** | same game script as #2623 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2630 | AJ Dybantsa pts under 15.5 | 16.0 | 0.5486 (Medium) | pass | model 58%, market 52% | correlated | **untagged** | same game script as #2623 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2631 | Alperen Şengün reb over 9.0 | 8.0 | 0.5529 (Medium) | pass | model 52%, market 52% | correlated | **untagged** | same game script as #2623 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2633 | Amen Thompson ast under 4.5 | 7.0 | 0.6049 (Medium) | pass | model 58%, market 51% | correlated | opportunity | same game script as #2623 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2635 | Alex Sarr ast under 1.5 | 2.0 | 0.5488 (Medium) | pass | model 42% (against), market 48% (against) | correlated | **untagged** | same game script as #2623 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2636 | Kevin Durant reb over 5.0 | 4.0 | 0.5616 (Medium) | pass | model 52%, market 53% | correlated | variance | same game script as #2623 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2637 | Reed Sheppard ast under 4.0 | 6.0 | 0.5665 (Medium) | pass | model 74%, market 57% | correlated | **untagged** | same game script as #2623 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2642 | Brayden Burries pra under 20.5 | 25.0 | 0.555 (Medium) | pass | model 57%, market 51% | variance | role/lineup | root leg of a 4-leg script loss: #2642, #2648, #2649, #2664; logged as a PASS: no money on it; reviewed for calibration |
| 2648 | Jaime Jaquez Jr. ast under 3.5 | 4.0 | 0.5962 (Medium) | pass | model 53%, market 51% | correlated | **untagged** | same game script as #2642 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2649 | Nickeil Alexander-Walker tpm over 3.5 | 2.0 | 0.5457 (Medium) | pass | model 59%, market 53% | correlated | **untagged** | same game script as #2642 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2653 | Darius Acuff Jr. pts under 23.5 | 26.0 | 0.5506 (Medium) | pass | model 60%, market 52% | variance | **untagged** | root leg of a 2-leg script loss: #2653, #2662; logged as a PASS: no money on it; reviewed for calibration |
| 2658 | Ziaire Williams pra over 12.5 | 11.0 | 0.4223 (Low) | pass | model 59%, market 48% (against) | correlated | variance | same game script as #2577 (variance); own read: model bias; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2662 | Domantas Sabonis pra over 30.5 | 27.0 | 0.3866 (Low) | pass | model 29% (against), market 51% | correlated | variance | same game script as #2653 (variance); own read: variance; we priced this side at 39%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2664 | Jalen Johnson reb under 9.5 | 11.0 | 0.4257 (Low) | pass | model 56%, market 48% (against) | correlated | variance | same game script as #2642 (variance); own read: model bias; we priced this side at 43%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2665 | Coby White pr under 16.5 | 21.0 | 0.4587 (Low) | pass | model 64%, market 46% (against) | correlated | variance | same game script as #2590 (model bias); own read: model bias; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2670 | Mo Bamba ra under 8.5 | 9.0 | 0.536 (Low) | pass | model 72%, market 54% | correlated | role/lineup | same game script as #2598 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2673 | OG Anunoby pr under 22.5 | 30.0 | 0.5142 (Low) | pass | model 65%, market 51% | correlated | role/lineup | same game script as #2607 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2675 | Moussa Diabaté pr under 18.5 | 24.0 | 0.5037 (Low) | pass | model 62%, market 50% | correlated | variance | same game script as #2590 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2676 | Leo Carlsson nhl_assists over 0.5 | 0.0 | 0.5494 (Low) | pass | model 48% (against), market 53% | variance | **untagged** | root leg of a 2-leg script loss: #2676, #2697; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2677 | Leon Draisaitl nhl_pm under 0.5 | 3.0 | 0.5829 (Low) | pass | model 64% | variance | **untagged** | root leg of a 3-leg script loss: #2677, #2686, #2687; logged as a PASS: no money on it; reviewed for calibration |
| 2680 | Noah Dobson nhl_sog over 1.5 | 1.0 | 0.4726 (Low) | pass | model 57% | variance | **untagged** | root leg of a 4-leg script loss: #2680, #2681, #2703, #2704; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2681 | Lane Hutson nhl_sog over 1.5 | 1.0 | 0.4887 (Low) | pass | model 57%, market 51% | correlated | **untagged** | same game script as #2680 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2686 | Cam York nhl_blocks over 1.5 | 0.0 | 0.4179 (Low) | pass | model 42% (against), market 51% | correlated | **untagged** | same game script as #2677 (variance); own read: variance; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2687 | Nick Seeler nhl_blocks over 1.5 | 1.0 | 0.4662 (Low) | pass | model 62%, market 52% | correlated | **untagged** | same game script as #2677 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2689 | Michael Misa nhl_sog under 1.5 | 2.0 | 0.4328 (Low) | pass | model 48% (against), market 49% (against) | variance | **untagged** | root leg of a 2-leg script loss: #2689, #2694; we priced this side at 43%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2690 | Parker Wotherspoon nhl_pm under 0.5 | 1.0 | 0.5632 (Low) | pass | model 54% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2691 | Matthew Tkachuk nhl_assists over 0.5 | 0.0 | 0.54 (Low) | pass | model 47% (against), market 52% | variance | **untagged** | root leg of a 3-leg script loss: #2691, #2696, #2702; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2694 | Jacob Trouba nhl_sog under 1.5 | 2.0 | 0.4771 (Low) | pass | model 47% (against), market 55% | correlated | **untagged** | same game script as #2689 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2696 | Sandis Vilmanis nhl_hits over 2.5 | 1.0 | 0.4776 (Low) | pass | model 41% (against) | correlated | **untagged** | same game script as #2691 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2697 | Alex Killorn nhl_sog under 1.5 | 3.0 | 0.4662 (Low) | pass | model 50% (against), market 53% | correlated | **untagged** | same game script as #2676 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2702 | Mikko Rantanen nhl_sog under 2.0 | 3.0 | 0.4771 (Low) | pass | model 68%, market 50% (against) | correlated | **untagged** | same game script as #2691 (variance); own read: model bias; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2703 | Gabe Perreault nhl_sog over 1.5 | 0.0 | 0.4669 (Low) | pass | model 55% | correlated | **untagged** | same game script as #2680 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2704 | Adam Fox nhl_sog over 1.5 | 1.0 | 0.4616 (Low) | pass | model 52% | correlated | **untagged** | same game script as #2680 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2713 | Shintaro Mochizuki tennis_games under 21.5 | 32.0 | 0.5628 (Low) | pass | model 56% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 2714 | Andrea Guerrieri tennis_games under 22.0 | 23.0 | 0.5412 (Low) | pass | model 54% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 2717 | Nuria Brancaccio tennis_games over 19.5 | 18.0 | 0.5079 (Low) | pass | model 54%, market 50% (against) | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #2596: Wagler 28 min vs 19 projected
- #2601: Castle 35 min vs 24.5 projected
- #2633: Thompson 29 min vs 35 projected in a 28-point win, still 7 ast
- #2636: 4 reb in 30 min of a 28-point win
- #2642: Burries 29 min vs 24 projected
- #2658: 19 min vs 24.5 projected; priced 42%
- #2662: 27 vs 30.5; priced 39% (minutes warning fired)
- #2664: 11 reb at projected minutes; priced 43%
- #2665: 21 pts in 20 min (as projected); priced 46%
- #2670: Bamba 36 min vs 19 projected; 9 vs 8.5
- #2673: Anunoby 44 min vs 28.5 projected
- #2675: 26 min as projected; 12 reb

Detail from the feeds:
- #2676 Leo Carlsson: error=HTTPError
- #2677 Leon Draisaitl: error=HTTPError
- #2680 Noah Dobson: error=HTTPError
- #2681 Lane Hutson: error=HTTPError
- #2686 Cam York: error=HTTPError
- #2687 Nick Seeler: error=HTTPError
- #2689 Michael Misa: error=HTTPError
- #2690 Parker Wotherspoon: error=HTTPError
- #2691 Matthew Tkachuk: error=HTTPError
- #2694 Jacob Trouba: error=HTTPError
- #2696 Sandis Vilmanis: error=HTTPError
- #2697 Alex Killorn: error=HTTPError
- #2702 Mikko Rantanen: error=HTTPError
- #2703 Gabe Perreault: error=HTTPError
- #2704 Adam Fox: error=HTTPError

## 2026-11-14: 32 losses from 15 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 2493 | Christian Braun pr under 16.5 | 24.0 | 0.5413 (Medium) | pass | model 57%, market 53% | variance | **untagged** | root leg of a 3-leg script loss: #2493, #2494, #2532; logged as a PASS: no money on it; reviewed for calibration |
| 2494 | Cameron Johnson ra under 5.5 | 7.0 | 0.5419 (Medium) | pass | model 51%, market 57% | correlated | **untagged** | same game script as #2493 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2498 | Kyrie Irving ast under 4.0 | 5.0 | 0.5664 (Medium) | lean | model 49% (against), market 48% (against) | variance | role/lineup | root leg of a 2-leg script loss: #2498, #2530 |
| 2507 | Julius Randle ast under 4.5 | 5.0 | 0.5863 (Medium) | lean | model 53%, market 50% (against) | model bias | variance | root leg of a 4-leg script loss: #2507, #2508, #2519, #2534; model was on our side, the market was against it, and the market was right |
| 2508 | Day'Ron Sharpe ast under 4.0 | 5.0 | 0.5425 (Medium) | pass | model 64%, market 54% | correlated | **untagged** | same game script as #2507 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2513 | LaMelo Ball ra under 11.5 | 14.0 | 0.5464 (Medium) | pass | model 59%, market 55% | variance | variance | root leg of a 3-leg script loss: #2513, #2515, #2518; logged as a PASS: no money on it; reviewed for calibration |
| 2515 | Matas Buzelis ra under 7.5 | 11.0 | 0.547 (Medium) | pass | model 66%, market 55% | correlated | **untagged** | same game script as #2513 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2518 | Jonathan Kuminga ast under 2.5 | 3.0 | 0.5581 (Medium) | pass | model 45% (against), market 48% (against) | correlated | **untagged** | same game script as #2513 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2519 | Cam Spencer pra under 24.5 | 26.0 | 0.5061 (Low) | pass | model 76%, market 51% | correlated | role/lineup | same game script as #2507 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2523 | Kevin Huerter reb under 3.5 | 4.0 | 0.4627 (Low) | pass | model 55%, market 52% | variance | role/lineup | we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2530 | Kyrie Irving ra under 8.0 | 11.0 | 0.491 (Low) | pass | model 53%, market 50% (against) | correlated | role/lineup | same game script as #2498 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2532 | Jordan Poole pts under 10.5 | 14.0 | 0.5286 (Low) | pass | model 57% | correlated | variance | same game script as #2493 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2534 | Day'Ron Sharpe pr under 16.5 | 27.0 | 0.5162 (Low) | pass | model 60%, market 52% | correlated | role/lineup | same game script as #2507 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2536 | Zach Benson nhl_points over 0.5 | 0.0 | 0.5834 (Low) | pass | model 46% (against), market 54% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2538 | Jack Roslovic nhl_points over 0.5 | 0.0 | 0.582 (Medium) | lean | model 49% (against), market 53% | variance | **untagged** | root leg of a 2-leg script loss: #2538, #2555; closest possible loss (missed by the minimum) |
| 2539 | Jordan Kyrou nhl_points over 0.5 | 0.0 | 0.5927 (Low) | pass | model 44% (against), market 56% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2540 | Evgeni Malkin nhl_points over 0.5 | 0.0 | 0.5947 (Medium) | lean | model 56%, market 53% | variance | **untagged** | root leg of a 4-leg script loss: #2540, #2541, #2566, #2571; closest possible loss (missed by the minimum) |
| 2541 | Jake Sanderson nhl_points over 0.5 | 0.0 | 0.5915 (Medium) | pass | model 50%, market 54% | correlated | **untagged** | same game script as #2540 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2544 | Jackson LaCombe nhl_assists over 0.5 | 0.0 | 0.5431 (Low) | pass | model 49% (against), market 53% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2547 | Andrew Peeke nhl_blocks under 1.5 | 2.0 | 0.4656 (Low) | pass | model 57%, market 50% | variance | **untagged** | root leg of a 2-leg script loss: #2547, #2569; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2549 | Ross Johnston nhl_hits over 3.5 | 1.0 | 0.4574 (Low) | pass | model 30% (against) | variance | **untagged** | we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2550 | Elias Lindholm nhl_points over 0.5 | 0.0 | 0.5543 (Low) | pass | model 47% (against), market 50% | variance | **untagged** | root leg of a 2-leg script loss: #2550, #2563; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2551 | Adam Fantilli nhl_points under 0.5 | 1.0 | 0.4999 (Low) | pass | model 62%, market 46% (against) | model bias | **untagged** | root leg of a 4-leg script loss: #2551, #2553, #2560, #2567; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2553 | Zach Werenski nhl_toi over 27.75 | 24.55 | 0.3982 (Low) | pass | model 24% (against) | correlated | **untagged** | same game script as #2551 (model bias); own read: variance; we priced this side at 40%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2555 | Colton Dach nhl_sog over 1.5 | 0.0 | 0.5301 (Low) | pass | model 55%, market 52% | correlated | **untagged** | same game script as #2538 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2560 | Tyson Foerster nhl_sog over 1.5 | 1.0 | 0.5189 (Low) | pass | model 59%, market 50% (against) | correlated | **untagged** | same game script as #2551 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2562 | Alex DeBrincat nhl_hits over 0.5 | 0.0 | 0.515 (Low) | pass | model 57% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2563 | Matt Boldy nhl_sog over 3.5 | 3.0 | 0.5138 (Low) | pass | model 56%, market 50% | correlated | **untagged** | same game script as #2550 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2566 | Tim Stutzle nhl_toi over 21.5 | 19.72 | 0.504 (Low) | pass | model 73% | correlated | **untagged** | same game script as #2540 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2567 | Owen Tippett nhl_blocks under 0.5 | 1.0 | 0.4757 (Low) | pass | model 64% | correlated | **untagged** | same game script as #2551 (model bias); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2569 | Macklin Celebrini nhl_blocks over 0.5 | 0.0 | 0.441 (Low) | pass | model 59% | correlated | **untagged** | same game script as #2547 (variance); own read: variance; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2571 | Thomas Chabot nhl_blocks over 1.5 | 0.0 | 0.4396 (Low) | pass | model 62%, market 49% (against) | correlated | **untagged** | same game script as #2540 (variance); own read: model bias; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |

Lessons:
- #2498: Irving 37 min vs 30 projected; 5 vs 4
- #2507: minutes warning fired (28 vs 32 last 5); 31 min, 5 vs 4.5
- #2513: 30 min as projected; 8 reb
- #2519: Spencer 34 min vs 23 projected
- #2523: Huerter 38 min vs 28 projected; 4 vs 3.5
- #2530: Irving 37 min vs 30 projected
- #2532: 24 min vs 20 projected; 14 on 3-7 FG
- #2534: Sharpe 28 min vs 20 projected; 11 reb

Detail from the feeds:
- #2536 Zach Benson: error=HTTPError
- #2538 Jack Roslovic: error=HTTPError
- #2539 Jordan Kyrou: error=HTTPError
- #2540 Evgeni Malkin: error=HTTPError
- #2541 Jake Sanderson: error=HTTPError
- #2544 Jackson LaCombe: error=HTTPError
- #2547 Andrew Peeke: error=HTTPError
- #2549 Ross Johnston: error=HTTPError
- #2550 Elias Lindholm: error=HTTPError
- #2551 Adam Fantilli: error=HTTPError
- #2553 Zach Werenski: error=HTTPError
- #2555 Colton Dach: error=HTTPError
- #2560 Tyson Foerster: error=HTTPError
- #2562 Alex DeBrincat: error=HTTPError
- #2563 Matt Boldy: error=HTTPError
- #2566 Tim Stutzle: error=HTTPError
- #2567 Owen Tippett: error=HTTPError
- #2569 Macklin Celebrini: error=HTTPError
- #2571 Thomas Chabot: error=HTTPError

## 2026-11-13: 62 losses from 20 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 2367 | Ivica Zubac reb under 10.0 | 13.0 | 0.5479 (Medium) | pass | model 84%, market 55% | variance | **untagged** | root leg of a 5-leg script loss: #2367, #2369, #2433, #2438, #2442; logged as a PASS: no money on it; reviewed for calibration |
| 2369 | Kelly Oubre Jr. reb under 4.0 | 5.0 | 0.5957 (Medium) | pass | model 89%, market 60% | correlated | **untagged** | same game script as #2367 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2372 | Franz Wagner pra under 38.5 | 56.0 | 0.5405 (Medium) | pass | model 50%, market 52% | variance | **untagged** | root leg of a 6-leg script loss: #2372, #2374, #2375, #2376, #2379, #2440; logged as a PASS: no money on it; reviewed for calibration |
| 2374 | Jaime Jaquez Jr. pra under 21.5 | 32.0 | 0.5518 (Medium) | pass | model 52%, market 53% | correlated | **untagged** | same game script as #2372 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2375 | Kyle Kuzma pra under 18.5 | 20.0 | 0.5474 (Medium) | pass | model 56%, market 51% | correlated | **untagged** | same game script as #2372 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2376 | Myles Turner pts under 9.5 | 14.0 | 0.551 (Medium) | pass | model 59%, market 52% | correlated | **untagged** | same game script as #2372 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2379 | Anthony Black tpm over 1.5 | 1.0 | 0.5402 (Medium) | pass | model 55%, market 53% | correlated | **untagged** | same game script as #2372 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2381 | Jerami Grant pts under 11.5 | 22.0 | 0.5446 (Medium) | pass | model 55%, market 52% | variance | **untagged** | root leg of a 2-leg script loss: #2381, #2426; logged as a PASS: no money on it; reviewed for calibration |
| 2385 | Josh Giddey pra under 28.5 | 39.0 | 0.5696 (Medium) | pass | model 60%, market 53% | variance | **untagged** | root leg of a 7-leg script loss: #2385, #2387, #2388, #2389, #2392, #2431, #2432; logged as a PASS: no money on it; reviewed for calibration |
| 2387 | Jalen Johnson ra under 16.5 | 21.0 | 0.5413 (Medium) | pass | model 60%, market 53% | correlated | **untagged** | same game script as #2385 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2388 | Josh Giddey pts under 13.5 | 15.0 | 0.5524 (Medium) | pass | model 58%, market 52% | correlated | **untagged** | same game script as #2385 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2389 | Josh Giddey ast under 8.5 | 14.0 | 0.6252 (Medium) | lean | model 54%, market 54% | correlated | role/lineup | same game script as #2385 (variance); own read: variance |
| 2392 | Aaron Wiggins ast under 2.5 | 3.0 | 0.612 (Medium) | pass | model 58%, market 51% | correlated | **untagged** | same game script as #2385 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2393 | James Harden pra under 28.5 | 34.0 | 0.544 (Medium) | pass | model 54%, market 51% | variance | **untagged** | root leg of a 5-leg script loss: #2393, #2395, #2425, #2439, #2441; logged as a PASS: no money on it; reviewed for calibration |
| 2395 | Donovan Mitchell ast under 5.5 | 7.0 | 0.6019 (Low) | pass | model 48% (against), market 52% | correlated | **untagged** | same game script as #2393 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2399 | Keyonte George ast under 5.5 | 7.0 | 0.5525 (Medium) | pass | model 41% (against), market 48% (against) | variance | **untagged** | root leg of a 5-leg script loss: #2399, #2400, #2403, #2404, #2436; logged as a PASS: no money on it; reviewed for calibration |
| 2400 | Ace Bailey reb over 5.0 | 3.0 | 0.5734 (Medium) | pass | model 61%, market 54% | correlated | **untagged** | same game script as #2399 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2403 | Isaiah Collier ast under 3.5 | 5.0 | 0.5607 (Medium) | pass | model 44% (against), market 48% (against) | correlated | **untagged** | same game script as #2399 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2404 | Reed Sheppard ast under 2.5 | 3.0 | 0.6173 (Medium) | lean | model 57%, market 52% | correlated | variance | same game script as #2399 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 2406 | Stephon Castle pts under 16.5 | 32.0 | 0.5551 (Medium) | pass | model 68%, market 56% | variance | **untagged** | root leg of a 3-leg script loss: #2406, #2409, #2430; logged as a PASS: no money on it; reviewed for calibration |
| 2409 | Stephon Castle ast under 5.5 | 6.0 | 0.5959 (Medium) | pass | model 57%, market 50% (against) | correlated | variance | same game script as #2406 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2411 | Deni Avdija pra under 37.5 | 44.0 | 0.5417 (Medium) | pass | model 52%, market 52% | variance | **untagged** | root leg of a 4-leg script loss: #2411, #2416, #2445, #2446; logged as a PASS: no money on it; reviewed for calibration |
| 2416 | De'Andre Hunter ast under 1.5 | 2.0 | 0.6032 (Medium) | lean | model 54%, market 51% | correlated | role/lineup | same game script as #2411 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 2417 | Jared McCain pr under 18.5 | 27.0 | 0.5624 (Medium) | pass | model 61%, market 55% | variance | **untagged** | root leg of a 8-leg script loss: #2417, #2418, #2419, #2420, #2421, #2424, #2435, #2447; logged as a PASS: no money on it; reviewed for calibration |
| 2418 | Jared McCain pts under 14.5 | 23.0 | 0.5439 (Medium) | pass | model 58%, market 51% | correlated | **untagged** | same game script as #2417 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2419 | Brook Lopez pts under 11.5 | 26.0 | 0.5555 (Medium) | pass | model 54%, market 53% | correlated | **untagged** | same game script as #2417 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2420 | Keaton Wagler pts under 10.5 | 14.0 | 0.5542 (Medium) | pass | model 56%, market 53% | correlated | **untagged** | same game script as #2417 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2421 | Derrick Jones Jr. pts under 10.5 | 14.0 | 0.5539 (Medium) | pass | model 59%, market 52% | correlated | **untagged** | same game script as #2417 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2424 | Alex Caruso ast under 2.5 | 4.0 | 0.6014 (Medium) | pass | model 51%, market 52% | correlated | **untagged** | same game script as #2417 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2425 | Jaylon Tyson pr under 16.5 | 19.0 | 0.5212 (Low) | pass | model 67%, market 52% | correlated | role/lineup | same game script as #2393 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2426 | Saddiq Bey ra under 7.5 | 10.0 | 0.453 (Low) | pass | model 61%, market 45% (against) | correlated | variance | same game script as #2381 (variance); own read: model bias; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2430 | Draymond Green ast over 5.5 | 3.0 | 0.5077 (Low) | pass | model 56%, market 54% | correlated | opportunity | same game script as #2406 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2431 | Josh Giddey pr under 19.5 | 25.0 | 0.5122 (Low) | pass | model 60%, market 51% | correlated | role/lineup | same game script as #2385 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2432 | Jalen Johnson reb under 9.5 | 11.0 | 0.5162 (Low) | pass | model 68%, market 52% | correlated | role/lineup | same game script as #2385 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2433 | Obi Toppin pra over 15.5 | 13.0 | 0.3908 (Low) | pass | model 37% (against) | correlated | variance | same game script as #2367 (variance); own read: variance; we priced this side at 39%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2435 | Isaiah Hartenstein pa under 13.5 | 27.0 | 0.4614 (Low) | pass | model 59% | correlated | role/lineup | same game script as #2417 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2436 | Isaiah Collier pr over 8.5 | 5.0 | 0.4963 (Low) | pass | model 57%, market 50% (against) | correlated | variance | same game script as #2399 (variance); own read: model bias; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2438 | Jalen Brunson ra under 9.5 | 12.0 | 0.495 (Low) | pass | model 65%, market 50% (against) | correlated | role/lineup | same game script as #2367 (variance); own read: model bias; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2439 | Bam Adebayo ra under 12.5 | 17.0 | 0.4883 (Low) | pass | model 47% (against) | correlated | variance | same game script as #2393 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2440 | Anthony Black reb over 5.0 | 2.0 | 0.537 (Low) | pass | model 58%, market 50% | correlated | variance | same game script as #2372 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2441 | Mario Hezonja reb over 4.5 | 4.0 | 0.5362 (Low) | pass | model 55%, market 51% | correlated | role/lineup | same game script as #2393 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2442 | Mikal Bridges pts under 8.5 | 18.0 | 0.526 (Low) | pass | model 63%, market 53% | correlated | role/lineup | same game script as #2367 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2445 | Robert Williams III ra under 7.5 | 8.0 | 0.5205 (Low) | pass | model 52%, market 53% | correlated | variance | same game script as #2411 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2446 | Keegan Murray pa under 12.5 | 20.0 | 0.5192 (Low) | pass | model 68%, market 55% | correlated | role/lineup | same game script as #2411 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2447 | Darius Garland reb under 2.5 | 4.0 | 0.5162 (Low) | pass | model 70%, market 52% | correlated | role/lineup | same game script as #2417 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2452 | Brandt Clarke nhl_sog over 1.5 | 1.0 | 0.501 (Low) | pass | model 58% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2454 | Jack Hughes nhl_sog over 3.5 | 2.0 | 0.4981 (Low) | pass | model 56% | variance | **untagged** | root leg of a 2-leg script loss: #2454, #2480; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2456 | Trevor Connelly nhl_sog under 2.0 | 4.0 | 0.5627 (Low) | pass | model 68%, market 62% | variance | **untagged** | root leg of a 2-leg script loss: #2456, #2466; logged as a PASS: no money on it; reviewed for calibration |
| 2458 | Tye Kartye nhl_points over 0.5 | 0.0 | 0.5341 (Low) | pass | model 53%, market 48% (against) | model bias | **untagged** | logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2461 | Josh Morrissey nhl_assists under 0.5 | 1.0 | 0.5202 (Low) | pass | model 60% | variance | **untagged** | root leg of a 3-leg script loss: #2461, #2470, #2472; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2466 | Nick Perbix nhl_blocks over 1.5 | 0.0 | 0.4739 (Low) | pass | model 51%, market 46% (against) | correlated | **untagged** | same game script as #2456 (variance); own read: model bias; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2470 | Kyle Connor nhl_assists under 0.5 | 1.0 | 0.5188 (Low) | pass | model 59% | correlated | **untagged** | same game script as #2461 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2472 | Frank Nazar nhl_sog over 1.5 | 1.0 | 0.5024 (Low) | pass | model 58% | correlated | **untagged** | same game script as #2461 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2474 | Viktor Arvidsson nhl_sog over 2.5 | 1.0 | 0.4789 (Low) | pass | model 47% (against) | variance | **untagged** | root leg of a 2-leg script loss: #2474, #2475; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2475 | Jake Guentzel nhl_sog under 2.5 | 3.0 | 0.4344 (Low) | pass | model 52% | correlated | **untagged** | same game script as #2474 (variance); own read: variance; we priced this side at 43%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2476 | William Nylander nhl_sog over 2.5 | 1.0 | 0.4759 (Low) | pass | model 45% (against) | variance | **untagged** | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2480 | Jakob Chychrun nhl_sog over 2.5 | 2.0 | 0.4884 (Low) | pass | model 51% | correlated | **untagged** | same game script as #2454 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2484 | Aryna Sabalenka tennis_games_won over 12.5 | 10.0 | 0.4071 (Low) | pass | model 41% (against) | variance | **untagged** | we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2485 | Taylor Fritz tennis_games under 22.5 | 31.0 | 0.5215 (Low) | pass | model 61%, market 50% (against) | variance | **untagged** | root leg of a 2-leg script loss: #2485, #2486; logged as a PASS: no money on it; reviewed for calibration |
| 2486 | Thiago Agustin Tirante tennis_games_won under 9.5 | 14.0 | 0.547 (Low) | pass | model 55% | correlated | **untagged** | same game script as #2485 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2488 | Mirra Andreeva tennis_games over 22.0 | 19.0 | 0.4828 (Low) | pass | model 42% (against), market 50% (against) | variance | **untagged** | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2490 | Ben Shelton tennis_games under 25.5 | 26.0 | 0.6056 (Low) | pass | model 61% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #2389: Giddey 39 min vs 28 projected; 14 ast
- #2404: 3 vs 2.5 in 19 min (as projected)
- #2409: 6 vs 5.5 in 25 min of a 38-point win
- #2416: Hunter 42 min vs 28 projected (L28 minutes warning fired); 2 ast
- #2425: Tyson 30 min vs 22 projected (Mobley out)
- #2426: 35 min, 10 reb; priced 45%
- #2430: Draymond 16 min vs 25 projected in a 38-point loss
- #2431: Giddey 39 min vs 28 projected; 14 ast
- #2432: Jalen Johnson 40 min vs 32 projected
- #2433: 13 in 16 min; priced 39%
- #2435: Hartenstein 30 min vs 23 projected; 16 reb
- #2436: 1-4 FG in 16 min (as projected)
- #2438: Brunson 36 min vs 30 projected; 11 ast
- #2439: 38 min vs 34 projected; 14 reb
- #2440: 2 reb in 37 min
- #2441: Hezonja 9 min vs 19 projected
- #2442: Mikal Bridges 29 min vs 20 projected
- #2445: 8 vs 7.5 at projected minutes
- #2446: Murray 40 min vs 21 projected (L28 minutes warning fired)
- #2447: Garland 37 min vs 29 projected; 4 reb

Detail from the feeds:
- #2452 Brandt Clarke: error=HTTPError
- #2454 Jack Hughes: error=HTTPError
- #2456 Trevor Connelly: error=HTTPError
- #2458 Tye Kartye: error=HTTPError
- #2461 Josh Morrissey: error=HTTPError
- #2466 Nick Perbix: error=HTTPError
- #2470 Kyle Connor: error=HTTPError
- #2472 Frank Nazar: error=HTTPError
- #2474 Viktor Arvidsson: error=HTTPError
- #2475 Jake Guentzel: error=HTTPError
- #2476 William Nylander: error=HTTPError
- #2480 Jakob Chychrun: error=HTTPError

## 2026-11-12: 42 losses from 12 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 2285 | VJ Edgecombe pr under 20.5 | 23.0 | 0.5494 (Medium) | pass | model 55%, market 54% | variance | **untagged** | root leg of a 4-leg script loss: #2285, #2287, #2289, #2318; logged as a PASS: no money on it; reviewed for calibration |
| 2287 | Collin Murray-Boyles pts under 12.5 | 14.0 | 0.5454 (Medium) | pass | model 54%, market 51% | correlated | **untagged** | same game script as #2285 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2289 | Tyrese Maxey ast under 6.0 | 8.0 | 0.6247 (Medium) | lean | model 52%, market 53% | correlated | variance | same game script as #2285 (variance); own read: variance |
| 2290 | Anthony Davis pra under 34.5 | 49.0 | 0.5766 (Medium) | pass | model 61%, market 54% | variance | **untagged** | root leg of a 9-leg script loss: #2290, #2291, #2292, #2293, #2294, #2295, #2297, #2298, #2331; logged as a PASS: no money on it; reviewed for calibration |
| 2291 | Anthony Davis pts under 21.5 | 30.0 | 0.5607 (Medium) | pass | model 58%, market 52% | correlated | **untagged** | same game script as #2290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2292 | Daniss Jenkins pts under 14.5 | 21.0 | 0.5572 (Medium) | pass | model 57%, market 52% | correlated | **untagged** | same game script as #2290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2293 | Trae Young ra under 10.5 | 16.0 | 0.5552 (Medium) | pass | model 58%, market 53% | correlated | **untagged** | same game script as #2290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2294 | Tre Johnson pts under 9.5 | 13.0 | 0.5486 (Medium) | pass | model 50%, market 52% | correlated | **untagged** | same game script as #2290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2295 | Cade Cunningham ast under 8.5 | 11.0 | 0.6051 (Medium) | lean | model 53%, market 50% | correlated | opportunity | same game script as #2290 (variance); own read: variance |
| 2297 | Kyshawn George ast under 4.0 | 5.0 | 0.6127 (Low) | pass | model 48% (against), market 52% | correlated | **untagged** | same game script as #2290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2298 | Ausar Thompson ast under 4.0 | 11.0 | 0.569 (Medium) | pass | model 44% (against), market 48% (against) | correlated | **untagged** | same game script as #2290 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2300 | LaMelo Ball ra under 10.5 | 12.0 | 0.5497 (Medium) | pass | model 60%, market 52% | variance | variance | root leg of a 9-leg script loss: #2300, #2301, #2303, #2304, #2305, #2306, #2309, #2310, #2326; logged as a PASS: no money on it; reviewed for calibration |
| 2301 | Naji Marshall pts under 9.5 | 13.0 | 0.5493 (Medium) | pass | model 50%, market 52% | correlated | **untagged** | same game script as #2300 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2303 | Trey Lyles pr over 9.5 | 2.0 | 0.5848 (Medium) | pass | model 68%, market 58% | correlated | **untagged** | same game script as #2300 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2304 | Jaden McDaniels ra under 9.0 | 12.0 | 0.6031 (Medium) | pass | model 56%, market 60% | correlated | **untagged** | same game script as #2300 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2305 | Caleb Martin pra under 7.5 | 14.0 | 0.5425 (Medium) | pass | model 54%, market 52% | correlated | **untagged** | same game script as #2300 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2306 | LaMelo Ball ast under 6.5 | 9.0 | 0.6073 (Medium) | pass | model 54%, market 50% | correlated | **untagged** | same game script as #2300 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2309 | Caleb Martin pts under 3.5 | 7.0 | 0.5523 (Medium) | pass | model 55%, market 52% | correlated | **untagged** | same game script as #2300 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2310 | Ayo Dosunmu reb over 4.0 | 2.0 | 0.5788 (Medium) | pass | model 56%, market 57% | correlated | **untagged** | same game script as #2300 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2311 | Jordan Goodwin pr under 10.5 | 11.0 | 0.5561 (Medium) | pass | model 58%, market 54% | variance | **untagged** | root leg of a 8-leg script loss: #2311, #2314, #2315, #2316, #2317, #2319, #2329, #2330; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2314 | Sion James reb under 4.0 | 8.0 | 0.5809 (Medium) | pass | model 69%, market 59% | correlated | **untagged** | same game script as #2311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2315 | Miles Bridges ast under 2.5 | 3.0 | 0.573 (Medium) | pass | model 50% (against), market 47% (against) | correlated | **untagged** | same game script as #2311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2316 | Naz Reid ast under 2.5 | 3.0 | 0.586 (Medium) | pass | model 46% (against), market 49% (against) | correlated | variance | same game script as #2311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2317 | Christian Anderson Jr. pra under 13.5 | 15.0 | 0.5249 (Low) | pass | model 73%, market 52% | correlated | variance | same game script as #2311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2318 | Tyrese Maxey ra under 9.5 | 10.0 | 0.471 (Low) | pass | model 50% (against), market 45% (against) | correlated | variance | same game script as #2285 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2319 | Grayson Allen ra under 7.5 | 10.0 | 0.4888 (Low) | pass | model 65%, market 49% (against) | correlated | role/lineup | same game script as #2311 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2326 | Trey Lyles pts over 5.5 | 2.0 | 0.5358 (Low) | pass | model 67%, market 54% | correlated | role/lineup | same game script as #2300 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2329 | Collin Gillespie pts under 8.0 | 13.0 | 0.5165 (Low) | pass | model 50% (against), market 48% (against) | correlated | role/lineup | same game script as #2311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2330 | Ryan Kalkbrenner pra over 10.5 | 9.0 | 0.5135 (Low) | pass | model 81%, market 52% | correlated | role/lineup | same game script as #2311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2331 | Duncan Robinson pr over 18.5 | 16.0 | 0.5032 (Low) | pass | model 54%, market 49% (against) | correlated | variance | same game script as #2290 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2332 | Jake Sanderson nhl_points over 0.5 | 0.0 | 0.5743 (Low) | pass | model 50% (against), market 53% | variance | **untagged** | root leg of a 2-leg script loss: #2332, #2351; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2336 | Dylan Holloway nhl_points over 0.5 | 0.0 | 0.5786 (Low) | pass | model 44% (against), market 55% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2338 | Nick Suzuki nhl_fow over 9.5 | 8.0 | 0.4691 (Low) | pass | model 35% (against) | variance | **untagged** | root leg of a 2-leg script loss: #2338, #2347; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2339 | Matthew Schaefer nhl_blocks under 1.5 | 3.0 | 0.5027 (Low) | pass | model 72%, market 49% (against) | model bias | **untagged** | logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2340 | Zach Werenski nhl_toi over 28.0 | 26.28 | 0.3816 (Low) | pass | model 25% (against) | variance | **untagged** | root leg of a 3-leg script loss: #2340, #2348, #2354; we priced this side at 38%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2344 | Jack Roslovic nhl_points over 0.5 | 0.0 | 0.5276 (Low) | pass | model 46% (against), market 48% (against) | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2347 | Pavel Zacha nhl_sog under 2.0 | 3.0 | 0.5307 (Low) | pass | model 60%, market 59% | correlated | **untagged** | same game script as #2338 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2348 | Matthew Knies nhl_points under 0.5 | 1.0 | 0.4756 (Low) | pass | model 57%, market 48% (against) | correlated | **untagged** | same game script as #2340 (variance); own read: model bias; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2350 | Jack Hughes nhl_assists over 0.5 | 0.0 | 0.5393 (Low) | pass | model 59%, market 51% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2351 | Artturi Lehkonen nhl_sog over 1.5 | 1.0 | 0.514 (Low) | pass | model 61%, market 52% | correlated | **untagged** | same game script as #2332 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2354 | Matthew Knies nhl_sog under 1.5 | 3.0 | 0.47 (Low) | pass | model 60%, market 51% | correlated | **untagged** | same game script as #2340 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2362 | Aryna Sabalenka tennis_games under 22.5 | 25.0 | 0.5232 (Low) | pass | model 61%, market 50% (against) | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #2289: 8 assists in 35 min (as projected)
- #2295: Cunningham 48 min vs 32 projected in a 144-140 game: 52 pts, 11 ast
- #2300: 25 min in a 39-point win; 9 assists
- #2316: 3 assists in 34 min (as projected)
- #2317: 18 min vs 15 projected; 13 pts (box name Christian Anderson)
- #2318: 10 vs 9.5 at projected minutes
- #2319: Grayson Allen 34 min vs 27.5 projected
- #2326: Lyles 15 min vs 22 projected, 1 shot, in a 39-point win
- #2329: Gillespie 27 min vs 22 projected; 3-9 from three
- #2330: Kalkbrenner 16 min vs 25 projected: the L28 minutes warning (over needs minutes) fired and was right
- #2331: 41 min (more than projected) in a 144-140 game; 5-14 FG

Detail from the feeds:
- #2332 Jake Sanderson: error=HTTPError
- #2336 Dylan Holloway: error=HTTPError
- #2338 Nick Suzuki: error=HTTPError
- #2339 Matthew Schaefer: error=HTTPError
- #2340 Zach Werenski: error=HTTPError
- #2344 Jack Roslovic: error=HTTPError
- #2347 Pavel Zacha: error=HTTPError
- #2348 Matthew Knies: error=HTTPError
- #2350 Jack Hughes: error=HTTPError
- #2351 Artturi Lehkonen: error=HTTPError
- #2354 Matthew Knies: error=HTTPError

## 2026-11-11: 70 losses from 24 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 2128 | Ja'Kobe Walter pra under 19.5 | 21.0 | 0.5537 (Medium) | pass | model 56%, market 52% | variance | **untagged** | root leg of a 2-leg script loss: #2128, #2130; logged as a PASS: no money on it; reviewed for calibration |
| 2130 | Derrick White ast under 4.5 | 7.0 | 0.5488 (Medium) | pass | model 44% (against), market 45% (against) | correlated | **untagged** | same game script as #2128 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2133 | Pascal Siakam ra under 10.5 | 13.0 | 0.5719 (Medium) | pass | model 60%, market 55% | variance | **untagged** | root leg of a 7-leg script loss: #2133, #2134, #2142, #2210, #2211, #2212, #2220; logged as a PASS: no money on it; reviewed for calibration |
| 2134 | Kelly Oubre Jr. pts under 9.5 | 14.0 | 0.5539 (Medium) | pass | model 75%, market 55% | correlated | **untagged** | same game script as #2133 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2142 | Andrew Nembhard ast under 7.0 | 10.0 | 0.5855 (Medium) | pass | model 50%, market 48% (against) | correlated | **untagged** | same game script as #2133 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2143 | Nikola Jokić pts under 25.5 | 27.0 | 0.5619 (Medium) | pass | model 59%, market 52% | variance | **untagged** | root leg of a 6-leg script loss: #2143, #2144, #2146, #2148, #2151, #2152; logged as a PASS: no money on it; reviewed for calibration |
| 2144 | Jaylen Wells pra under 14.5 | 25.0 | 0.565 (Medium) | pass | model 60%, market 53% | correlated | **untagged** | same game script as #2143 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2146 | Christian Braun pts under 11.5 | 12.0 | 0.5404 (Medium) | pass | model 56%, market 50% (against) | correlated | **untagged** | same game script as #2143 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2148 | Cedric Coward ra under 9.5 | 15.0 | 0.5646 (Medium) | pass | model 59%, market 54% | correlated | **untagged** | same game script as #2143 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2151 | Cedric Coward ast under 2.5 | 4.0 | 0.6043 (Medium) | pass | model 54%, market 50% (against) | correlated | **untagged** | same game script as #2143 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2152 | Ty Jerome tpm over 2.5 | 1.0 | 0.5413 (Medium) | pass | model 56%, market 53% | correlated | **untagged** | same game script as #2143 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2153 | Zion Williamson pts under 21.5 | 29.0 | 0.542 (Medium) | pass | model 55%, market 50% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 2161 | Nic Claxton pra under 16.5 | 24.0 | 0.7 (Low) | pass | model 70%, market 68% | variance | **untagged** | root leg of a 3-leg script loss: #2161, #2162, #2203; logged as a PASS: no money on it; reviewed for calibration |
| 2162 | Julian Champagnie pts under 10.5 | 12.0 | 0.5645 (Medium) | pass | model 58%, market 52% | correlated | **untagged** | same game script as #2161 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2164 | Jaime Jaquez Jr. pra under 23.5 | 33.0 | 0.5509 (Medium) | pass | model 57%, market 52% | variance | **untagged** | root leg of a 5-leg script loss: #2164, #2169, #2170, #2172, #2214; logged as a PASS: no money on it; reviewed for calibration |
| 2169 | Austin Reaves reb over 3.5 | 3.0 | 0.5587 (Medium) | pass | model 53%, market 55% | correlated | **untagged** | same game script as #2164 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2170 | Collin Sexton ast under 2.5 | 3.0 | 0.5773 (Medium) | pass | model 42% (against), market 49% (against) | correlated | **untagged** | same game script as #2164 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2172 | Ziaire Williams reb over 2.5 | 1.0 | 0.5552 (Medium) | pass | model 57%, market 54% | correlated | **untagged** | same game script as #2164 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2173 | Franz Wagner pra under 38.5 | 47.0 | 0.54 (Medium) | pass | model 56%, market 51% | variance | **untagged** | root leg of a 7-leg script loss: #2173, #2174, #2175, #2176, #2177, #2179, #2233; logged as a PASS: no money on it; reviewed for calibration |
| 2174 | Franz Wagner pts under 24.0 | 38.0 | 0.5443 (Medium) | pass | model 58%, market 50% (against) | correlated | **untagged** | same game script as #2173 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2175 | Ace Bailey pra under 23.5 | 27.0 | 0.5833 (Medium) | pass | model 55%, market 56% | correlated | **untagged** | same game script as #2173 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2176 | Wendell Carter Jr. reb over 8.5 | 7.0 | 0.5458 (Medium) | pass | model 51%, market 54% | correlated | **untagged** | same game script as #2173 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2177 | Jaxson Hayes ra under 7.5 | 8.0 | 0.5417 (Medium) | pass | model 55%, market 52% | correlated | **untagged** | same game script as #2173 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2179 | Wendell Carter Jr. ast under 1.5 | 3.0 | 0.6062 (Low) | pass | model 54% | correlated | **untagged** | same game script as #2173 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2180 | Brandin Podziemski pra under 23.5 | 32.0 | 0.5553 (Medium) | pass | model 57%, market 52% | variance | **untagged** | root leg of a 13-leg script loss: #2180, #2183, #2184, #2185, #2186, #2187, #2188, #2190, #2191, #2192, #2193, #2194, #2196; logged as a PASS: no money on it; reviewed for calibration |
| 2183 | Yaxel Lendeborg pts under 18.5 | 25.0 | 0.5569 (Medium) | pass | model 57%, market 52% | correlated | **untagged** | same game script as #2180 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2184 | Draymond Green pra under 16.5 | 19.0 | 0.5491 (Medium) | pass | model 64%, market 55% | correlated | **untagged** | same game script as #2180 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2185 | Amen Thompson pts under 15.5 | 19.0 | 0.568 (Medium) | pass | model 59%, market 53% | correlated | variance | same game script as #2180 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2186 | Brandin Podziemski pts under 15.5 | 22.0 | 0.5783 (Medium) | pass | model 60%, market 54% | correlated | **untagged** | same game script as #2180 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2187 | De'Anthony Melton pra under 14.5 | 19.0 | 0.5515 (Medium) | pass | model 51%, market 53% | correlated | **untagged** | same game script as #2180 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2188 | Draymond Green ra under 11.5 | 12.0 | 0.5457 (Medium) | pass | model 66%, market 55% | correlated | **untagged** | same game script as #2180 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2190 | Reed Sheppard pts under 8.5 | 13.0 | 0.556 (Medium) | pass | model 50%, market 53% | correlated | **untagged** | same game script as #2180 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2191 | Alperen Şengün ast under 6.5 | 9.0 | 0.5943 (Medium) | pass | model 45% (against), market 51% | correlated | **untagged** | same game script as #2180 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2192 | Draymond Green ast under 6.0 | 7.0 | 0.6169 (Medium) | pass | model 55%, market 51% | correlated | **untagged** | same game script as #2180 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2193 | Fred VanVleet ast under 5.0 | 6.0 | 0.6352 (Medium) | lean | model 59%, market 53% | correlated | variance | same game script as #2180 (variance); own read: variance |
| 2194 | Draymond Green pts under 4.5 | 7.0 | 0.5512 (Medium) | pass | model 55%, market 52% | correlated | variance | same game script as #2180 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2196 | Kevin Durant ast under 3.5 | 5.0 | 0.6313 (Medium) | pass | model 53%, market 54% | correlated | **untagged** | same game script as #2180 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2197 | Jared McCain pra under 18.5 | 19.0 | 0.5417 (Medium) | pass | model 52%, market 52% | variance | **untagged** | root leg of a 4-leg script loss: #2197, #2198, #2201, #2228; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2198 | Sidy Cissoko pra under 13.5 | 21.0 | 0.5459 (Medium) | pass | model 58%, market 51% | correlated | **untagged** | same game script as #2197 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2201 | Isaiah Hartenstein pa under 13.5 | 26.0 | 0.501 (Low) | pass | model 69%, market 52% | correlated | role/lineup | same game script as #2197 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2203 | Luke Kornet pra under 12.5 | 13.0 | 0.5323 (Low) | pass | model 64%, market 53% | correlated | variance | same game script as #2161 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2210 | Obi Toppin pr over 15.5 | 11.0 | 0.4765 (Low) | pass | model 30% (against), market 52% | correlated | variance | same game script as #2133 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2211 | Ivica Zubac pr under 23.5 | 32.0 | 0.5092 (Low) | pass | model 83%, market 51% | correlated | role/lineup | same game script as #2133 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2212 | Jarace Walker reb over 4.5 | 1.0 | 0.4571 (Low) | pass | model 40% (against), market 46% (against) | correlated | opportunity | same game script as #2133 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2214 | Kyle Kuzma ast over 2.5 | 1.0 | 0.4863 (Low) | pass | model 55%, market 52% | correlated | variance | same game script as #2164 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2215 | Jarrett Allen ra under 9.0 | 17.0 | 0.5665 (Low) | pass | model 74% | variance | role/lineup | root leg of a 2-leg script loss: #2215, #2226; logged as a PASS: no money on it; reviewed for calibration |
| 2220 | Ivica Zubac pa under 15.5 | 21.0 | 0.5224 (Low) | pass | model 79%, market 52% | correlated | role/lineup | same game script as #2133 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2226 | James Harden pr under 20.5 | 34.0 | 0.5142 (Low) | pass | model 62%, market 51% | correlated | variance | same game script as #2215 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2228 | Isaiah Hartenstein pra under 23.5 | 37.0 | 0.5112 (Low) | pass | model 68%, market 51% | correlated | role/lineup | same game script as #2197 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2233 | Desmond Bane pts under 19.5 | 25.0 | 0.5 (Low) | pass | model 60%, market 50% (against) | correlated | variance | same game script as #2173 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2234 | Sebastian Aho nhl_sog over 2.5 | 2.0 | 0.4777 (Low) | pass | model 53% | variance | **untagged** | root leg of a 2-leg script loss: #2234, #2271; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2235 | Cale Makar nhl_sog over 2.5 | 2.0 | 0.4683 (Low) | pass | model 48% (against) | variance | **untagged** | we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2236 | Viktor Arvidsson nhl_sog over 2.5 | 1.0 | 0.4731 (Low) | pass | model 50% | variance | **untagged** | we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2238 | David Pastrnak nhl_sog over 3.5 | 3.0 | 0.4722 (Low) | pass | model 50% | variance | **untagged** | we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2240 | Trevor Zegras nhl_points over 0.5 | 0.0 | 0.5583 (Low) | pass | model 45% (against), market 52% | variance | **untagged** | root leg of a 2-leg script loss: #2240, #2261; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2244 | Jackson LaCombe nhl_sog under 1.5 | 2.0 | 0.4474 (Low) | pass | model 63%, market 48% (against) | model bias | **untagged** | we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2250 | Tyson Kozak nhl_blocks under 0.5 | 1.0 | 0.4584 (Low) | pass | model 48% (against) | variance | **untagged** | we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2254 | Vincent Trocheck nhl_toi under 18.75 | 20.23 | 0.4476 (Low) | pass | model 41% (against) | variance | **untagged** | we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2261 | Zach Hyman nhl_points under 0.5 | 2.0 | 0.5224 (Low) | pass | model 60%, market 53% | correlated | **untagged** | same game script as #2240 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2267 | Justin Brazeau nhl_blocks under 0.5 | 1.0 | 0.4762 (Low) | pass | model 57% | variance | **untagged** | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2269 | William Nylander nhl_sog over 2.5 | 1.0 | 0.4542 (Low) | pass | model 41% (against) | variance | **untagged** | we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2271 | Jordan Eberle nhl_sog over 1.5 | 0.0 | 0.4757 (Low) | pass | model 52% | correlated | **untagged** | same game script as #2234 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2274 | Wyatt Johnston nhl_sog under 2.5 | 4.0 | 0.445 (Low) | pass | model 52% | variance | **untagged** | we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2275 | Aryna Sabalenka tennis_games over 22.5 | 16.0 | 0.4801 (Low) | pass | model 40% (against), market 50% (against) | variance | **untagged** | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2278 | Coco Gauff tennis_games_won under 12.5 | 13.0 | 0.6102 (Low) | pass | model 61% | variance | **untagged** | root leg of a 3-leg script loss: #2278, #2282, #2283; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2279 | Jessica Pegula tennis_games under 22.5 | 35.0 | 0.592 (Low) | pass | model 59% | variance | **untagged** | root leg of a 3-leg script loss: #2279, #2280, #2281; logged as a PASS: no money on it; reviewed for calibration |
| 2280 | Linda Noskova tennis_games_won under 12.5 | 17.0 | 0.6305 (Low) | pass | model 63% | correlated | **untagged** | same game script as #2279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2281 | Jessica Pegula tennis_games_won under 12.5 | 18.0 | 0.5731 (Low) | pass | model 57% | correlated | **untagged** | same game script as #2279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2282 | Marta Kostyuk tennis_games_won over 11.5 | 9.0 | 0.5193 (Low) | pass | model 52% | correlated | **untagged** | same game script as #2278 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2283 | Coco Gauff tennis_games under 21.5 | 22.0 | 0.5145 (Low) | pass | model 57%, market 50% (against) | correlated | **untagged** | same game script as #2278 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #2185: 29 min as projected; 8-11 FG for 19
- #2193: 6 ast in 30 min (as projected)
- #2194: 7 pts on 3-5 in 27 min (as projected)
- #2201: Hartenstein 34 min vs 22 projected with Holmgren out
- #2203: 13 vs 12.5, 14 min as projected
- #2210: 11 in 16 min; priced 48%
- #2211: Zubac 31 min vs 17.5 projected (L35)
- #2212: Walker 7 min vs 17 projected: dropped from the rotation; priced 46%
- #2214: 1 assist in 24 min; priced 49%
- #2215: Allen 32 min vs 20 projected: a 7-minute game in his last 5 pulled the projection down (L35)
- #2220: Zubac 31 min vs 17.5 projected: a 7-minute game in his last 5 pulled the projection down (L35)
- #2226: 33 min vs 29 projected; 32 pts on 5-7 from three
- #2228: Hartenstein 34 min vs 22 projected with Chet Holmgren out: freed frontcourt minutes (L28 open work)
- #2233: minutes WARN fired (33 vs 37 last 5); 34 min, 7-11 from three

Detail from the feeds:
- #2234 Sebastian Aho: error=HTTPError
- #2235 Cale Makar: error=HTTPError
- #2236 Viktor Arvidsson: error=HTTPError
- #2238 David Pastrnak: error=HTTPError
- #2240 Trevor Zegras: error=HTTPError
- #2244 Jackson LaCombe: error=HTTPError
- #2250 Tyson Kozak: error=HTTPError
- #2254 Vincent Trocheck: error=HTTPError
- #2261 Zach Hyman: error=HTTPError
- #2267 Justin Brazeau: error=HTTPError
- #2269 William Nylander: error=HTTPError
- #2271 Jordan Eberle: error=HTTPError
- #2274 Wyatt Johnston: error=HTTPError

## 2026-11-10: 43 losses from 15 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 1998 | Andre Drummond ra under 8.5 | 17.0 | 0.5509 (Medium) | pass | model 51%, market 54% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 2002 | Payton Pritchard pra under 19.5 | 29.0 | 0.5481 (Medium) | pass | model 57%, market 52% | variance | **untagged** | root leg of a 7-leg script loss: #2002, #2003, #2004, #2006, #2010, #2041, #2120; logged as a PASS: no money on it; reviewed for calibration |
| 2003 | Payton Pritchard pr under 15.5 | 24.0 | 0.5405 (Medium) | pass | model 58%, market 54% | correlated | **untagged** | same game script as #2002 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2004 | Payton Pritchard pts under 12.5 | 18.0 | 0.5503 (Medium) | pass | model 57%, market 52% | correlated | **untagged** | same game script as #2002 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2006 | Payton Pritchard ra under 6.5 | 11.0 | 0.5815 (Medium) | pass | model 54%, market 57% | correlated | **untagged** | same game script as #2002 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2010 | Payton Pritchard ast under 3.5 | 5.0 | 0.5964 (Medium) | pass | model 50%, market 51% | correlated | **untagged** | same game script as #2002 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2013 | Collin Gillespie pra under 16.5 | 22.0 | 0.5406 (Medium) | pass | model 56%, market 51% | variance | variance | root leg of a 2-leg script loss: #2013, #2035; logged as a PASS: no money on it; reviewed for calibration |
| 2016 | Pelle Larsson ra under 7.5 | 9.0 | 0.6134 (Medium) | lean | model 66%, market 58% | variance | role/lineup | root leg of a 5-leg script loss: #2016, #2031, #2032, #2098, #2114 |
| 2018 | Anthony Black ra under 10.0 | 12.0 | 0.5543 (Medium) | pass | model 50% (against), market 55% | variance | **untagged** | root leg of a 5-leg script loss: #2018, #2102, #2103, #2104, #2107; logged as a PASS: no money on it; reviewed for calibration |
| 2027 | Sidy Cissoko pts under 5.5 | 17.0 | 0.5723 (Medium) | pass | model 56%, market 55% | variance | **untagged** | root leg of a 8-leg script loss: #2027, #2028, #2030, #2034, #2036, #2039, #2045, #2118; logged as a PASS: no money on it; reviewed for calibration |
| 2028 | Deni Avdija ast under 6.0 | 8.0 | 0.5973 (Low) | pass | model 45% (against), market 53% | correlated | **untagged** | same game script as #2027 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2030 | Isaiah Hartenstein ast under 4.0 | 5.0 | 0.5514 (Medium) | pass | model 68%, market 55% | correlated | **untagged** | same game script as #2027 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2031 | Isaiah Collier pts under 9.5 | 17.0 | 0.5083 (Low) | pass | model 64%, market 51% | correlated | role/lineup | same game script as #2016 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2032 | Darryn Peterson pra under 29.5 | 33.0 | 0.5209 (Low) | pass | model 61%, market 52% | correlated | variance | same game script as #2016 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2034 | Scoot Henderson tpm under 1.5 | 3.0 | 0.4975 (Low) | pass | model 53%, market 52% | correlated | variance | same game script as #2027 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2035 | Keaton Wagler ra over 5.0 | 4.0 | 0.4566 (Low) | pass | model 63% | correlated | variance | same game script as #2013 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2036 | Alex Caruso pra over 12.0 | 8.0 | 0.4422 (Low) | pass | model 45% (against), market 52% | correlated | variance | same game script as #2027 (variance); own read: variance; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2039 | Donovan Clingan ra under 13.0 | 16.0 | 0.4962 (Low) | pass | model 67%, market 50% (against) | correlated | **untagged** | same game script as #2027 (variance); own read: model bias; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2041 | Jayson Tatum ast over 6.5 | 4.0 | 0.4893 (Low) | pass | model 48% (against), market 54% | correlated | **untagged** | same game script as #2002 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2045 | Donovan Clingan reb under 11.0 | 13.0 | 0.516 (Low) | pass | model 68%, market 52% | correlated | variance | same game script as #2027 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2048 | Viktor Arvidsson nhl_points over 0.5 | 0.0 | 0.5844 (Low) | pass | model 48% (against), market 52% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2050 | Quinton Byfield nhl_points over 0.5 | 0.0 | 0.5742 (Low) | pass | model 43% (against), market 52% | variance | **untagged** | root leg of a 2-leg script loss: #2050, #2065; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2051 | Alex Tuch nhl_sog over 2.0 | 0.0 | 0.5819 (Medium) | lean | model 65%, market 60% | variance | **untagged** | root leg of a 3-leg script loss: #2051, #2053, #2054 |
| 2052 | Kent Johnson nhl_points over 0.5 | 0.0 | 0.5818 (Low) | pass | model 43% (against), market 53% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2053 | Tom Wilson nhl_points under 0.5 | 1.0 | 0.5334 (Low) | pass | model 69%, market 53% | correlated | **untagged** | same game script as #2051 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2054 | Jake Sanderson nhl_blocks under 1.5 | 2.0 | 0.4472 (Low) | pass | model 53% | correlated | **untagged** | same game script as #2051 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2059 | Phillip Danault nhl_blocks under 0.5 | 3.0 | 0.4583 (Low) | pass | model 59% | variance | **untagged** | root leg of a 3-leg script loss: #2059, #2063, #2069; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2062 | Gabriel Landeskog nhl_sog under 1.5 | 4.0 | 0.4352 (Low) | pass | model 53%, market 48% (against) | model bias | **untagged** | root leg of a 2-leg script loss: #2062, #2070; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 2063 | Nick Suzuki nhl_toi over 20.5 | 18.27 | 0.409 (Low) | pass | model 40% (against) | correlated | **untagged** | same game script as #2059 (variance); own read: variance; we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2065 | Drew Doughty nhl_toi under 22.25 | 22.37 | 0.4817 (Low) | pass | model 52% | correlated | **untagged** | same game script as #2050 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2069 | Juraj Slafkovský nhl_blocks over 0.5 | 0.0 | 0.5125 (Low) | pass | model 56% | correlated | **untagged** | same game script as #2059 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2070 | Nick Paul nhl_blocks over 0.5 | 0.0 | 0.5097 (Low) | pass | model 55% | correlated | **untagged** | same game script as #2062 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2075 | Jessica Pegula tennis_games_won under 12.5 | 13.0 | 0.6004 (Low) | pass | model 60% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2086 | Karolina Muchova tennis_games under 21.5 | 25.0 | 0.508 (Low) | pass | model 54%, market 50% (against) | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 2098 | Davion Mitchell ra under 10.5 | 13.0 | 0.549 (Medium) | pass | model 52%, market 53% | correlated | **untagged** | same game script as #2016 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2102 | Anthony Black pra under 26.5 | 38.0 | 0.5448 (Medium) | pass | model 56%, market 52% | correlated | **untagged** | same game script as #2018 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2103 | Franz Wagner pts under 24.5 | 33.0 | 0.5459 (Medium) | pass | model 56%, market 52% | correlated | **untagged** | same game script as #2018 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2104 | De'Andre Hunter pra under 19.5 | 21.0 | 0.5812 (Medium) | pass | model 56%, market 56% | correlated | **untagged** | same game script as #2018 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2107 | De'Andre Hunter pts under 13.5 | 15.0 | 0.5413 (Medium) | pass | model 56%, market 51% | correlated | **untagged** | same game script as #2018 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2114 | Isaiah Collier tpm under 0.5 | 4.0 | 0.5081 (Low) | pass | model 67%, market 51% | correlated | variance | same game script as #2016 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 2118 | Scoot Henderson ra under 4.5 | 5.0 | 0.503 (Low) | pass | model 47% (against), market 49% (against) | correlated | variance | same game script as #2027 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 2120 | Tyrese Maxey pra over 32.5 | 29.0 | 0.4429 (Low) | pass | model 42% (against), market 53% | correlated | variance | same game script as #2002 (variance); own read: variance; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 2123 | Lucia Bronzetti tennis_games under 21.5 | 22.0 | 0.5736 (Low) | pass | model 57% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |

Lessons:
- #2013: 4-9 from three in 22 min (as projected); withdrawn in the afternoon (More-only)
- #2016: Larsson 31 min vs 26.2 projected; 7 reb + 2 ast = 9
- #2031: Collier 24 min vs 16 projected; 4-4 from three
- #2032: 31 min as projected; 10-19 FG
- #2034: 3-5 from three in 23 min
- #2035: 0 rebounds in 23 min (more minutes than projected); priced 46%
- #2036: 1-5 FG in 19 min; priced 44%
- #2045: 13 reb at 26 min (as projected)
- #2114: 4-4 from three in 24 min; an under 0.5 threes line needs a zero
- #2118: 5 vs 4.5 (by the minimum) in 23 min
- #2120: 24 pts, 1 reb in 34 min (as projected) in a 22-point loss; priced 44%

Detail from the feeds:
- #2048 Viktor Arvidsson: error=HTTPError
- #2050 Quinton Byfield: error=HTTPError
- #2051 Alex Tuch: error=HTTPError
- #2052 Kent Johnson: error=HTTPError
- #2053 Tom Wilson: error=HTTPError
- #2054 Jake Sanderson: error=HTTPError
- #2059 Phillip Danault: error=HTTPError
- #2062 Gabriel Landeskog: error=HTTPError
- #2063 Nick Suzuki: error=HTTPError
- #2065 Drew Doughty: error=HTTPError
- #2069 Juraj Slafkovský: error=HTTPError
- #2070 Nick Paul: error=HTTPError

## 2026-11-09: 103 losses from 14 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 1777 | AJ Dybantsa pr under 23.5 | 29.0 | 0.5891 (Low) | pass | model 74% | variance | **untagged** | root leg of a 12-leg script loss: #1777, #1778, #1780, #1781, #1825, #1871, #1873, #1874, #1875, #1876, #1928, #1993; logged as a PASS: no money on it; reviewed for calibration |
| 1778 | Duncan Robinson pr under 18.5 | 25.0 | 0.5484 (Medium) | pass | model 52%, market 51% | correlated | **untagged** | same game script as #1777 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1780 | John Collins pts under 11.5 | 24.0 | 0.5447 (Medium) | pass | model 49% (against), market 49% (against) | correlated | variance | same game script as #1777 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1781 | Paul Reed ra under 10.5 | 12.0 | 0.5408 (Medium) | pass | model 51%, market 52% | correlated | **untagged** | same game script as #1777 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1783 | Jakob Poeltl pts under 10.5 | 18.0 | 0.5481 (Medium) | pass | model 70%, market 55% | variance | **untagged** | root leg of a 13-leg script loss: #1783, #1784, #1785, #1787, #1827, #1842, #1888, #1889, #1916, #1926, #1927, #1962, #1992; logged as a PASS: no money on it; reviewed for calibration |
| 1784 | Jakob Poeltl ra under 9.5 | 10.0 | 0.5371 (Low) | pass | model 71%, market 54% | correlated | role/lineup | same game script as #1783 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1785 | Jakob Poeltl reb under 7.5 | 8.0 | 0.5481 (Medium) | pass | model 68%, market 55% | correlated | **untagged** | same game script as #1783 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1787 | Jaylen Wells tpm under 1.5 | 4.0 | 0.5405 (Medium) | pass | model 55%, market 50% | correlated | **untagged** | same game script as #1783 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1790 | Kevin Durant pts under 20.5 | 23.0 | 0.5656 (Medium) | pass | model 55%, market 50% | variance | **untagged** | root leg of a 13-leg script loss: #1790, #1793, #1794, #1795, #1796, #1797, #1900, #1901, #1919, #1930, #1971, #1972, #1973; logged as a PASS: no money on it; reviewed for calibration |
| 1793 | Tari Eason pr under 15.5 | 17.0 | 0.5561 (Medium) | pass | model 52%, market 52% | correlated | **untagged** | same game script as #1790 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1794 | Kevin Durant ra under 9.5 | 20.0 | 0.5964 (Medium) | pass | model 60%, market 56% | correlated | **untagged** | same game script as #1790 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1795 | Jabari Smith Jr. ra under 8.5 | 10.0 | 0.5438 (Medium) | pass | model 49% (against), market 52% | correlated | **untagged** | same game script as #1790 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1796 | Kevin Durant reb under 5.5 | 12.0 | 0.5561 (Medium) | pass | model 56%, market 56% | correlated | **untagged** | same game script as #1790 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1797 | Fred VanVleet tpm under 2.5 | 3.0 | 0.5511 (Medium) | pass | model 51%, market 53% | correlated | **untagged** | same game script as #1790 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1798 | Devin Booker pts under 24.5 | 32.0 | 0.5586 (Medium) | pass | model 54%, market 50% (against) | model bias | **untagged** | root leg of a 13-leg script loss: #1798, #1800, #1801, #1805, #1808, #1810, #1812, #1813, #1819, #1870, #1975, #1977, #1988; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1800 | Dylan Harper pts under 16.5 | 17.0 | 0.5575 (Medium) | pass | model 52%, market 50% | correlated | **untagged** | same game script as #1798 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1801 | De'Aaron Fox pr under 16.5 | 24.0 | 0.5411 (Medium) | pass | model 52%, market 50% (against) | correlated | **untagged** | same game script as #1798 (model bias); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1805 | De'Aaron Fox pts under 13.5 | 15.0 | 0.5715 (Medium) | pass | model 54%, market 51% | correlated | **untagged** | same game script as #1798 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1808 | Julian Champagnie pts under 9.5 | 11.0 | 0.579 (Medium) | pass | model 55%, market 52% | correlated | **untagged** | same game script as #1798 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1810 | Stephon Castle ast under 5.5 | 7.0 | 0.5528 (Medium) | pass | model 53%, market 50% (against) | correlated | **untagged** | same game script as #1798 (model bias); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1812 | Stephon Castle tpm over 1.5 | 0.0 | 0.5523 (Medium) | pass | model 66%, market 55% | correlated | **untagged** | same game script as #1798 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1813 | Keldon Johnson tpm over 0.5 | 0.0 | 0.5479 (Medium) | pass | model 59%, market 52% | correlated | **untagged** | same game script as #1798 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1819 | Miles Bridges pra over 24.5 | 12.0 | 0.4836 (Low) | pass | model 62%, market 50% | correlated | opportunity | same game script as #1798 (model bias); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1820 | Tyrese Maxey pra over 33.5 | 29.0 | 0.4117 (Low) | pass | model 39% (against), market 50% (against) | variance | **untagged** | root leg of a 2-leg script loss: #1820, #1823; we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1823 | Jaylen Brown ast over 3.5 | 2.0 | 0.4999 (Low) | pass | model 56%, market 53% | correlated | opportunity | same game script as #1820 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1825 | John Collins pr under 17.5 | 34.0 | 0.5305 (Low) | pass | model 49% (against), market 49% (against) | correlated | **untagged** | same game script as #1777 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1827 | Ja'Kobe Walter pts under 11.5 | 12.0 | 0.4812 (Low) | pass | model 56%, market 48% (against) | correlated | **untagged** | same game script as #1783 (variance); own read: model bias; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1842 | Cameron Boozer pts under 17.5 | 22.0 | 0.5031 (Low) | pass | model 66%, market 50% | correlated | **untagged** | same game script as #1783 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1844 | Jacob Trouba nhl_toi under 21.5 | 23.37 | 0.537 (Low) | pass | model 62% | variance | **untagged** | root leg of a 5-leg script loss: #1844, #1851, #1855, #1860, #1943; logged as a PASS: no money on it; reviewed for calibration |
| 1847 | Max Jones nhl_hits under 2.0 | 3.0 | 0.5618 (Low) | pass | model 83% | variance | **untagged** | root leg of a 5-leg script loss: #1847, #1850, #1853, #1854, #1940; logged as a PASS: no money on it; reviewed for calibration |
| 1850 | Adam Fox nhl_assists over 0.5 | 0.0 | 0.5549 (Low) | pass | model 54%, market 54% | correlated | **untagged** | same game script as #1847 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1851 | Michael Misa nhl_sog under 1.5 | 5.0 | 0.4594 (Low) | pass | model 55%, market 49% (against) | correlated | **untagged** | same game script as #1844 (variance); own read: model bias; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1853 | Mattias Ekholm nhl_sog under 1.5 | 2.0 | 0.5095 (Low) | pass | model 64%, market 52% | correlated | **untagged** | same game script as #1847 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1854 | Eeli Tolvanen nhl_hits under 1.5 | 2.0 | 0.4899 (Low) | pass | model 53% | correlated | **untagged** | same game script as #1847 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1855 | Macklin Celebrini nhl_toi under 23.25 | 25.67 | 0.4727 (Low) | pass | model 31% (against) | correlated | **untagged** | same game script as #1844 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1856 | Travis Sanheim nhl_blocks over 1.5 | 0.0 | 0.5021 (Low) | pass | model 48% (against), market 51% | variance | **untagged** | root leg of a 3-leg script loss: #1856, #1941, #1945; logged as a PASS: no money on it; reviewed for calibration |
| 1860 | Matthew Schaefer nhl_hits over 0.5 | 0.0 | 0.5042 (Low) | pass | model 52% | correlated | **untagged** | same game script as #1844 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1869 | Mirra Andreeva tennis_games over 22.0 | 16.0 | 0.4807 (Low) | pass | model 40% (against), market 50% (against) | variance | **untagged** | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1870 | Miles Bridges pr over 14.5 | 12.0 | 0.7 (Medium) | lean | model 86%, market 78% | correlated | opportunity | same game script as #1798 (model bias); own read: variance |
| 1871 | Duncan Robinson pts under 15.5 | 22.0 | 0.5449 (Medium) | pass | model 45% (against), market 50% | correlated | **untagged** | same game script as #1777 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1873 | Anthony Davis ra under 12.0 | 14.0 | 0.5914 (Low) | pass | model 60%, market 56% | correlated | **untagged** | same game script as #1777 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1874 | Daniss Jenkins pts under 10.5 | 22.0 | 0.5463 (Medium) | pass | model 46% (against), market 50% | correlated | **untagged** | same game script as #1777 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1875 | Ausar Thompson reb over 7.0 | 5.0 | 0.5074 (Low) | pass | model 59%, market 51% | correlated | variance | same game script as #1777 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1876 | AJ Dybantsa reb under 5.5 | 8.0 | 0.5446 (Medium) | pass | model 57%, market 54% | correlated | **untagged** | same game script as #1777 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1878 | Naz Reid ra under 11.0 | 17.0 | 0.5504 (Medium) | pass | model 54%, market 52% | variance | **untagged** | root leg of a 9-leg script loss: #1878, #1879, #1917, #1920, #1931, #1952, #1954, #1955, #1985; logged as a PASS: no money on it; reviewed for calibration |
| 1879 | Sion James tpm under 1.5 | 3.0 | 0.5795 (Medium) | lean | model 60%, market 54% | correlated | **untagged** | same game script as #1878 (variance); own read: variance |
| 1880 | Onyeka Okongwu pr under 21.5 | 25.0 | 0.5455 (Medium) | pass | model 55%, market 50% (against) | model bias | **untagged** | root leg of a 9-leg script loss: #1880, #1882, #1883, #1886, #1918, #1923, #1957, #1958, #1959; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1882 | Walker Kessler pts under 13.5 | 21.0 | 0.5707 (Medium) | pass | model 52%, market 52% | correlated | **untagged** | same game script as #1880 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1883 | Aaron Wiggins pts under 13.0 | 15.0 | 0.5523 (Medium) | pass | model 53%, market 49% (against) | correlated | **untagged** | same game script as #1880 (model bias); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1886 | Onyeka Okongwu tpm under 1.5 | 2.0 | 0.5405 (Medium) | pass | model 52%, market 51% | correlated | **untagged** | same game script as #1880 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1888 | Jerami Grant pts under 10.5 | 17.0 | 0.5657 (Medium) | pass | model 52%, market 51% | correlated | **untagged** | same game script as #1783 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1889 | Jaylen Wells pts under 10.0 | 14.0 | 0.5733 (Medium) | pass | model 58%, market 51% | correlated | **untagged** | same game script as #1783 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1894 | P.J. Washington pr under 21.5 | 22.0 | 0.5696 (Medium) | pass | model 56%, market 52% | variance | **untagged** | root leg of a 7-leg script loss: #1894, #1897, #1922, #1965, #1966, #1990, #1996; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1897 | P.J. Washington ra under 8.5 | 10.0 | 0.5434 (Medium) | pass | model 55%, market 51% | correlated | **untagged** | same game script as #1894 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1900 | Nikola Jokić reb under 11.0 | 16.0 | 0.5387 (Low) | pass | model 79%, market 54% | correlated | model bias | same game script as #1790 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1901 | Tari Eason pts under 9.5 | 12.0 | 0.5645 (Medium) | pass | model 53%, market 51% | correlated | **untagged** | same game script as #1790 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1906 | Brandin Podziemski pts under 15.5 | 25.0 | 0.5607 (Medium) | pass | model 56%, market 50% (against) | model bias | **untagged** | root leg of a 9-leg script loss: #1906, #1907, #1909, #1910, #1912, #1929, #1982, #1983, #1984; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1907 | Derik Queen pr under 15.5 | 20.0 | 0.5629 (Medium) | pass | model 55%, market 52% | correlated | **untagged** | same game script as #1906 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1909 | De'Anthony Melton pts under 9.5 | 16.0 | 0.5722 (Medium) | pass | model 55%, market 51% | correlated | **untagged** | same game script as #1906 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1910 | Derik Queen pts under 9.5 | 16.0 | 0.5767 (Medium) | pass | model 56%, market 52% | correlated | **untagged** | same game script as #1906 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1912 | Georges Niang pts under 8.0 | 9.0 | 0.543 (Medium) | pass | model 48% (against), market 49% (against) | correlated | **untagged** | same game script as #1906 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1916 | Cedric Coward reb over 6.5 | 6.0 | 0.5022 (Low) | pass | model 50%, market 50% | correlated | variance | same game script as #1783 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1917 | Royce O'Neale pts under 8.5 | 10.0 | 0.4719 (Low) | pass | model 60%, market 47% (against) | correlated | **untagged** | same game script as #1878 (variance); own read: model bias; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1918 | Luka Dončić tpm over 4.5 | 3.0 | 0.5216 (Low) | pass | model 46% (against), market 52% | correlated | variance | same game script as #1880 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1919 | Fred VanVleet pa over 16.5 | 14.0 | 0.5013 (Low) | pass | model 60%, market 52% | correlated | **untagged** | same game script as #1790 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1920 | Peyton Watson ra over 6.5 | 3.0 | 0.4232 (Low) | pass | model 43% (against), market 51% | correlated | variance | same game script as #1878 (variance); own read: variance; we priced this side at 42%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1922 | Obi Toppin pra over 17.5 | 16.0 | 0.4009 (Low) | pass | model 19% (against), market 52% | correlated | variance | same game script as #1894 (variance); own read: variance; we priced this side at 40%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1923 | Luguentz Dort pra over 11.5 | 9.0 | 0.5109 (Low) | pass | model 69%, market 52% | correlated | role/lineup | same game script as #1880 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1926 | Cameron Boozer pr under 26.5 | 29.0 | 0.527 (Low) | pass | model 67%, market 53% | correlated | **untagged** | same game script as #1783 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1927 | Jerami Grant pr under 12.5 | 20.0 | 0.5264 (Low) | pass | model 51%, market 48% (against) | correlated | **untagged** | same game script as #1783 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1928 | AJ Dybantsa pts under 17.5 | 21.0 | 0.5239 (Low) | pass | model 74%, market 52% | correlated | **untagged** | same game script as #1777 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1929 | Gui Santos pra under 13.5 | 14.0 | 0.5224 (Low) | pass | model 69%, market 52% | correlated | **untagged** | same game script as #1906 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1930 | Amen Thompson reb under 7.0 | 9.0 | 0.5192 (Low) | pass | model 62%, market 52% | correlated | **untagged** | same game script as #1790 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1931 | Peyton Watson pts under 12.5 | 13.0 | 0.5125 (Low) | pass | model 64%, market 51% | correlated | **untagged** | same game script as #1878 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1934 | Aaron Jones Sr. rush_rec_yds over 45.5 | 21.0 | 0.6023 (Medium) | lean | model 55%, market 50% (against), hist 57% | variance | **untagged** | root leg of a 2-leg script loss: #1934, #1936 |
| 1936 | Dawson Knox rec_yds under 8.5 | 37.0 | 0.4947 (Low) | pass | model 52%, market 50% (against), hist 86% | correlated | **untagged** | same game script as #1934 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1940 | Vasily Podkolzin nhl_pm under 0.5 | 2.0 | 0.5614 (Low) | pass | model 66% | correlated | **untagged** | same game script as #1847 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1941 | Travis Sanheim nhl_toi under 24.0 | 25.07 | 0.5493 (Low) | pass | model 68% | correlated | **untagged** | same game script as #1856 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1943 | Anthony Duclair nhl_sog under 1.5 | 2.0 | 0.4868 (Low) | pass | model 63% | correlated | **untagged** | same game script as #1844 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1945 | Owen Tippett nhl_blocks under 0.5 | 1.0 | 0.5381 (Low) | pass | model 68% | correlated | **untagged** | same game script as #1856 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1952 | Naz Reid pr under 28.5 | 38.0 | 0.5548 (Medium) | pass | model 51%, market 52% | correlated | **untagged** | same game script as #1878 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1954 | Sion James pts under 7.5 | 11.0 | 0.5848 (Medium) | pass | model 58%, market 52% | correlated | **untagged** | same game script as #1878 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1955 | Ryan Kalkbrenner pts under 7.5 | 8.0 | 0.557 (Medium) | pass | model 53%, market 50% (against) | correlated | **untagged** | same game script as #1878 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1957 | Walker Kessler pr under 25.5 | 31.0 | 0.5523 (Medium) | pass | model 51%, market 52% | correlated | **untagged** | same game script as #1880 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1958 | Onyeka Okongwu pts under 13.5 | 16.0 | 0.5776 (Medium) | pass | model 54%, market 52% | correlated | **untagged** | same game script as #1880 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1959 | CJ McCollum pts under 12.5 | 21.0 | 0.5523 (Medium) | pass | model 48% (against), market 50% | correlated | **untagged** | same game script as #1880 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1962 | Jaylen Wells pr under 13.5 | 18.0 | 0.6096 (Medium) | lean | model 62%, market 56% | correlated | variance | same game script as #1783 (variance); own read: variance |
| 1965 | Kyrie Irving pts under 21.5 | 35.0 | 0.5845 (Medium) | pass | model 59%, market 52% | correlated | **untagged** | same game script as #1894 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1966 | P.J. Washington pr under 21.0 | 22.0 | 0.5719 (Medium) | pass | model 55%, market 53% | correlated | **untagged** | same game script as #1894 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1971 | Alperen Şengün pr under 29.5 | 32.0 | 0.5536 (Medium) | pass | model 55%, market 51% | correlated | **untagged** | same game script as #1790 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1972 | Kevin Durant pr under 26.5 | 35.0 | 0.5966 (Medium) | lean | model 55%, market 56% | correlated | variance | same game script as #1790 (variance); own read: variance |
| 1973 | Kevin Durant pts under 21.0 | 23.0 | 0.5574 (Medium) | pass | model 54%, market 50% (against) | correlated | **untagged** | same game script as #1790 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1975 | Victor Wembanyama pts under 26.5 | 40.0 | 0.5436 (Medium) | pass | model 48% (against), market 49% (against) | correlated | **untagged** | same game script as #1798 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1977 | De'Aaron Fox pts under 14.5 | 15.0 | 0.5697 (Medium) | pass | model 52%, market 52% | correlated | **untagged** | same game script as #1798 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1982 | Derik Queen pts under 9.0 | 16.0 | 0.5706 (Medium) | pass | model 53%, market 52% | correlated | **untagged** | same game script as #1906 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1983 | Jeremiah Fears reb over 4.0 | 3.0 | 0.5532 (Medium) | pass | model 54%, market 56% | correlated | **untagged** | same game script as #1906 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1984 | De'Anthony Melton tpm under 1.5 | 4.0 | 0.5638 (Medium) | pass | model 58%, market 52% | correlated | **untagged** | same game script as #1906 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1985 | Ryan Kalkbrenner pra under 15.0 | 26.0 | 0.5149 (Low) | pass | model 58% | correlated | role/lineup | same game script as #1878 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1988 | Khaman Maluach reb over 5.5 | 5.0 | 0.4939 (Low) | pass | model 61%, market 49% (against) | correlated | variance | same game script as #1798 (model bias); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1990 | Ivica Zubac pts under 11.5 | 16.0 | 0.5 (Low) | pass | model 88%, market 50% (against) | correlated | role/lineup | same game script as #1894 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1992 | Jaylen Wells ra under 4.5 | 5.0 | 0.5523 (Low) | pass | model 63% | correlated | variance | same game script as #1783 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1993 | AJ Dybantsa pr under 22.5 | 29.0 | 0.5284 (Low) | pass | model 70%, market 53% | correlated | role/lineup | same game script as #1777 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1996 | Aaron Nesmith pr under 15.5 | 20.0 | 0.5101 (Low) | pass | model 61%, market 51% | correlated | role/lineup | same game script as #1894 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #1780: 28 min as projected; 9-13 FG for 24
- #1784: Poeltl 31 min vs 20.6 projected; under rested on the minutes projection
- #1819: Same PHX blowout (96-122): 26 min vs 32.3 projected
- #1823: Brown 26 min vs 34.4 projected in a 22-point win: blowout minutes
- #1870: PHX lost by 26: Bridges played 26 min vs 32.3 projected, 3-9 FG. A More-only line on the likely loser of a lopsided game carries blowout-minutes risk the sim's minutes don't widen for
- #1875: 28 min as projected; 5 reb
- #1900: Sim projected Jokic for 8 reb (79% under) vs market 54%: the sim was far under his rebounding; got 16
- #1916: Missed by the minimum (6 vs 6.5)
- #1918: 3 threes vs 4.5
- #1920: 21 min, 2 reb
- #1922: 16 vs 17.5 despite 19 min (7 above projection)
- #1923: Dort 18 min vs 25.7 projected, 1-6 FG
- #1962: 26 min vs 24.2 projected; 4-5 from three
- #1972: 36 min vs 33.4 projected; 12 reb, 8 ast
- #1985: Kalkbrenner 35 min vs 21.5 projected, 15 reb
- #1988: 5 reb vs 5.5; market was against the model and was right
- #1990: Zubac 28 min vs 11.4 projected: the minutes projection was far off his role
- #1992: Missed by the minimum (5 vs 4.5) at projected minutes
- #1993: Dybantsa 37 min vs 29.2 projected
- #1996: Nesmith 34 min vs 22.3 projected

Detail from the feeds:
- #1844 Jacob Trouba: error=HTTPError
- #1847 Max Jones: error=HTTPError
- #1850 Adam Fox: error=HTTPError
- #1851 Michael Misa: error=HTTPError
- #1853 Mattias Ekholm: error=HTTPError
- #1854 Eeli Tolvanen: error=HTTPError
- #1855 Macklin Celebrini: error=HTTPError
- #1856 Travis Sanheim: error=HTTPError
- #1860 Matthew Schaefer: error=HTTPError
- #1940 Vasily Podkolzin: error=HTTPError
- #1941 Travis Sanheim: error=HTTPError
- #1943 Anthony Duclair: error=HTTPError
- #1945 Owen Tippett: error=HTTPError

## 2026-11-08: 100 losses from 11 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 1526 | Patrick Mahomes pass_yds under 229.5 | 242.0 | 0.4882 (Low) | pass | none logged | variance | **untagged** | we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1528 | Tee Higgins rec_yds over 76.5 | 32.0 | 0.5145 (Low) | pass | none logged | variance | **untagged** | root leg of a 23-leg script loss: #1528, #1529, #1531, #1545, #1547, #1548, #1549, #1551, #1552, #1554, #1556, #1557, #1566, #1568, #1569, #1570, #1576, #1577, #1579, #1583, #1585, #1589, #1599; logged as a PASS: no money on it; reviewed for calibration |
| 1529 | Ja'Marr Chase rec_yds under 76.5 | 155.0 | 0.5261 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1531 | Michael Penix Jr. pass_yds over 222.5 | 162.0 | 0.5183 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1533 | Jared Goff pass_yds over 261.5 | 170.0 | 0.5104 (Low) | pass | none logged | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 1541 | Malik Nabers rec_yds over 74.5 | 43.0 | 0.4979 (Low) | pass | none logged | variance | **untagged** | we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1545 | Chase Brown rush_yds under 49.5 | 57.0 | 0.5071 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1547 | Joe Burrow rush_yds over 14.5 | 7.0 | 0.4134 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; we priced this side at 41%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1548 | Khalil Herbert rush_yds over 7.5 | 7.0 | 0.5319 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1549 | Michael Penix Jr. rush_yds under 4.5 | 50.0 | 0.5143 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1551 | Ja'Marr Chase rec_yds under 76.5 | 155.0 | 0.5261 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1552 | Tee Higgins rec_yds over 76.5 | 32.0 | 0.5145 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1554 | Jahan Dotson rec_yds over 29.5 | 16.0 | 0.5124 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1556 | Bijan Robinson rec_yds under 24.5 | 47.0 | 0.5113 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1557 | Chase Brown rec_yds over 24.5 | 18.0 | 0.493 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1566 | Michael Penix Jr. pass_td over 1.5 | 1.0 | 0.5047 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1568 | Michael Penix Jr. completions over 20.5 | 20.0 | 0.4891 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1569 | Ja'Marr Chase receptions under 6.5 | 10.0 | 0.5299 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1570 | Tee Higgins receptions over 5.5 | 5.0 | 0.5032 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1576 | Jahan Dotson receptions under 1.5 | 2.0 | 0.4959 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1577 | Olamide Zaccheaus receptions over 1.5 | 1.0 | 0.4691 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1579 | Dohnte Meyers receptions under 1.5 | 2.0 | 0.5102 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1583 | Charlie Woerner receptions under 0.5 | 1.0 | 0.5141 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1585 | Chase Brown rush_rec_yds under 69.5 | 75.0 | 0.4587 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1589 | Michael Penix Jr. pass_yds over 222.5 | 162.0 | 0.5183 (Low) | pass | none logged | correlated | **untagged** | same game script as #1528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1599 | Samaje Perine rush_rec_yds under 39.5 | 43.0 | 0.6377 (Medium) | lean | model 57%, market 69%, hist 71% | correlated | variance | same game script as #1528 (variance); own read: variance |
| 1603 | Tyrese Maxey pts under 24.5 | 27.0 | 0.5703 (Medium) | pass | model 50% (against), market 48% (against) | variance | **untagged** | root leg of a 10-leg script loss: #1603, #1605, #1606, #1608, #1609, #1610, #1614, #1707, #1708, #1710; logged as a PASS: no money on it; reviewed for calibration |
| 1605 | Josh Giddey pr under 18.5 | 26.0 | 0.5778 (Medium) | pass | model 60%, market 55% | correlated | **untagged** | same game script as #1603 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1606 | Matas Buzelis pr under 18.5 | 24.0 | 0.6159 (Medium) | lean | model 60%, market 59% | correlated | **untagged** | same game script as #1603 (variance); own read: variance |
| 1608 | LeBron James pts under 17.5 | 22.0 | 0.6028 (Medium) | pass | model 55%, market 51% | correlated | **untagged** | same game script as #1603 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1609 | VJ Edgecombe pts under 12.5 | 13.0 | 0.5552 (Medium) | pass | model 44% (against), market 48% (against) | correlated | **untagged** | same game script as #1603 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1610 | Josh Giddey pts under 11.5 | 19.0 | 0.5943 (Medium) | pass | model 53%, market 51% | correlated | **untagged** | same game script as #1603 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1614 | Tyrese Maxey ast under 5.5 | 7.0 | 0.5413 (Medium) | pass | model 53%, market 50% (against) | correlated | **untagged** | same game script as #1603 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1617 | Daniss Jenkins pra under 17.5 | 40.0 | 0.5492 (Medium) | pass | model 50% (against), market 54% | variance | **untagged** | root leg of a 9-leg script loss: #1617, #1622, #1625, #1628, #1629, #1703, #1739, #1742, #1745; logged as a PASS: no money on it; reviewed for calibration |
| 1622 | Daniss Jenkins pts under 9.5 | 31.0 | 0.5694 (Medium) | pass | model 48% (against), market 49% (against) | correlated | **untagged** | same game script as #1617 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1625 | Kevin Huerter pts under 7.5 | 24.0 | 0.5738 (Medium) | pass | model 46% (against), market 50% (against) | correlated | **untagged** | same game script as #1617 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1628 | Jake LaRavia reb over 3.5 | 1.0 | 0.5577 (Medium) | pass | model 50%, market 53% | correlated | **untagged** | same game script as #1617 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1629 | Cade Cunningham reb over 5.0 | 4.0 | 0.5715 (Medium) | pass | model 55%, market 54% | correlated | **untagged** | same game script as #1617 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1630 | Rudy Gobert pra under 23.5 | 27.0 | 0.5911 (Medium) | pass | model 62%, market 56% | variance | **untagged** | root leg of a 9-leg script loss: #1630, #1700, #1705, #1713, #1714, #1748, #1772, #1773, #1774; logged as a PASS: no money on it; reviewed for calibration |
| 1642 | Walter Clayton Jr. pra under 14.5 | 15.0 | 0.5431 (Medium) | pass | model 58%, market 52% | variance | **untagged** | root leg of a 9-leg script loss: #1642, #1643, #1647, #1648, #1650, #1652, #1749, #1751, #1770; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1643 | Daniel Gafford pr under 14.5 | 23.0 | 0.5484 (Medium) | pass | model 58%, market 51% | correlated | **untagged** | same game script as #1642 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1647 | Daniel Gafford pts under 7.5 | 18.0 | 0.5449 (Medium) | pass | model 46% (against), market 46% (against) | correlated | **untagged** | same game script as #1642 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1648 | Zaccharie Risacher pts under 6.5 | 11.0 | 0.5789 (Medium) | pass | model 45% (against), market 51% | correlated | **untagged** | same game script as #1642 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1650 | Zaccharie Risacher ra under 4.5 | 7.0 | 0.58 (Medium) | pass | model 51%, market 58% | correlated | **untagged** | same game script as #1642 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1652 | Nolan Traore tpm under 1.5 | 2.0 | 0.5428 (Medium) | pass | model 57%, market 49% (against) | correlated | **untagged** | same game script as #1642 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1654 | Paul George pts under 17.5 | 27.0 | 0.5882 (Medium) | pass | model 51%, market 50% | variance | **untagged** | root leg of a 18-leg script loss: #1654, #1655, #1656, #1659, #1660, #1661, #1663, #1664, #1665, #1694, #1718, #1722, #1753, #1755, #1756, #1757, #1758, #1769; logged as a PASS: no money on it; reviewed for calibration |
| 1655 | Neemias Queta pr under 16.5 | 22.0 | 0.5689 (Medium) | pass | model 59%, market 54% | correlated | **untagged** | same game script as #1654 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1656 | Kyle Kuzma pr under 14.5 | 31.0 | 0.5426 (Medium) | pass | model 54%, market 52% | correlated | **untagged** | same game script as #1654 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1659 | Brayden Burries pts under 10.5 | 13.0 | 0.5462 (Medium) | pass | model 48% (against), market 46% (against) | correlated | **untagged** | same game script as #1654 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1660 | Neemias Queta pts under 9.5 | 13.0 | 0.6387 (Medium) | lean | model 55%, market 56% | correlated | **untagged** | same game script as #1654 (variance); own read: variance |
| 1661 | Kyle Kuzma pts under 9.5 | 27.0 | 0.594 (Medium) | pass | model 54%, market 50% | correlated | **untagged** | same game script as #1654 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1663 | Mitchell Robinson pts under 5.5 | 12.0 | 0.6007 (Medium) | pass | model 50% (against), market 52% | correlated | **untagged** | same game script as #1654 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1664 | Jaime Jaquez Jr. reb over 4.5 | 2.0 | 0.5413 (Medium) | pass | model 56%, market 50% (against) | correlated | opportunity | same game script as #1654 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1665 | Tyler Herro reb over 4.0 | 1.0 | 0.5744 (Medium) | pass | model 52%, market 55% | correlated | **untagged** | same game script as #1654 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1667 | Darius Garland pts under 21.5 | 24.0 | 0.5664 (Medium) | pass | model 50%, market 48% (against) | model bias | **untagged** | root leg of a 14-leg script loss: #1667, #1670, #1671, #1672, #1674, #1675, #1676, #1677, #1679, #1682, #1683, #1698, #1728, #1761; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1670 | Jeremiah Fears pts under 14.5 | 25.0 | 0.5645 (Medium) | pass | model 45% (against), market 49% (against) | correlated | **untagged** | same game script as #1667 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1671 | Saddiq Bey pts under 12.5 | 13.0 | 0.549 (Medium) | pass | model 41% (against), market 48% (against) | correlated | **untagged** | same game script as #1667 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1672 | Brook Lopez pts under 11.5 | 20.0 | 0.5428 (Medium) | pass | model 46% (against), market 46% (against) | correlated | **untagged** | same game script as #1667 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1674 | Keaton Wagler pts under 11.5 | 15.0 | 0.5695 (Medium) | pass | model 51%, market 48% (against) | correlated | **untagged** | same game script as #1667 (model bias); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1675 | Darius Garland ra under 9.5 | 10.0 | 0.5412 (Medium) | pass | model 57%, market 51% | correlated | variance | same game script as #1667 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1676 | Darius Garland ast under 7.0 | 10.0 | 0.5496 (Medium) | pass | model 49% (against), market 51% | correlated | **untagged** | same game script as #1667 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1677 | Brook Lopez ra under 6.5 | 8.0 | 0.5465 (Medium) | pass | model 51%, market 53% | correlated | **untagged** | same game script as #1667 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1679 | Rui Hachimura reb over 5.0 | 3.0 | 0.5628 (Medium) | pass | model 52%, market 53% | correlated | **untagged** | same game script as #1667 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1682 | Keaton Wagler reb over 3.5 | 2.0 | 0.568 (Medium) | pass | model 54%, market 54% | correlated | **untagged** | same game script as #1667 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1683 | Saddiq Bey tpm over 1.5 | 1.0 | 0.5457 (Medium) | pass | model 53%, market 52% | correlated | **untagged** | same game script as #1667 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1684 | Darius Acuff Jr. pts under 24.5 | 32.0 | 0.5994 (Medium) | pass | model 55%, market 51% | variance | **untagged** | root leg of a 5-leg script loss: #1684, #1689, #1691, #1737, #1767; logged as a PASS: no money on it; reviewed for calibration |
| 1689 | De'Andre Hunter reb over 4.0 | 3.0 | 0.5762 (Medium) | pass | model 56%, market 54% | correlated | **untagged** | same game script as #1684 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1691 | Bobby Portis Jr. reb over 5.0 | 1.0 | 0.5864 (Medium) | pass | model 59%, market 55% | correlated | **untagged** | same game script as #1684 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1694 | Kyle Kuzma ast over 2.5 | 0.0 | 0.4811 (Low) | pass | model 48% (against), market 54% | correlated | **untagged** | same game script as #1654 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1698 | Kris Dunn pts under 8.5 | 14.0 | 0.5936 (Low) | pass | model 49% (against), market 52% | correlated | variance | same game script as #1667 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1700 | Jaxson Hayes pts under 8.5 | 18.0 | 0.6026 (Medium) | lean | model 56%, market 51% | correlated | model bias | same game script as #1630 (variance); own read: variance |
| 1703 | Duncan Robinson pr over 17.5 | 12.0 | 0.5185 (Low) | pass | model 63%, market 52% | correlated | **untagged** | same game script as #1617 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1705 | Darryn Peterson pra under 24.5 | 36.0 | 0.5183 (Low) | pass | model 70%, market 52% | correlated | **untagged** | same game script as #1630 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1707 | Jalen Smith tpm under 1.5 | 2.0 | 0.5112 (Low) | pass | model 66%, market 51% | correlated | **untagged** | same game script as #1603 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1708 | LeBron James ast over 5.5 | 5.0 | 0.648 (High) | lean | model 68%, market 69% | correlated | **untagged** | same game script as #1603 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 1710 | Caleb Wilson ast over 1.5 | 0.0 | 0.682 (High) | lean | model 70%, market 72% | correlated | **untagged** | same game script as #1603 (variance); own read: variance |
| 1713 | LaMelo Ball ast over 5.5 | 5.0 | 0.6408 (High) | lean | model 66%, market 68% | correlated | **untagged** | same game script as #1630 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 1714 | Ayo Dosunmu ast over 3.5 | 1.0 | 0.6645 (High) | lean | model 72%, market 70% | correlated | **untagged** | same game script as #1630 (variance); own read: variance |
| 1718 | Paul George ra over 6.5 | 4.0 | 0.6497 (High) | lean | model 73%, market 72% | correlated | **untagged** | same game script as #1654 (variance); own read: variance |
| 1722 | Tyler Herro ast over 2.5 | 2.0 | 0.7 (High) | lean | model 77%, market 78% | correlated | **untagged** | same game script as #1654 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 1728 | Dejounte Murray ast over 3.5 | 3.0 | 0.7 (High) | lean | model 77%, market 77% | correlated | **untagged** | same game script as #1667 (model bias); own read: variance; closest possible loss (missed by the minimum) |
| 1737 | Giannis Antetokounmpo ast over 3.5 | 3.0 | 0.7 (High) | lean | model 84%, market 80% | correlated | variance | same game script as #1684 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 1739 | Austin Reaves pts under 25.5 | 43.0 | 0.5964 (Medium) | pass | model 55%, market 51% | correlated | **untagged** | same game script as #1617 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1742 | Collin Sexton pra under 16.5 | 21.0 | 0.5663 (Medium) | pass | model 50% (against), market 57% | correlated | **untagged** | same game script as #1617 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1745 | Collin Sexton pts under 11.5 | 17.0 | 0.5727 (Medium) | pass | model 50% (against), market 49% (against) | correlated | **untagged** | same game script as #1617 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1748 | Rudy Gobert pts under 8.5 | 10.0 | 0.5422 (Medium) | pass | model 41% (against), market 47% (against) | correlated | **untagged** | same game script as #1630 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1749 | Cooper Flagg ra under 13.5 | 17.0 | 0.547 (Medium) | pass | model 63%, market 55% | correlated | **untagged** | same game script as #1642 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1751 | Walter Clayton Jr. ast under 3.5 | 6.0 | 0.5673 (Medium) | pass | model 56%, market 52% | correlated | **untagged** | same game script as #1642 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1753 | Payton Pritchard pra under 20.5 | 21.0 | 0.5462 (Medium) | pass | model 58%, market 52% | correlated | **untagged** | same game script as #1654 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1755 | Brayden Burries pts under 11.5 | 13.0 | 0.5967 (Medium) | pass | model 53%, market 51% | correlated | **untagged** | same game script as #1654 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1756 | Neemias Queta ra under 8.5 | 13.0 | 0.5907 (Medium) | pass | model 61%, market 56% | correlated | **untagged** | same game script as #1654 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1757 | Kel'el Ware reb over 6.5 | 0.0 | 0.5456 (Medium) | pass | model 54%, market 51% | correlated | **untagged** | same game script as #1654 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1758 | AJ Green tpm over 1.5 | 1.0 | 0.5446 (Medium) | pass | model 64%, market 55% | correlated | **untagged** | same game script as #1654 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1761 | Brook Lopez pts under 12.5 | 20.0 | 0.6 (Medium) | pass | model 52%, market 52% | correlated | **untagged** | same game script as #1667 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1767 | Davion Mitchell pts under 13.5 | 17.0 | 0.5678 (Medium) | pass | model 42% (against), market 50% (against) | correlated | **untagged** | same game script as #1684 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1769 | Jayson Tatum ast over 6.5 | 6.0 | 0.4961 (Low) | pass | model 57%, market 53% | correlated | variance | same game script as #1654 (variance); own read: variance; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1770 | Caleb Martin ast under 1.5 | 2.0 | 0.5815 (Low) | pass | model 70% | correlated | variance | same game script as #1642 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1772 | Rudy Gobert pra under 22.5 | 27.0 | 0.5323 (Low) | pass | model 57%, market 50% | correlated | variance | same game script as #1630 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1773 | Ace Bailey reb over 6.0 | 2.0 | 0.5291 (Low) | pass | model 48% (against), market 50% | correlated | variance | same game script as #1630 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1774 | Darryn Peterson pts under 15.5 | 26.0 | 0.5125 (Low) | pass | model 69%, market 51% | correlated | correlated | same game script as #1630 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #1599: 4 carries for 9 yds through three quarters, then 7 for 34 in the 4th with CIN up 14-17 and Chase Brown resting: the flagged worst case (CIN up 14+, 24% of runs, under 59% there). Backup-RB unders carry garbage-time risk when his team is favored
- #1664: 23 min vs 26.5 projected in a 20-point loss (blowout), 2 rebounds
- #1675: 32 min as projected, 0 reb + 10 ast = 10 vs 9.5: missed by the minimum
- #1698: 24 min vs 28.6 projected (fewer minutes) yet 4-7 for 14: shooting variance
- #1700: 29 min vs 23 projected and 6-6 from the field for 18: Utah tightened its rotation (Peterson also +6.5 min); shooting did the rest
- #1737: 34 min vs 32 projected; he scored 29 with 14 boards and dished 3: missed by the minimum in a normal role
- #1769: 29 min as projected; 6 vs 6.5 assists on 6-19 shooting: missed by the minimum (history-list Low pass)
- #1770: 19 min vs 17 projected; 2 vs 1.5 assists: missed by the minimum
- #1772: 31 min vs 27 projected, 15 rebounds: 27 vs 22.5 on a big rebounding night
- #1773: 32 min (29.5 projected), only 2 rebounds: normal role, rate miss
- #1774: 35 min vs 28.5 projected, 11-21 for 26: the same Utah rotation shift as #1700

## 2026-11-07: 105 losses from 23 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 1279 | Jamal Murray pts over 22.5 | 16.0 | 0.5501 (Medium) | pass | model 52%, market 53% | variance | **untagged** | root leg of a 7-leg script loss: #1279, #1281, #1284, #1288, #1292, #1294, #1470; logged as a PASS: no money on it; reviewed for calibration |
| 1281 | Pascal Siakam pts under 20.5 | 23.0 | 0.5832 (Medium) | pass | model 63%, market 50% | correlated | **untagged** | same game script as #1279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1284 | Obi Toppin pr under 16.5 | 17.0 | 0.6258 (Medium) | pass | model 82%, market 54% | correlated | **untagged** | same game script as #1279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1288 | Jamal Murray ra under 11.0 | 14.0 | 0.5571 (Medium) | pass | model 64%, market 49% (against) | correlated | **untagged** | same game script as #1279 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1292 | Obi Toppin reb under 4.5 | 7.0 | 0.5784 (Medium) | pass | model 79%, market 51% | correlated | **untagged** | same game script as #1279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1294 | Pascal Siakam ast under 4.0 | 5.0 | 0.6285 (Medium) | lean | model 72%, market 54% | correlated | model bias | same game script as #1279 (variance); own read: variance |
| 1295 | Michael Porter Jr. pts under 22.5 | 25.0 | 0.5561 (Medium) | pass | model 52%, market 50% (against) | model bias | **untagged** | root leg of a 13-leg script loss: #1295, #1298, #1299, #1300, #1301, #1302, #1303, #1304, #1306, #1307, #1309, #1311, #1417; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1298 | CJ McCollum pr over 15.5 | 13.0 | 0.5439 (Medium) | pass | model 67%, market 50% (against) | correlated | **untagged** | same game script as #1295 (model bias); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1299 | Nolan Traore pr under 13.5 | 20.0 | 0.5469 (Medium) | pass | model 55%, market 52% | correlated | **untagged** | same game script as #1295 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1300 | Mikel Brown Jr. pts under 12.5 | 18.0 | 0.5825 (Medium) | pass | model 58%, market 52% | correlated | **untagged** | same game script as #1295 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1301 | Julius Randle ra under 11.5 | 15.0 | 0.5535 (Medium) | pass | model 52%, market 52% | correlated | **untagged** | same game script as #1295 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1302 | Luguentz Dort pr over 11.5 | 5.0 | 0.5699 (Medium) | pass | model 74%, market 51% | correlated | **untagged** | same game script as #1295 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1303 | Nolan Traore pts under 11.5 | 19.0 | 0.5746 (Medium) | pass | model 56%, market 51% | correlated | **untagged** | same game script as #1295 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1304 | Dyson Daniels pts over 10.5 | 9.0 | 0.5682 (Medium) | pass | model 62%, market 53% | correlated | **untagged** | same game script as #1295 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1306 | Michael Porter Jr. ra under 9.5 | 10.0 | 0.5556 (Medium) | pass | model 53%, market 52% | correlated | **untagged** | same game script as #1295 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1307 | Luguentz Dort pa over 9.5 | 4.0 | 0.578 (Medium) | pass | model 76%, market 52% | correlated | opportunity | same game script as #1295 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1309 | Luguentz Dort pts over 8.5 | 3.0 | 0.556 (Medium) | pass | model 69%, market 49% (against) | correlated | **untagged** | same game script as #1295 (model bias); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1311 | Julius Randle ast under 4.5 | 8.0 | 0.5769 (Medium) | pass | model 49% (against), market 54% | correlated | **untagged** | same game script as #1295 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1312 | Jalen Brunson pra under 36.5 | 46.0 | 0.5409 (Medium) | pass | model 62%, market 51% | variance | **untagged** | root leg of a 12-leg script loss: #1312, #1313, #1314, #1315, #1317, #1318, #1319, #1322, #1325, #1326, #1418, #1473; logged as a PASS: no money on it; reviewed for calibration |
| 1313 | Jalen Brunson pts under 26.5 | 31.0 | 0.5769 (Medium) | pass | model 58%, market 51% | correlated | **untagged** | same game script as #1312 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1314 | Donovan Mitchell pts under 23.5 | 37.0 | 0.5616 (Medium) | pass | model 53%, market 50% | correlated | **untagged** | same game script as #1312 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1315 | Karl-Anthony Towns pts under 19.5 | 29.0 | 0.5789 (Medium) | pass | model 59%, market 51% | correlated | **untagged** | same game script as #1312 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1317 | Mikal Bridges pra under 16.5 | 19.0 | 0.5492 (Medium) | pass | model 68%, market 51% | correlated | **untagged** | same game script as #1312 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1318 | Mikal Bridges pr under 13.5 | 15.0 | 0.5654 (Medium) | pass | model 69%, market 51% | correlated | **untagged** | same game script as #1312 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1319 | Evan Mobley ra under 12.5 | 14.0 | 0.5459 (Medium) | pass | model 58%, market 50% (against) | correlated | **untagged** | same game script as #1312 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1322 | Jalen Brunson ast under 6.5 | 9.0 | 0.6081 (Medium) | pass | model 70%, market 52% | correlated | **untagged** | same game script as #1312 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1325 | Peyton Watson reb under 5.0 | 6.0 | 0.5448 (Medium) | pass | model 62%, market 52% | correlated | **untagged** | same game script as #1312 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1326 | Andre Drummond pts over 4.5 | 0.0 | 0.5459 (Medium) | pass | model 54%, market 52% | correlated | **untagged** | same game script as #1312 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1329 | AJ Dybantsa pr under 22.5 | 25.0 | 0.5682 (Medium) | pass | model 72%, market 50% | variance | **untagged** | root leg of a 13-leg script loss: #1329, #1331, #1333, #1336, #1337, #1338, #1339, #1342, #1344, #1475, #1476, #1477, #1481; logged as a PASS: no money on it; reviewed for calibration |
| 1331 | AJ Dybantsa pts under 17.5 | 19.0 | 0.6318 (Medium) | lean | model 77%, market 52% | correlated | variance | same game script as #1329 (variance); own read: variance |
| 1333 | Jared McCain pts under 13.5 | 19.0 | 0.571 (Medium) | pass | model 53%, market 51% | correlated | **untagged** | same game script as #1329 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1336 | Bilal Coulibaly pr over 10.5 | 5.0 | 0.5521 (Medium) | pass | model 58%, market 53% | correlated | **untagged** | same game script as #1329 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1337 | Shai Gilgeous-Alexander ra under 10.0 | 11.0 | 0.5827 (Medium) | pass | model 69%, market 51% | correlated | **untagged** | same game script as #1329 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1338 | Kyshawn George ra under 9.5 | 13.0 | 0.5871 (Medium) | pass | model 57%, market 55% | correlated | **untagged** | same game script as #1329 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1339 | Isaiah Hartenstein pts over 8.0 | 2.0 | 0.5679 (Medium) | pass | model 58%, market 54% | correlated | **untagged** | same game script as #1329 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1342 | Bilal Coulibaly pts over 7.5 | 0.0 | 0.5427 (Medium) | pass | model 50% (against), market 53% | correlated | **untagged** | same game script as #1329 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1344 | Shai Gilgeous-Alexander ast under 5.5 | 9.0 | 0.606 (Medium) | pass | model 75%, market 50% | correlated | **untagged** | same game script as #1329 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1345 | Stephen Curry pra under 35.5 | 53.0 | 0.5437 (Medium) | pass | model 67%, market 50% | variance | **untagged** | root leg of a 10-leg script loss: #1345, #1346, #1347, #1348, #1349, #1356, #1357, #1358, #1360, #1364; logged as a PASS: no money on it; reviewed for calibration |
| 1346 | Yaxel Lendeborg pra under 30.5 | 34.0 | 0.5474 (Medium) | pass | model 72%, market 49% (against) | correlated | **untagged** | same game script as #1345 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1347 | Stephen Curry pr under 30.5 | 47.0 | 0.5522 (Medium) | pass | model 64%, market 50% | correlated | **untagged** | same game script as #1345 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1348 | Stephen Curry pts under 26.5 | 41.0 | 0.5795 (Medium) | pass | model 61%, market 50% | correlated | **untagged** | same game script as #1345 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1349 | Franz Wagner pts under 24.5 | 30.0 | 0.5489 (Medium) | pass | model 48% (against), market 50% (against) | correlated | **untagged** | same game script as #1345 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1356 | Stephen Curry ra under 9.0 | 12.0 | 0.6399 (Medium) | lean | model 81%, market 55% | correlated | model bias | same game script as #1345 (variance); own read: variance |
| 1357 | Jase Richardson ra under 6.5 | 8.0 | 0.5543 (Medium) | pass | model 51%, market 52% | correlated | **untagged** | same game script as #1345 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1358 | Tristan da Silva ra under 6.5 | 9.0 | 0.552 (Medium) | pass | model 51%, market 52% | correlated | **untagged** | same game script as #1345 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1360 | Brandin Podziemski reb under 5.5 | 7.0 | 0.5454 (Medium) | pass | model 70%, market 50% (against) | correlated | **untagged** | same game script as #1345 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1364 | Stephen Curry reb under 4.0 | 6.0 | 0.5877 (Medium) | pass | model 75%, market 53% | correlated | **untagged** | same game script as #1345 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1366 | Kevin Durant pra under 30.5 | 34.0 | 0.5424 (Medium) | pass | model 64%, market 51% | variance | **untagged** | root leg of a 12-leg script loss: #1366, #1368, #1371, #1372, #1373, #1378, #1381, #1382, #1384, #1385, #1386, #1387; logged as a PASS: no money on it; reviewed for calibration |
| 1368 | Miles Bridges pr under 22.5 | 23.0 | 0.5411 (Medium) | pass | model 51%, market 52% | correlated | **untagged** | same game script as #1366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1371 | Jalen Green pr under 18.5 | 19.0 | 0.5477 (Medium) | pass | model 57%, market 52% | correlated | **untagged** | same game script as #1366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1372 | Jalen Green pts under 15.5 | 16.0 | 0.5779 (Medium) | pass | model 56%, market 51% | correlated | **untagged** | same game script as #1366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1373 | Amen Thompson pts under 14.5 | 17.0 | 0.5724 (Medium) | pass | model 56%, market 51% | correlated | **untagged** | same game script as #1366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1378 | Reed Sheppard pa over 10.5 | 6.0 | 0.5604 (Medium) | pass | model 73%, market 51% | correlated | **untagged** | same game script as #1366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1381 | Collin Gillespie pts over 8.5 | 7.0 | 0.5447 (Medium) | pass | model 50% (against), market 53% | correlated | **untagged** | same game script as #1366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1382 | Reed Sheppard pts over 8.0 | 6.0 | 0.5813 (Medium) | pass | model 72%, market 52% | correlated | **untagged** | same game script as #1366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1384 | Marcus Smart pts over 6.5 | 5.0 | 0.5527 (Medium) | pass | model 59%, market 52% | correlated | **untagged** | same game script as #1366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1385 | Jalen Green ra under 6.5 | 9.0 | 0.5479 (Medium) | pass | model 57%, market 50% (against) | correlated | **untagged** | same game script as #1366 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1386 | Collin Gillespie ra under 6.5 | 7.0 | 0.5984 (Medium) | pass | model 52%, market 57% | correlated | variance | same game script as #1366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1387 | Jabari Smith Jr. reb under 6.0 | 9.0 | 0.5403 (Medium) | pass | model 60%, market 52% | correlated | **untagged** | same game script as #1366 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1390 | Deni Avdija pr over 29.5 | 19.0 | 0.5609 (Medium) | pass | model 53%, market 56% | variance | **untagged** | root leg of a 8-leg script loss: #1390, #1391, #1392, #1393, #1401, #1402, #1404, #1414; logged as a PASS: no money on it; reviewed for calibration |
| 1391 | Deni Avdija pa over 29.5 | 16.0 | 0.5452 (Medium) | pass | model 55%, market 54% | correlated | **untagged** | same game script as #1390 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1392 | Deni Avdija pts over 23.5 | 15.0 | 0.5428 (Medium) | pass | model 51%, market 52% | correlated | **untagged** | same game script as #1390 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1393 | Damian Lillard pa over 23.5 | 19.0 | 0.559 (Medium) | pass | model 51%, market 57% | correlated | **untagged** | same game script as #1390 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1401 | Toumani Camara pa over 12.5 | 4.0 | 0.5503 (Medium) | pass | model 58%, market 54% | correlated | **untagged** | same game script as #1390 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1402 | Jrue Holiday pts over 12.5 | 11.0 | 0.5507 (Medium) | pass | model 50%, market 54% | correlated | **untagged** | same game script as #1390 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1404 | Donovan Clingan pts over 11.0 | 6.0 | 0.5461 (Medium) | pass | model 58%, market 51% | correlated | **untagged** | same game script as #1390 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1414 | Devin Vassell ast under 2.5 | 3.0 | 0.5408 (Medium) | pass | model 42% (against), market 51% | correlated | **untagged** | same game script as #1390 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1417 | Day'Ron Sharpe pra under 20.5 | 35.0 | 0.5399 (Low) | pass | model 58%, market 52% | correlated | role/lineup | same game script as #1295 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1418 | Jalen Brunson ra under 9.5 | 15.0 | 0.5647 (Medium) | pass | model 66%, market 50% (against) | correlated | **untagged** | same game script as #1312 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1427 | Auston Matthews nhl_toi under 20.25 | 22.95 | 0.5716 (Low) | pass | model 69% | variance | **untagged** | root leg of a 5-leg script loss: #1427, #1436, #1438, #1440, #1490; logged as a PASS: no money on it; reviewed for calibration |
| 1428 | Ryker Evans nhl_blocks under 1.5 | 3.0 | 0.5712 (Low) | pass | model 61%, market 56% | variance | **untagged** | root leg of a 3-leg script loss: #1428, #1434, #1485; logged as a PASS: no money on it; reviewed for calibration |
| 1431 | Shea Theodore nhl_sog over 1.5 | 0.0 | 0.4861 (Low) | pass | model 59% | variance | **untagged** | we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1434 | Chandler Stephenson nhl_fow over 8.5 | 8.0 | 0.5187 (Low) | pass | model 59% | correlated | **untagged** | same game script as #1428 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1435 | Brandon Hagel nhl_sog over 2.5 | 0.0 | 0.5571 (Low) | pass | model 63%, market 56% | variance | **untagged** | root leg of a 2-leg script loss: #1435, #1486; logged as a PASS: no money on it; reviewed for calibration |
| 1436 | Nick Suzuki nhl_assists over 0.5 | 0.0 | 0.5264 (Low) | pass | model 50%, market 53% | correlated | **untagged** | same game script as #1427 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1438 | Noah Dobson nhl_blocks under 1.5 | 3.0 | 0.5087 (Low) | pass | model 54% | correlated | **untagged** | same game script as #1427 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1440 | Auston Matthews nhl_fow over 8.5 | 8.0 | 0.5042 (Low) | pass | model 52% | correlated | **untagged** | same game script as #1427 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1443 | Emil Heineman nhl_sog under 1.5 | 2.0 | 0.4947 (Low) | pass | model 62%, market 49% (against) | model bias | **untagged** | root leg of a 2-leg script loss: #1443, #1487; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1446 | Ben Kindel nhl_points under 0.5 | 1.0 | 0.4807 (Low) | pass | model 66%, market 50% (against) | model bias | **untagged** | root leg of a 2-leg script loss: #1446, #1492; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1451 | Eli Stowers rec_yds over 5.5 | 0.0 | 0.9816 (Low) | pass | model 47% (against), market 100%, hist 50% (against) | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 1452 | Aaron Jones Sr. rush_att over 8.5 | 5.0 | 0.5496 (Low) | pass | model 57%, market 50% (against), hist 71% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 1456 | Jadarian Price rush_rec_yds under 68.5 | 78.0 | 0.571 (Low) | pass | model 61%, market 50% (against), hist 100% | variance | **untagged** | root leg of a 3-leg script loss: #1456, #1466, #1501; logged as a PASS: no money on it; reviewed for calibration |
| 1465 | Chuba Hubbard rec_yds over 17.5 | 17.0 | 0.5271 (Low) | pass | model 51%, market 52%, hist 57% | variance | **untagged** | root leg of a 2-leg script loss: #1465, #1498; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1466 | Jadarian Price receptions under 1.5 | 4.0 | 0.5261 (Low) | pass | model 53%, market 50% (against), hist 50% (against) | correlated | **untagged** | same game script as #1456 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1467 | Dak Prescott pass_yds under 260.5 | 335.0 | 0.5186 (Low) | pass | model 52%, market 50% (against), hist 50% (against) | model bias | **untagged** | root leg of a 2-leg script loss: #1467, #1503; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1470 | Obi Toppin pra under 16.5 | 19.0 | 0.5663 (Medium) | pass | model 76%, market 50% | correlated | **untagged** | same game script as #1279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1473 | Landry Shamet pts over 9.5 | 9.0 | 0.5637 (Medium) | pass | model 49% (against), market 56% | correlated | **untagged** | same game script as #1312 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1475 | Isaiah Hartenstein pr over 18.5 | 16.0 | 0.5495 (Medium) | pass | model 58%, market 53% | correlated | **untagged** | same game script as #1329 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1476 | Isaiah Hartenstein pa over 11.5 | 8.0 | 0.5459 (Medium) | pass | model 59%, market 53% | correlated | **untagged** | same game script as #1329 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1477 | Aday Mara pts under 8.5 | 18.0 | 0.5509 (Medium) | pass | model 48% (against), market 50% (against) | correlated | **untagged** | same game script as #1329 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1481 | Trae Young ra over 11.5 | 8.0 | 0.4466 (Low) | pass | model 35% (against), market 56% | correlated | opportunity | same game script as #1329 (variance); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1482 | Leo Carlsson nhl_sog under 2.5 | 3.0 | 0.482 (Low) | pass | model 59% | variance | **untagged** | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1483 | Sebastian Aho nhl_toi over 19.25 | 14.9 | 0.5551 (Low) | pass | model 81% | variance | **untagged** | root leg of a 2-leg script loss: #1483, #1488; logged as a PASS: no money on it; reviewed for calibration |
| 1485 | Matty Beniers nhl_sog under 1.5 | 2.0 | 0.5357 (Low) | pass | model 63%, market 54% | correlated | **untagged** | same game script as #1428 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1486 | Olli Maatta nhl_blocks over 1.5 | 1.0 | 0.5203 (Low) | pass | model 53%, market 52% | correlated | **untagged** | same game script as #1435 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1487 | Victor Eklund nhl_sog under 1.5 | 2.0 | 0.5202 (Low) | pass | model 63%, market 52% | correlated | **untagged** | same game script as #1443 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1488 | William Carrier nhl_pm under 0.5 | 2.0 | 0.5156 (Low) | pass | model 58% | correlated | **untagged** | same game script as #1483 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1489 | Vincent Trocheck nhl_sog over 1.5 | 1.0 | 0.4946 (Low) | pass | model 50%, market 51% | variance | **untagged** | we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1490 | Nick Suzuki nhl_toi over 20.75 | 18.4 | 0.4912 (Low) | pass | model 55% | correlated | **untagged** | same game script as #1427 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1492 | Artemi Panarin nhl_toi over 21.75 | 21.2 | 0.4899 (Low) | pass | model 54% | correlated | **untagged** | same game script as #1446 (model bias); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1498 | Evan Engram receptions under 2.0 | 4.0 | 0.6121 (Medium) | lean | model 57%, market 63%, hist 71% | correlated | correlated | same game script as #1465 (variance); own read: variance |
| 1501 | Jadarian Price rush_rec_yds under 69.5 | 78.0 | 0.5621 (Low) | pass | model 61%, market 48% (against), hist 100% | correlated | **untagged** | same game script as #1456 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1502 | Brandin Cooks rec_yds under 16.5 | 25.0 | 0.5356 (Low) | pass | model 53%, market 50% (against), hist 100% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 1503 | Laquon Treadwell rec_yds over 14.5 | 0.0 | 0.5228 (Low) | pass | model 50% (against), market 50% (against), hist 88% | correlated | **untagged** | same game script as #1467 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1509 | Kenny Gainwell receptions under 1.5 | 3.0 | 0.5139 (Low) | pass | model 51%, market 50% (against), hist 50% (against) | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #1294: minutes projected 28 vs 33 in his last 5 (L28 WARN shown); played 32 and dished 5. Same finding as #1356: the minutes-WARN group beats its predictions, no drop rule
- #1307: 20 min vs 30 projected in a 3-point game (benched or foul trouble, not a blowout): volume, not rate
- #1331: 31 min vs 29 projected, 7-15 FG for 19 in a 39-point OKC blowout: normal role, ordinary shooting variance
- #1356: minutes projected 26 vs 30 in his last 5 (L28 WARN shown); played 36 in a 7-point game. Unders with the minutes WARN are 33-17 (66% vs 57% predicted, n=50), so no new drop rule: the WARN stays a warning
- #1386: 20 min vs 23 projected; 7 vs 6.5, missed by the minimum
- #1417: 32 min vs 22 projected, 10 reb 13 ast: his role expanded well past the projection; history-list Low pass
- #1481: history-list Low pass: 28 min vs 32 projected in a 39-point loss (blowout minutes cut), 1-6 FG
- #1498: 5 targets, 4 catches: the flagged risk (Carolina without both starting LBs who cover tight ends) played out; DEN won 26-21

Detail from the feeds:
- #1427 Auston Matthews: error=HTTPError
- #1428 Ryker Evans: error=HTTPError
- #1431 Shea Theodore: error=HTTPError
- #1434 Chandler Stephenson: error=HTTPError
- #1435 Brandon Hagel: error=HTTPError
- #1436 Nick Suzuki: error=HTTPError
- #1438 Noah Dobson: error=HTTPError
- #1440 Auston Matthews: error=HTTPError
- #1443 Emil Heineman: error=HTTPError
- #1446 Ben Kindel: error=HTTPError
- #1482 Leo Carlsson: error=HTTPError
- #1483 Sebastian Aho: error=HTTPError
- #1485 Matty Beniers: error=HTTPError
- #1486 Olli Maatta: error=HTTPError
- #1487 Victor Eklund: error=HTTPError
- #1488 William Carrier: error=HTTPError
- #1489 Vincent Trocheck: error=HTTPError
- #1490 Nick Suzuki: error=HTTPError
- #1492 Artemi Panarin: error=HTTPError

## 2026-11-06: 285 losses from 36 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 615 | Evan Mobley pra under 31.5 | 32.0 | 0.5774 (Medium) | pass | model 72%, market 51% | variance | **untagged** | root leg of a 20-leg script loss: #615, #622, #859, #862, #863, #933, #987, #1096, #1098, #1099, #1101, #1102, #1103, #1104, #1136, #1138, #1162, #1165, #1166, #1169; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 618 | Collin Murray-Boyles pr under 18.5 | 26.0 | 0.5464 (Low) | pass | model 72% | variance | role/lineup | root leg of a 31-leg script loss: #618, #624, #896, #897, #898, #900, #902, #1005, #1006, #1007, #1008, #1010, #1013, #1016, #1018, #1020, #1123, #1124, #1126, #1180, #1181, #1182, #1183, #1186, #1187, #1189, #1192, #1193, #1219, #1221, #1225; logged as a PASS: no money on it; reviewed for calibration |
| 621 | Naji Marshall ra over 7.5 | 6.0 | 0.4368 (Low) | pass | model 22% (against) | variance | **untagged** | root leg of a 17-leg script loss: #621, #634, #881, #882, #883, #884, #885, #888, #931, #934, #1000, #1001, #1004, #1115, #1118, #1119, #1120; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 622 | Tyrese Maxey pra over 33.5 | 24.0 | 0.5087 (Low) | pass | model 40% (against), market 54% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 624 | Brayden Burries pa under 13.5 | 27.0 | 0.5076 (Low) | pass | model 54% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 632 | Deni Avdija tpm over 1.5 | 1.0 | 0.518 (Low) | pass | model 59% | variance | **untagged** | root leg of a 23-leg script loss: #632, #923, #925, #926, #927, #928, #1028, #1029, #1032, #1033, #1034, #1036, #1037, #1040, #1132, #1133, #1134, #1195, #1228, #1229, #1244, #1246, #1247; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 634 | Ace Bailey pra over 20.5 | 18.0 | 0.5528 (Medium) | pass | model 57%, market 55% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 635 | Cedric Coward ra over 10.0 | 9.0 | 0.507 (Low) | pass | model 54% | variance | **untagged** | root leg of a 5-leg script loss: #635, #865, #1107, #1212, #1235; logged as a PASS: no money on it; reviewed for calibration |
| 648 | Aryna Sabalenka tennis_games under 22.5 | 25.0 | 0.5184 (Low) | pass | model 59%, market 50% (against) | variance | **untagged** | root leg of a 2-leg script loss: #648, #649; logged as a PASS: no money on it; reviewed for calibration |
| 649 | Aryna Sabalenka tennis_games_won under 12.5 | 14.0 | 0.5687 (Low) | pass | model 57% | correlated | **untagged** | same game script as #648 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 652 | Elina Svitolina tennis_games_won over 11.5 | 4.0 | 0.5664 (Low) | pass | model 57% | variance | **untagged** | root leg of a 2-leg script loss: #652, #838; logged as a PASS: no money on it; reviewed for calibration |
| 653 | Matvei Gridin nhl_sog over 2.0 | 1.0 | 0.5462 (Low) | pass | model 50%, market 56% | variance | **untagged** | root leg of a 4-leg script loss: #653, #667, #668, #691; logged as a PASS: no money on it; reviewed for calibration |
| 659 | Kiefer Sherwood nhl_sog over 1.5 | 1.0 | 0.5312 (Low) | pass | model 56%, market 52% | variance | **untagged** | root leg of a 11-leg script loss: #659, #672, #676, #679, #683, #684, #687, #688, #692, #947, #948; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 661 | Olen Zellweger nhl_sog over 1.5 | 0.0 | 0.5621 (Low) | pass | model 59%, market 56% | variance | **untagged** | root leg of a 10-leg script loss: #661, #665, #670, #673, #685, #689, #690, #693, #944, #1076; logged as a PASS: no money on it; reviewed for calibration |
| 665 | Adam Fantilli nhl_toi over 21.25 | 18.87 | 0.5256 (Low) | pass | model 62% | correlated | **untagged** | same game script as #661 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 667 | Zach Whitecloud nhl_hits under 1.5 | 3.0 | 0.5222 (Low) | pass | model 61% | correlated | **untagged** | same game script as #653 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 668 | Mikael Granlund nhl_fow under 9.0 | 10.0 | 0.5214 (Low) | pass | model 61% | correlated | **untagged** | same game script as #653 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 670 | Jack Quinn nhl_sog under 2.5 | 3.0 | 0.519 (Low) | pass | model 50%, market 52% | correlated | **untagged** | same game script as #661 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 672 | Joel Eriksson Ek nhl_pm under 0.5 | 2.0 | 0.5165 (Low) | pass | model 58% | correlated | **untagged** | same game script as #659 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 673 | Beck Malenstyn nhl_hits under 3.5 | 4.0 | 0.516 (Low) | pass | model 58% | correlated | **untagged** | same game script as #661 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 676 | Maxim Shabanov nhl_points under 0.5 | 1.0 | 0.5134 (Low) | pass | model 54%, market 51% | correlated | **untagged** | same game script as #659 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 679 | Macklin Celebrini nhl_toi under 22.75 | 24.98 | 0.5095 (Low) | pass | model 55% | correlated | **untagged** | same game script as #659 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 683 | Yakov Trenin nhl_hits under 4.5 | 5.0 | 0.5077 (Low) | pass | model 54% | correlated | **untagged** | same game script as #659 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 684 | Will Smith nhl_points under 0.5 | 1.0 | 0.5073 (Low) | pass | model 59%, market 49% (against) | correlated | **untagged** | same game script as #659 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 685 | Jason Zucker nhl_sog under 1.5 | 3.0 | 0.5069 (Low) | pass | model 53% | correlated | **untagged** | same game script as #661 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 687 | Olli Maatta nhl_blocks under 1.5 | 2.0 | 0.5046 (Low) | pass | model 52% | correlated | **untagged** | same game script as #659 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 688 | Adam Gaudette nhl_hits under 0.5 | 1.0 | 0.5043 (Low) | pass | model 52% | correlated | **untagged** | same game script as #659 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 689 | Sean Monahan nhl_hits under 0.5 | 1.0 | 0.5041 (Low) | pass | model 52% | correlated | **untagged** | same game script as #661 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 690 | Kent Johnson nhl_points under 0.5 | 2.0 | 0.502 (Low) | pass | model 56%, market 49% (against) | correlated | **untagged** | same game script as #661 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 691 | Morgan Frost nhl_points under 0.5 | 2.0 | 0.4999 (Low) | pass | model 51%, market 50% (against) | correlated | **untagged** | same game script as #653 (variance); own read: model bias; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 692 | Mason Marchment nhl_sog over 1.5 | 0.0 | 0.4984 (Low) | pass | model 52%, market 49% (against) | correlated | **untagged** | same game script as #659 (variance); own read: model bias; we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 693 | Valeri Nichushkin nhl_sog over 1.5 | 0.0 | 0.4883 (Low) | pass | model 52%, market 48% (against) | correlated | **untagged** | same game script as #661 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 699 | Kenny Gainwell receptions under 2.0 | 3.0 | 0.6041 (Medium) | lean | model 55%, market 64%, hist 67% | variance | variance | root leg of a 4-leg script loss: #699, #750, #754, #956 |
| 703 | Ja'Marr Chase receptions under 7.0 | 10.0 | 0.573 (Low) | pass | model 56%, market 56%, hist 67% | variance | **untagged** | root leg of a 2-leg script loss: #703, #772; logged as a PASS: no money on it; reviewed for calibration |
| 704 | Tetairoa McMillan receptions over 5.0 | 4.0 | 0.5695 (Low) | pass | model 54%, market 58%, hist 60% | variance | **untagged** | root leg of a 12-leg script loss: #704, #705, #731, #748, #749, #785, #787, #819, #823, #824, #954, #961; logged as a PASS: no money on it; reviewed for calibration |
| 705 | Jonah Coleman rush_rec_yds under 87.5 | 88.0 | 0.5692 (Low) | pass | model 62%, market 50% (against), hist 75% | correlated | **untagged** | same game script as #704 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 706 | Jadarian Price rush_rec_yds under 67.5 | 78.0 | 0.5615 (Low) | pass | model 60%, market 49% (against), hist 100% | model bias | **untagged** | root leg of a 5-leg script loss: #706, #741, #803, #960, #1068; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 707 | J.J. McCarthy rush_yds under 12.5 | 22.0 | 0.5678 (Low) | pass | model 56%, hist 67% | variance | **untagged** | root leg of a 6-leg script loss: #707, #784, #792, #812, #818, #1072; logged as a PASS: no money on it; reviewed for calibration |
| 709 | Rachaad White rush_rec_yds under 59.5 | 69.0 | 0.5651 (Low) | pass | model 61%, market 50% (against), hist 67% | variance | **untagged** | root leg of a 4-leg script loss: #709, #713, #716, #745; logged as a PASS: no money on it; reviewed for calibration |
| 710 | Woody Marks rush_att under 17.0 | 18.0 | 0.5608 (Low) | pass | model 55%, market 54%, hist 86% | variance | **untagged** | root leg of a 4-leg script loss: #710, #780, #786, #801; logged as a PASS: no money on it; reviewed for calibration |
| 712 | Jordan Love rush_yds under 3.5 | 13.0 | 0.5537 (Low) | pass | model 58%, market 50% (against), hist 75% | variance | **untagged** | root leg of a 4-leg script loss: #712, #756, #771, #796; logged as a PASS: no money on it; reviewed for calibration |
| 713 | Puka Nacua receptions under 8.0 | 14.0 | 0.5521 (Low) | pass | model 54%, market 56%, hist 40% (against) | correlated | **untagged** | same game script as #709 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 716 | Konata Mumpfield rec_yds under 16.5 | 20.0 | 0.5505 (Low) | pass | model 52%, hist 86% | correlated | **untagged** | same game script as #709 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 730 | Ashton Jeanty rush_att over 8.5 | 6.0 | 0.5398 (Low) | pass | model 55%, market 50% (against), hist 75% | variance | **untagged** | root leg of a 6-leg script loss: #730, #751, #769, #782, #783, #955; logged as a PASS: no money on it; reviewed for calibration |
| 731 | J.K. Dobbins rush_att over 7.5 | 4.0 | 0.5392 (Low) | pass | model 54%, market 50% (against), hist 75% | correlated | **untagged** | same game script as #704 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 734 | Braelon Allen rush_yds over 33.5 | 33.0 | 0.5377 (Low) | pass | model 52%, market 52%, hist 75% | variance | **untagged** | root leg of a 2-leg script loss: #734, #789; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 741 | Cooper Kupp rec_yds under 20.5 | 32.0 | 0.5338 (Low) | pass | model 52%, hist 62% | correlated | **untagged** | same game script as #706 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 745 | Chig Okonkwo receptions under 3.5 | 6.0 | 0.5318 (Low) | pass | model 54%, market 50% (against), hist 60% | correlated | **untagged** | same game script as #709 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 746 | Tyler Goodson rush_rec_yds under 27.5 | 77.0 | 0.5311 (Low) | pass | model 54%, market 50% (against), hist 60% | variance | **untagged** | root leg of a 6-leg script loss: #746, #766, #767, #775, #816, #964; logged as a PASS: no money on it; reviewed for calibration |
| 748 | Courtland Sutton rec_yds under 36.5 | 45.0 | 0.5307 (Low) | pass | model 54%, market 49% (against), hist 62% | correlated | **untagged** | same game script as #704 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 749 | Evan Engram rec_yds under 18.5 | 33.0 | 0.5307 (Low) | pass | model 52%, market 50% (against), hist 75% | correlated | **untagged** | same game script as #704 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 750 | Tez Johnson rec_yds under 14.5 | 76.0 | 0.5302 (Low) | pass | model 52%, hist 50% (against) | correlated | **untagged** | same game script as #699 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 751 | Brock Bowers rec_yds under 76.5 | 111.0 | 0.5291 (Low) | pass | model 52%, market 53%, hist 33% (against) | correlated | **untagged** | same game script as #730 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 754 | Luther Burden III rec_yds under 65.5 | 97.0 | 0.528 (Low) | pass | model 53%, market 49% (against), hist 75% | correlated | **untagged** | same game script as #699 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 756 | Savion Williams rush_yds under 3.5 | 13.0 | 0.5274 (Low) | pass | model 54%, hist 0% (against) | correlated | **untagged** | same game script as #712 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 760 | Jahmyr Gibbs rec_yds over 31.5 | 0.0 | 0.5264 (Low) | pass | model 50% (against), market 54%, hist 43% (against) | variance | **untagged** | root leg of a 5-leg script loss: #760, #768, #774, #810, #959; logged as a PASS: no money on it; reviewed for calibration |
| 766 | Tyler Warren rec_yds under 42.5 | 44.0 | 0.5254 (Low) | pass | model 52%, market 50% (against), hist 67% | correlated | **untagged** | same game script as #746 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 767 | Seth McGowan rush_yds under 25.5 | 45.0 | 0.5253 (Low) | pass | model 53%, market 50% (against), hist 50% (against) | correlated | **untagged** | same game script as #746 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 768 | Jared Goff pass_att over 30.5 | 25.0 | 0.5245 (Low) | pass | model 52%, market 50% (against), hist 71% | correlated | **untagged** | same game script as #760 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 769 | Kirk Cousins pass_att over 36.0 | 32.0 | 0.5245 (Low) | pass | model 51%, market 53%, hist 38% (against) | correlated | **untagged** | same game script as #730 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 771 | Efton Chism III rec_yds under 30.5 | 49.0 | 0.5243 (Low) | pass | model 52%, market 50% (against), hist 57% | correlated | **untagged** | same game script as #712 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 772 | Bijan Robinson rec_yds under 25.5 | 47.0 | 0.5242 (Low) | pass | model 52%, market 50% (against), hist 62% | correlated | **untagged** | same game script as #703 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 774 | Amon-Ra St. Brown rec_yds under 76.5 | 86.0 | 0.5238 (Low) | pass | model 51%, market 50% (against), hist 71% | correlated | **untagged** | same game script as #760 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 775 | Javonte Williams rush_rec_yds under 86.5 | 124.0 | 0.5237 (Low) | pass | model 51%, market 50% (against), hist 75% | correlated | **untagged** | same game script as #746 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 778 | Denzel Boston rec_yds under 46.5 | 98.0 | 0.5219 (Low) | pass | model 51%, market 50% (against), hist 62% | variance | **untagged** | root leg of a 4-leg script loss: #778, #779, #802, #811; logged as a PASS: no money on it; reviewed for calibration |
| 779 | Juwan Johnson rec_yds under 29.5 | 34.0 | 0.5218 (Low) | pass | model 52%, hist 43% (against) | correlated | **untagged** | same game script as #778 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 780 | C.J. Stroud pass_td under 1.5 | 5.0 | 0.5216 (Low) | pass | model 53%, market 50% (against), hist 43% (against) | correlated | **untagged** | same game script as #710 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 782 | Jordan Watkins receptions under 1.5 | 4.0 | 0.5214 (Low) | pass | model 53%, market 50% (against), hist 33% (against) | correlated | **untagged** | same game script as #730 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 783 | Kaelon Black rush_yds under 39.5 | 70.0 | 0.5213 (Low) | pass | model 51%, market 50% (against), hist 71% | correlated | **untagged** | same game script as #730 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 784 | Malik Nabers receptions over 5.5 | 5.0 | 0.5212 (Low) | pass | model 51%, market 50% (against), hist 71% | correlated | **untagged** | same game script as #707 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 785 | Bo Nix pass_att under 32.5 | 37.0 | 0.5206 (Low) | pass | model 50%, market 50% (against), hist 75% | correlated | **untagged** | same game script as #704 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 786 | Keaton Mitchell rec_yds under 11.5 | 34.0 | 0.5205 (Low) | pass | model 52%, hist 43% (against) | correlated | **untagged** | same game script as #710 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 787 | Troy Franklin rec_yds under 6.5 | 31.0 | 0.5201 (Low) | pass | model 51%, market 50% (against), hist 57% | correlated | **untagged** | same game script as #704 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 789 | Kenyon Sadiq rec_yds under 17.5 | 49.0 | 0.52 (Low) | pass | model 51%, market 50% (against), hist 62% | correlated | **untagged** | same game script as #734 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 792 | Dallas Goedert rec_yds under 35.5 | 50.0 | 0.5189 (Low) | pass | model 54%, market 48% (against), hist 33% (against) | correlated | **untagged** | same game script as #707 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 796 | DeMario Douglas receptions under 3.5 | 5.0 | 0.518 (Low) | pass | model 51%, market 50% (against), hist 62% | correlated | **untagged** | same game script as #712 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 801 | Tre' Harris receptions under 2.5 | 3.0 | 0.516 (Low) | pass | model 52%, market 50% (against), hist 33% (against) | correlated | **untagged** | same game script as #710 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 802 | Noah Fant rec_yds under 8.5 | 12.0 | 0.5155 (Low) | pass | model 51%, hist 40% (against) | correlated | **untagged** | same game script as #778 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 803 | Michael Wilson rec_yds under 49.5 | 60.0 | 0.515 (Low) | pass | model 52%, market 50% (against), hist 38% (against) | correlated | **untagged** | same game script as #706 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 810 | Caleb Douglas rec_yds under 40.5 | 70.0 | 0.5109 (Low) | pass | model 51%, market 50% (against), hist 25% (against) | correlated | **untagged** | same game script as #760 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 811 | Chris Olave rec_yds under 71.5 | 98.0 | 0.5106 (Low) | pass | model 51%, market 49% (against), hist 43% (against) | correlated | **untagged** | same game script as #778 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 812 | Isaiah Likely rec_yds under 43.5 | 53.0 | 0.5104 (Low) | pass | model 50%, market 50% (against), hist 43% (against) | correlated | **untagged** | same game script as #707 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 816 | Jonathan Taylor rec_yds under 17.5 | 18.0 | 0.5082 (Low) | pass | model 50%, market 50% (against), hist 38% (against) | correlated | **untagged** | same game script as #746 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 818 | Darnell Mooney rec_yds under 12.5 | 54.0 | 0.507 (Low) | pass | model 51%, market 48% (against), hist 43% (against) | correlated | **untagged** | same game script as #707 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 819 | Darren Waller rec_yds under 18.5 | 90.0 | 0.507 (Low) | pass | model 50%, market 50% (against), hist 29% (against) | correlated | **untagged** | same game script as #704 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 823 | Tommy Tremble rec_yds under 16.5 | 24.0 | 0.5042 (Low) | pass | model 50%, market 48% (against), hist 43% (against) | correlated | **untagged** | same game script as #704 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 824 | Mitchell Evans rec_yds under 7.5 | 20.0 | 0.5029 (Low) | pass | model 50%, market 50% (against), hist 14% (against) | correlated | **untagged** | same game script as #704 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 827 | Aaron Jones Sr. rush_rec_yds over 42.5 | 21.0 | 0.6149 (Medium) | lean | model 56%, market 52%, hist 57% | variance | **untagged** | root leg of a 5-leg script loss: #827, #828, #832, #833, #951 |
| 828 | Dawson Knox rec_yds under 7.5 | 37.0 | 0.4926 (Low) | pass | model 52%, market 50% (against), hist 86% | correlated | **untagged** | same game script as #827 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 832 | James Cook III rush_att under 18.5 | 31.0 | 0.5226 (Low) | pass | model 54%, market 50% (against), hist 29% (against) | correlated | **untagged** | same game script as #827 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 833 | Khalil Shakir rec_yds under 38.5 | 58.0 | 0.5219 (Low) | pass | model 52%, market 51%, hist 43% (against) | correlated | **untagged** | same game script as #827 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 838 | Mirra Andreeva tennis_games over 21.5 | 16.0 | 0.4878 (Low) | pass | model 44% (against), market 50% (against) | correlated | **untagged** | same game script as #652 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 839 | Jayson Tatum pr under 34.5 | 42.0 | 0.5596 (Medium) | pass | model 74%, market 51% | variance | **untagged** | root leg of a 20-leg script loss: #839, #840, #841, #843, #844, #846, #847, #849, #967, #968, #969, #972, #973, #1080, #1081, #1082, #1153, #1154, #1155, #1202; logged as a PASS: no money on it; reviewed for calibration |
| 840 | Jayson Tatum pa under 33.5 | 43.0 | 0.5495 (Medium) | pass | model 71%, market 51% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 841 | Brandon Miller pr over 26.5 | 10.0 | 0.5446 (Medium) | pass | model 65%, market 52% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 843 | Derrick White pra under 21.5 | 27.0 | 0.5589 (Medium) | pass | model 57%, market 52% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 844 | Payton Pritchard pra under 20.5 | 23.0 | 0.565 (Medium) | pass | model 63%, market 51% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 846 | Grayson Allen pa over 15.5 | 3.0 | 0.5413 (Medium) | pass | model 59%, market 53% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 847 | Naz Reid reb over 7.5 | 6.0 | 0.586 (Medium) | pass | model 68%, market 51% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 849 | Grayson Allen reb over 2.5 | 2.0 | 0.569 (Medium) | pass | model 60%, market 51% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 850 | Trae Young pra under 33.5 | 35.0 | 0.5769 (Medium) | pass | model 70%, market 51% | variance | **untagged** | root leg of a 19-leg script loss: #850, #851, #852, #855, #932, #976, #978, #980, #984, #986, #1062, #1084, #1085, #1088, #1092, #1094, #1135, #1159, #1199; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 851 | Onyeka Okongwu pra under 27.5 | 33.0 | 0.5426 (Medium) | pass | model 60%, market 50% (against) | correlated | **untagged** | same game script as #850 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 852 | Alex Sarr pra under 21.5 | 24.0 | 0.542 (Medium) | pass | model 58%, market 50% (against) | correlated | **untagged** | same game script as #850 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 855 | Trae Young ast under 9.5 | 10.0 | 0.5533 (Medium) | pass | model 71%, market 51% | correlated | **untagged** | same game script as #850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 859 | Donovan Mitchell pa under 30.5 | 31.0 | 0.5539 (Medium) | pass | model 71%, market 51% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 862 | Donovan Mitchell reb under 5.0 | 7.0 | 0.5802 (Medium) | pass | model 65%, market 56% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 863 | James Harden reb under 5.0 | 6.0 | 0.5734 (Medium) | pass | model 61%, market 56% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 865 | Ajay Mitchell pra under 28.5 | 41.0 | 0.5537 (Medium) | pass | model 64%, market 50% (against) | correlated | **untagged** | same game script as #635 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 874 | Jonathan Kuminga pra under 23.5 | 29.0 | 0.5454 (Medium) | pass | model 49% (against), market 52% | variance | **untagged** | root leg of a 7-leg script loss: #874, #905, #906, #1108, #1111, #1176, #1216; logged as a PASS: no money on it; reviewed for calibration |
| 881 | Lauri Markkanen pra under 29.5 | 33.0 | 0.5597 (Medium) | pass | model 67%, market 50% (against) | correlated | **untagged** | same game script as #621 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 882 | Lauri Markkanen pr under 27.5 | 32.0 | 0.5469 (Medium) | pass | model 69%, market 51% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 883 | Lauri Markkanen pa under 23.5 | 25.0 | 0.5513 (Medium) | pass | model 70%, market 51% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 884 | Darryn Peterson pra under 21.5 | 28.0 | 0.5467 (Medium) | pass | model 58%, market 50% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 885 | Lauri Markkanen pts under 21.5 | 24.0 | 0.5791 (Medium) | pass | model 72%, market 54% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 888 | Jaxson Hayes pra under 16.5 | 17.0 | 0.5489 (Medium) | pass | model 56%, market 51% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 896 | RJ Barrett pra under 36.5 | 39.0 | 0.5668 (Medium) | pass | model 66%, market 51% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 897 | Tyler Herro pra under 29.5 | 38.0 | 0.5468 (Medium) | pass | model 53%, market 52% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 898 | Collin Murray-Boyles pra under 22.5 | 28.0 | 0.591 (Medium) | pass | model 79%, market 50% (against) | correlated | **untagged** | same game script as #618 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 900 | Collin Murray-Boyles pr under 20.5 | 26.0 | 0.5778 (Medium) | pass | model 79%, market 51% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 902 | Collin Murray-Boyles pa under 16.5 | 21.0 | 0.5888 (Medium) | pass | model 81%, market 52% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 905 | Jonathan Kuminga reb under 6.0 | 8.0 | 0.5585 (Medium) | pass | model 59%, market 55% | correlated | **untagged** | same game script as #874 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 906 | Saddiq Bey reb under 4.0 | 5.0 | 0.5413 (Medium) | pass | model 59%, market 53% | correlated | **untagged** | same game script as #874 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 910 | Darius Acuff Jr. pra under 32.5 | 33.0 | 0.5485 (Medium) | pass | model 53%, market 52% | variance | **untagged** | root leg of a 18-leg script loss: #910, #911, #914, #916, #918, #920, #1022, #1024, #1026, #1027, #1237, #1238, #1239, #1240, #1241, #1270, #1274, #1275; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 911 | Stephon Castle pra under 28.5 | 29.0 | 0.5423 (Medium) | pass | model 58%, market 50% (against) | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 914 | Keldon Johnson pr over 14.5 | 9.0 | 0.5485 (Medium) | pass | model 68%, market 51% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 916 | Keldon Johnson pts over 9.5 | 3.0 | 0.5572 (Medium) | pass | model 65%, market 53% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 918 | De'Aaron Fox ast over 5.5 | 4.0 | 0.5416 (Medium) | pass | model 59%, market 55% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 920 | De'Aaron Fox reb over 3.5 | 2.0 | 0.5489 (Medium) | pass | model 51%, market 51% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 923 | Scoot Henderson pra over 16.5 | 4.0 | 0.5529 (Medium) | pass | model 55%, market 55% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 925 | Quentin Grimes pts over 6.5 | 2.0 | 0.5644 (Medium) | pass | model 66%, market 54% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 926 | Sidy Cissoko reb over 2.5 | 2.0 | 0.5607 (Medium) | pass | model 60%, market 50% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 927 | Robert Williams III reb over 6.0 | 5.0 | 0.5612 (Medium) | pass | model 56%, market 51% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 928 | Toumani Camara reb under 4.0 | 6.0 | 0.5844 (Medium) | pass | model 71%, market 55% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 931 | Naji Marshall ra over 7.0 | 6.0 | 0.5626 (Low) | pass | model 24% (against), market 65% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 932 | Onyeka Okongwu pa under 18.5 | 23.0 | 0.5167 (Low) | pass | model 62%, market 49% (against) | correlated | **untagged** | same game script as #850 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 933 | Evan Mobley pra under 30.5 | 32.0 | 0.5535 (Low) | pass | model 68%, market 49% (against) | correlated | **untagged** | same game script as #615 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 934 | Keyonte George ra under 10.0 | 15.0 | 0.5299 (Low) | pass | model 62%, market 51% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 936 | Nathan MacKinnon nhl_sog under 3.5 | 4.0 | 0.4823 (Low) | pass | model 59%, market 48% (against) | model bias | **untagged** | we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 937 | Bobby McMann nhl_sog over 2.5 | 2.0 | 0.5237 (Low) | pass | model 52%, market 55% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 940 | Philip Broberg nhl_sog over 1.5 | 1.0 | 0.5321 (Low) | pass | model 66% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 944 | Rasmus Dahlin nhl_toi over 24.5 | 23.27 | 0.5111 (Low) | pass | model 56% | correlated | **untagged** | same game script as #661 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 947 | Kirill Kaprizov nhl_toi over 21.5 | 19.47 | 0.529 (Low) | pass | model 64% | correlated | **untagged** | same game script as #659 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 948 | Quinn Hughes nhl_sog over 2.5 | 2.0 | 0.5186 (Low) | pass | model 60%, market 50% (against) | correlated | **untagged** | same game script as #659 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 949 | Jake Guentzel nhl_sog under 2.5 | 7.0 | 0.5067 (Low) | pass | model 53% | variance | **untagged** | root leg of a 2-leg script loss: #949, #1066; logged as a PASS: no money on it; reviewed for calibration |
| 950 | Alex Laferriere nhl_sog under 2.5 | 7.0 | 0.493 (Low) | pass | model 46% (against) | variance | **untagged** | we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 951 | Josh Allen completions under 20.5 | 21.0 | 0.5536 (Low) | pass | model 52%, market 57%, hist 57% | correlated | **untagged** | same game script as #827 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 954 | Jonah Coleman rush_yds under 55.5 | 57.0 | 0.5498 (Low) | pass | model 57%, market 49% (against), hist 100% | correlated | **untagged** | same game script as #704 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 955 | Brandin Cooks receptions under 1.5 | 2.0 | 0.5487 (Low) | pass | model 56%, market 50% (against), hist 100% | correlated | **untagged** | same game script as #730 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 956 | Bucky Irving rec_yds under 13.5 | 28.0 | 0.5338 (Low) | pass | model 54%, market 49% (against), hist 88% | correlated | **untagged** | same game script as #699 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 959 | Jahmyr Gibbs rush_rec_yds over 133.5 | 74.0 | 0.5257 (Low) | pass | model 50%, market 52%, hist 71% | correlated | **untagged** | same game script as #760 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 960 | Jadarian Price rec_yds under 9.5 | 54.0 | 0.5345 (Low) | pass | model 50%, market 53%, hist 100% | correlated | **untagged** | same game script as #706 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 961 | J.K. Dobbins rec_yds under 3.5 | 4.0 | 0.5264 (Low) | pass | model 53%, market 51%, hist 50% (against) | correlated | **untagged** | same game script as #704 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 964 | Dak Prescott pass_yds under 263.5 | 335.0 | 0.5173 (Low) | pass | model 52%, market 49% (against), hist 50% (against) | correlated | **untagged** | same game script as #746 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 967 | Jayson Tatum pra under 40.5 | 51.0 | 0.5789 (Medium) | pass | model 72%, market 51% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 968 | Neemias Queta pra over 17.5 | 8.0 | 0.5707 (Medium) | pass | model 49% (against), market 59% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 969 | Ryan Kalkbrenner pr over 12.5 | 9.0 | 0.6036 (Medium) | pass | model 54%, market 62% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 972 | Sion James reb over 3.5 | 3.0 | 0.5772 (Medium) | pass | model 56%, market 54% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 973 | Derrick White reb under 3.5 | 4.0 | 0.5419 (Medium) | pass | model 66%, market 51% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 976 | Trae Young pra under 32.5 | 35.0 | 0.5578 (Medium) | pass | model 65%, market 50% | correlated | **untagged** | same game script as #850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 978 | Bilal Coulibaly pra under 12.5 | 14.0 | 0.5402 (Medium) | pass | model 49% (against), market 52% | correlated | **untagged** | same game script as #850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 980 | Bub Carrington pra over 9.5 | 7.0 | 0.6202 (High) | pass | model 61%, market 62% | correlated | opportunity | same game script as #850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 984 | Nickeil Alexander-Walker ra over 6.5 | 4.0 | 0.5405 (Medium) | pass | model 62%, market 52% | correlated | **untagged** | same game script as #850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 986 | Nickeil Alexander-Walker reb over 3.0 | 2.0 | 0.5787 (Medium) | pass | model 72%, market 49% (against) | correlated | **untagged** | same game script as #850 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 987 | Donovan Mitchell pra under 35.0 | 38.0 | 0.5653 (Medium) | pass | model 70%, market 49% (against) | correlated | **untagged** | same game script as #615 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1000 | Ace Bailey pts over 12.5 | 12.0 | 0.575 (Medium) | pass | model 52%, market 59% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1001 | P.J. Washington ra over 8.5 | 7.0 | 0.5557 (Medium) | pass | model 53%, market 56% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1004 | Naji Marshall ast under 3.5 | 5.0 | 0.5788 (Medium) | pass | model 67%, market 56% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1005 | RJ Barrett pra under 37.5 | 39.0 | 0.6828 (High) | pass | model 69%, market 65% | correlated | role/lineup | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1006 | RJ Barrett pr under 32.5 | 34.0 | 0.6368 (High) | pass | model 67%, market 63% | correlated | role/lineup | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1007 | RJ Barrett pa under 30.5 | 32.0 | 0.5513 (Medium) | pass | model 69%, market 51% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1008 | RJ Barrett pts under 25.5 | 27.0 | 0.5458 (Medium) | pass | model 66%, market 52% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1010 | Kyle Kuzma pra under 17.5 | 20.0 | 0.5408 (Medium) | pass | model 53%, market 51% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1013 | Collin Murray-Boyles pts under 14.5 | 19.0 | 0.6049 (Low) | pass | model 48% (against), market 64% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1016 | Collin Murray-Boyles ra under 8.5 | 9.0 | 0.5758 (Medium) | pass | model 69%, market 55% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1018 | AJ Green pts under 6.5 | 12.0 | 0.5433 (Medium) | pass | model 51%, market 55% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1020 | Tyler Herro ast under 4.0 | 10.0 | 0.5666 (Medium) | pass | model 60%, market 56% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1022 | Keldon Johnson pra over 15.5 | 15.0 | 0.5573 (Medium) | pass | model 70%, market 52% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1024 | Darius Acuff Jr. ra under 9.5 | 11.0 | 0.5477 (Medium) | pass | model 56%, market 55% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1026 | Malik Monk ra under 6.5 | 7.0 | 0.5647 (Medium) | pass | model 68%, market 53% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1027 | Zach LaVine ra under 5.5 | 7.0 | 0.5525 (Medium) | pass | model 62%, market 54% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1028 | Luka Dončić pra under 50.5 | 63.0 | 0.5674 (Medium) | pass | model 68%, market 50% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1029 | Luka Dončić pr under 43.5 | 58.0 | 0.5445 (Medium) | pass | model 66%, market 51% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1032 | Damian Lillard pts under 21.5 | 22.0 | 0.5516 (Medium) | pass | model 59%, market 54% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1033 | Sandro Mamukelashvili pra over 13.5 | 11.0 | 0.5412 (Medium) | pass | model 66%, market 51% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1034 | Sandro Mamukelashvili pr over 12.5 | 10.0 | 0.545 (Medium) | pass | model 62%, market 53% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1036 | Collin Sexton pts over 8.5 | 0.0 | 0.5415 (Medium) | pass | model 62%, market 52% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1037 | Luka Dončić reb over 7.0 | 5.0 | 0.6203 (Low) | pass | model 48% (against), market 61% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1040 | Deni Avdija ra under 13.0 | 20.0 | 0.5989 (Medium) | lean | model 62%, market 59% | correlated | opportunity | same game script as #632 (variance); own read: variance |
| 1043 | Kevin Durant pra under 29.5 | 34.0 | 0.5598 (Medium) | pass | model 60%, market 52% | variance | **untagged** | root leg of a 13-leg script loss: #1043, #1044, #1045, #1047, #1048, #1049, #1051, #1053, #1056, #1058, #1201, #1230, #1231; logged as a PASS: no money on it; reviewed for calibration |
| 1044 | Jabari Smith Jr. pra under 24.5 | 26.0 | 0.5507 (Medium) | pass | model 57%, market 51% | correlated | **untagged** | same game script as #1043 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1045 | Amen Thompson pr under 21.5 | 24.0 | 0.5411 (Medium) | pass | model 60%, market 52% | correlated | **untagged** | same game script as #1043 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1047 | Jabari Smith Jr. ra under 8.5 | 11.0 | 0.5422 (Medium) | pass | model 60%, market 53% | correlated | **untagged** | same game script as #1043 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1048 | Kevin Durant ra under 8.5 | 13.0 | 0.597 (Medium) | pass | model 63%, market 55% | correlated | **untagged** | same game script as #1043 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1049 | Reed Sheppard pts over 8.5 | 6.0 | 0.5444 (Medium) | pass | model 67%, market 51% | correlated | **untagged** | same game script as #1043 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1051 | Fred VanVleet ra over 7.5 | 7.0 | 0.563 (Medium) | pass | model 61%, market 55% | correlated | **untagged** | same game script as #1043 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1053 | Amen Thompson reb under 6.5 | 7.0 | 0.5707 (Medium) | pass | model 62%, market 56% | correlated | **untagged** | same game script as #1043 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1056 | Marcus Smart pts over 5.5 | 5.0 | 0.5534 (Medium) | pass | model 66%, market 52% | correlated | **untagged** | same game script as #1043 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1058 | Oso Ighodaro reb under 5.5 | 6.0 | 0.5445 (Medium) | pass | model 64%, market 51% | correlated | variance | same game script as #1043 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1062 | Onyeka Okongwu pa under 19.5 | 23.0 | 0.5061 (Low) | pass | model 49% (against), market 51% | correlated | **untagged** | same game script as #850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1066 | Matt Boldy nhl_sog over 3.5 | 2.0 | 0.5531 (Low) | pass | model 46% (against), market 58% | correlated | **untagged** | same game script as #949 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1068 | Cooper Kupp rec_yds under 26.5 | 32.0 | 0.5266 (Low) | pass | model 52%, market 50% (against), hist 62% | correlated | **untagged** | same game script as #706 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1072 | Malik Nabers rec_yds over 71.5 | 43.0 | 0.514 (Low) | pass | model 50%, market 50% (against), hist 57% | correlated | **untagged** | same game script as #707 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1075 | Sebastian Aho nhl_sog over 2.5 | 1.0 | 0.503 (Low) | pass | model 59%, market 50% | variance | **untagged** | root leg of a 2-leg script loss: #1075, #1077; logged as a PASS: no money on it; reviewed for calibration |
| 1076 | Owen Power nhl_sog under 1.5 | 3.0 | 0.5168 (Low) | pass | model 58%, market 50% (against) | correlated | **untagged** | same game script as #661 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1077 | Connor Bedard nhl_sog over 2.5 | 1.0 | 0.4946 (Low) | pass | model 47% (against) | correlated | **untagged** | same game script as #1075 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1080 | Ryan Kalkbrenner pra over 13.5 | 9.0 | 0.5487 (Medium) | pass | model 59%, market 54% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1081 | Royce O'Neale pts under 6.5 | 7.0 | 0.5961 (Medium) | pass | model 56%, market 60% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1082 | Sion James ast over 2.5 | 0.0 | 0.5573 (Medium) | pass | model 68%, market 55% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1084 | Trae Young pa under 31.5 | 33.0 | 0.5545 (Medium) | pass | model 60%, market 54% | correlated | **untagged** | same game script as #850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1085 | Nickeil Alexander-Walker pa under 26.5 | 30.0 | 0.5666 (Medium) | pass | model 51%, market 58% | correlated | **untagged** | same game script as #850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1088 | Nickeil Alexander-Walker pts under 22.5 | 28.0 | 0.54 (Medium) | pass | model 50% (against), market 55% | correlated | **untagged** | same game script as #850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1092 | Onyeka Okongwu ra over 12.5 | 11.0 | 0.5463 (Medium) | pass | model 69%, market 51% | correlated | **untagged** | same game script as #850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1094 | Dyson Daniels ast under 6.0 | 12.0 | 0.5613 (Medium) | pass | model 50% (against), market 58% | correlated | **untagged** | same game script as #850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1096 | Donovan Mitchell pa under 29.5 | 31.0 | 0.5454 (Medium) | pass | model 68%, market 51% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1098 | Evan Mobley pr under 26.5 | 28.0 | 0.5529 (Medium) | pass | model 67%, market 52% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1099 | Evan Mobley pa under 21.5 | 26.0 | 0.5414 (Medium) | pass | model 65%, market 51% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1101 | VJ Edgecombe ra over 8.5 | 5.0 | 0.5624 (Medium) | pass | model 62%, market 55% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1102 | Kentavious Caldwell-Pope pra over 8.5 | 7.0 | 0.5518 (Medium) | pass | model 51%, market 56% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1103 | VJ Edgecombe reb over 5.5 | 3.0 | 0.5497 (Medium) | pass | model 59%, market 49% (against) | correlated | **untagged** | same game script as #615 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1104 | Donovan Mitchell ra under 10.0 | 15.0 | 0.5421 (Medium) | pass | model 62%, market 52% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1107 | Cam Spencer ra over 7.5 | 1.0 | 0.5423 (Medium) | pass | model 64%, market 52% | correlated | **untagged** | same game script as #635 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1108 | Bones Hyland pa over 11.5 | 4.0 | 0.5436 (Medium) | pass | model 62%, market 52% | correlated | **untagged** | same game script as #874 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1111 | Bones Hyland tpm over 1.5 | 1.0 | 0.5532 (Medium) | pass | model 59%, market 55% | correlated | **untagged** | same game script as #874 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1115 | Ace Bailey pr over 18.5 | 18.0 | 0.5431 (Medium) | pass | model 55%, market 54% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1118 | Daniel Gafford pa over 10.5 | 8.0 | 0.5522 (Medium) | pass | model 52%, market 56% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1119 | Daniel Gafford pts over 8.5 | 7.0 | 0.568 (Medium) | pass | model 52%, market 58% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1120 | Ace Bailey ra over 7.5 | 6.0 | 0.5477 (Medium) | pass | model 64%, market 52% | correlated | **untagged** | same game script as #621 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1123 | Collin Murray-Boyles pts under 13.5 | 19.0 | 0.5512 (Low) | pass | model 42% (against), market 58% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1124 | RJ Barrett ra under 11.5 | 12.0 | 0.5647 (Medium) | pass | model 64%, market 55% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1126 | Kel'el Ware tpm over 0.5 | 0.0 | 0.5465 (Medium) | pass | model 63%, market 53% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1132 | Austin Reaves pts under 22.5 | 25.0 | 0.5486 (Medium) | pass | model 59%, market 54% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1133 | Quentin Grimes pra over 12.5 | 2.0 | 0.542 (Medium) | pass | model 61%, market 52% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1134 | Walker Kessler ra under 11.5 | 14.0 | 0.5552 (Medium) | pass | model 60%, market 55% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1135 | Deandre Ayton reb under 6.5 | 11.0 | 0.516 (Low) | pass | model 52%, market 52% | correlated | **untagged** | same game script as #850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1136 | Tyrese Maxey pr over 29.5 | 20.0 | 0.4593 (Low) | pass | model 39% (against), market 48% (against) | correlated | **untagged** | same game script as #615 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 1138 | Jaylen Brown reb over 6.5 | 5.0 | 0.5364 (Low) | pass | model 51%, market 50% (against) | correlated | **untagged** | same game script as #615 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1153 | Ryan Kalkbrenner ra over 7.5 | 5.0 | 0.5504 (Medium) | pass | model 59%, market 54% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1154 | Ryan Kalkbrenner pa over 7.5 | 4.0 | 0.5447 (Medium) | pass | model 56%, market 54% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1155 | Sion James ra over 5.5 | 3.0 | 0.7 (Medium) | lean | model 73%, market 69% | correlated | opportunity | same game script as #839 (variance); own read: variance |
| 1159 | Deandre Ayton pr under 16.5 | 19.0 | 0.5755 (Medium) | pass | model 61%, market 57% | correlated | **untagged** | same game script as #850 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1162 | Evan Mobley pr under 27.5 | 28.0 | 0.5907 (Medium) | pass | model 70%, market 56% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1165 | Evan Mobley pa under 22.5 | 26.0 | 0.544 (Medium) | pass | model 60%, market 53% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1166 | Evan Mobley pts under 18.5 | 22.0 | 0.5658 (Medium) | pass | model 68%, market 54% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1169 | Kentavious Caldwell-Pope pa over 6.5 | 5.0 | 0.5436 (Medium) | pass | model 50% (against), market 56% | correlated | **untagged** | same game script as #615 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1176 | Jaylen Clark pra under 10.5 | 11.0 | 0.5482 (Medium) | pass | model 49% (against), market 53% | correlated | **untagged** | same game script as #874 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1180 | Collin Murray-Boyles pra under 24.5 | 28.0 | 0.6466 (Low) | pass | model 46% (against), market 66% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1181 | Jamal Shead pra under 23.5 | 29.0 | 0.5468 (Medium) | pass | model 58%, market 50% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1182 | Jamal Shead pa under 20.5 | 26.0 | 0.5969 (Medium) | pass | model 58%, market 60% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1183 | Kel'el Ware pra over 17.5 | 7.0 | 0.542 (Medium) | pass | model 57%, market 54% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1186 | Ja'Kobe Walter pts over 14.5 | 7.0 | 0.5636 (Medium) | pass | model 70%, market 53% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1187 | Kasparas Jakučionis pra over 10.5 | 5.0 | 0.5497 (Medium) | pass | model 64%, market 53% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1189 | Ryan Rollins ra over 7.5 | 2.0 | 0.5543 (Medium) | pass | model 49% (against), market 57% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1192 | Tyler Herro reb under 4.5 | 5.0 | 0.5454 (Medium) | pass | model 54%, market 55% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1193 | Kyle Kuzma reb over 4.5 | 4.0 | 0.5687 (Medium) | pass | model 50% (against), market 54% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1195 | Quentin Grimes pra over 11.5 | 2.0 | 0.5516 (Medium) | pass | model 67%, market 52% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1199 | Deandre Ayton pra under 17.5 | 22.0 | 0.5328 (Low) | pass | model 61%, market 48% (against) | correlated | **untagged** | same game script as #850 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1201 | Collin Gillespie reb under 2.5 | 3.0 | 0.5188 (Low) | pass | model 59% | correlated | **untagged** | same game script as #1043 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1202 | Hugo González pr under 6.5 | 9.0 | 0.5138 (Low) | pass | model 57% | correlated | **untagged** | same game script as #839 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1212 | Ajay Mitchell pa under 24.5 | 40.0 | 0.5518 (Medium) | pass | model 66%, market 52% | correlated | **untagged** | same game script as #635 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1216 | Jeremiah Fears pra under 21.5 | 34.0 | 0.5425 (Medium) | pass | model 56%, market 51% | correlated | **untagged** | same game script as #874 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1219 | Ja'Kobe Walter pr over 19.5 | 13.0 | 0.5549 (Medium) | pass | model 70%, market 52% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1221 | Ja'Kobe Walter pa over 17.5 | 9.0 | 0.5628 (Medium) | pass | model 73%, market 52% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1225 | Kasparas Jakučionis pts over 5.5 | 3.0 | 0.5403 (Medium) | pass | model 57%, market 53% | correlated | **untagged** | same game script as #618 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1228 | Luka Dončić pts under 35.5 | 53.0 | 0.5432 (Medium) | pass | model 65%, market 52% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1229 | Quentin Grimes pr over 9.5 | 2.0 | 0.5443 (Medium) | pass | model 62%, market 52% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1230 | Jalen Green pra under 22.5 | 25.0 | 0.5458 (Medium) | pass | model 59%, market 50% | correlated | **untagged** | same game script as #1043 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1231 | Oso Ighodaro ra under 8.5 | 9.0 | 0.5468 (Medium) | pass | model 56%, market 55% | correlated | **untagged** | same game script as #1043 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1235 | Cam Spencer pts over 7.5 | 7.0 | 0.5369 (Low) | pass | model 60%, market 52% | correlated | **untagged** | same game script as #635 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1237 | Stephon Castle pa under 23.5 | 26.0 | 0.5658 (Medium) | pass | model 61%, market 55% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1238 | Malik Monk pa under 16.5 | 19.0 | 0.5494 (Medium) | pass | model 58%, market 54% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1239 | Precious Achiuwa pra over 16.0 | 13.0 | 0.5706 (Medium) | pass | model 56%, market 57% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1240 | Precious Achiuwa pr over 14.5 | 13.0 | 0.5718 (Medium) | pass | model 55%, market 58% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1241 | Domantas Sabonis reb over 12.5 | 12.0 | 0.5498 (Medium) | pass | model 58%, market 50% (against) | correlated | **untagged** | same game script as #910 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1244 | Walker Kessler pr under 23.5 | 28.0 | 0.5717 (Medium) | pass | model 58%, market 57% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1246 | Collin Sexton pa over 10.5 | 1.0 | 0.5649 (Medium) | pass | model 65%, market 54% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1247 | Quentin Grimes reb over 2.5 | 0.0 | 0.544 (Medium) | pass | model 51%, market 50% | correlated | **untagged** | same game script as #632 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1257 | Ivica Zubac pra under 19.5 | 27.0 | 0.6149 (Low) | pass | model 90%, market 48% (against) | model bias | **untagged** | root leg of a 6-leg script loss: #1257, #1261, #1262, #1265, #1268, #1269; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1261 | Andrew Nembhard ast under 7.5 | 8.0 | 0.5614 (Medium) | pass | model 68%, market 53% | correlated | **untagged** | same game script as #1257 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1262 | Jamal Murray ast under 6.5 | 8.0 | 0.5873 (Medium) | pass | model 70%, market 56% | correlated | **untagged** | same game script as #1257 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1265 | Jamal Murray reb under 4.5 | 6.0 | 0.556 (Medium) | pass | model 52%, market 57% | correlated | **untagged** | same game script as #1257 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 1268 | Pascal Siakam tpm under 1.5 | 2.0 | 0.5501 (Medium) | pass | model 63%, market 53% | correlated | **untagged** | same game script as #1257 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1269 | Obi Toppin pts over 10.5 | 10.0 | 0.4549 (Low) | pass | model 29% (against) | correlated | **untagged** | same game script as #1257 (model bias); own read: variance; we priced this side at 45%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1270 | Zach LaVine pra over 25.5 | 21.0 | 0.4914 (Low) | pass | model 53%, market 48% (against) | correlated | **untagged** | same game script as #910 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 1274 | Darius Acuff Jr. pra over 33.5 | 33.0 | 0.5304 (Low) | pass | model 57%, market 52% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 1275 | Domantas Sabonis ra over 18.5 | 17.0 | 0.5176 (Low) | pass | model 57%, market 50% | correlated | **untagged** | same game script as #910 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #618: Root of the 31-leg Toronto script: priced at 21 min in the morning; three starters were ruled out and Murray-Boyles played 34. Alijah Martin went from ~8 min a game to 31 (27 points): a coach's role call no box score showed. Morning prices on a team with late scratches are stale: re-price at the lineup lock, and treat the replacement's volume as unknown until starters are announced.
- #699: 3 targets, 3 catches (60 yds) in a 27-24 one-score game: his normal role, one catch over
- #980: Bench over (projected 20.8 min) played 15 in a high-scoring game: the L28 bench-over minutes risk; no minutes gap was flagged because his last-5 average sat near 21.
- #1005: Priced at 31.9 min when only Kawhi was out; Barnes and Quickley were ruled out later and Barrett played 37 min on 21 FGA (27/7/5). With 3+ starters out the sim holds per-minute usage fixed while real usage concentrates on the remaining starters: re-price after late scratches and don't trust unders on the starters left standing.
- #1006: Same game and cause as #1005: usage concentration on RJ Barrett with three Toronto starters out.
- #1040: Under on a starter in a close game: projected 34 min, played 39 (124-118), and filled it (9 reb, 11 ast). The L28 starter-under risk in close games.
- #1058: 23 min vs 22 projected; 6 vs 5.5, missed by the minimum
- #1155: Projected 30 min vs 24 in his last 5 (the L28 minutes gap, flagged) and the game was a 39-point blowout: 21 min. The back-check had already withdrawn it (second book), so it was never published.

Detail from the feeds:
- #653 Matvei Gridin: error=HTTPError
- #659 Kiefer Sherwood: error=HTTPError
- #661 Olen Zellweger: error=HTTPError
- #665 Adam Fantilli: error=HTTPError
- #667 Zach Whitecloud: error=HTTPError
- #668 Mikael Granlund: error=HTTPError
- #670 Jack Quinn: error=HTTPError
- #672 Joel Eriksson Ek: error=HTTPError
- #673 Beck Malenstyn: error=HTTPError
- #676 Maxim Shabanov: error=HTTPError
- #679 Macklin Celebrini: error=HTTPError
- #683 Yakov Trenin: error=HTTPError
- #684 Will Smith: error=HTTPError
- #685 Jason Zucker: error=HTTPError
- #687 Olli Maatta: error=HTTPError
- #688 Adam Gaudette: error=HTTPError
- #689 Sean Monahan: error=HTTPError
- #690 Kent Johnson: error=HTTPError
- #691 Morgan Frost: error=HTTPError
- #692 Mason Marchment: error=HTTPError
- #693 Valeri Nichushkin: error=HTTPError
- #936 Nathan MacKinnon: error=HTTPError
- #937 Bobby McMann: error=HTTPError
- #940 Philip Broberg: error=HTTPError
- #944 Rasmus Dahlin: error=HTTPError
- #947 Kirill Kaprizov: error=HTTPError
- #948 Quinn Hughes: error=HTTPError
- #949 Jake Guentzel: error=HTTPError
- #950 Alex Laferriere: error=HTTPError
- #1066 Matt Boldy: error=HTTPError
- #1075 Sebastian Aho: error=HTTPError
- #1076 Owen Power: error=HTTPError
- #1077 Connor Bedard: error=HTTPError

## 2026-11-05: 37 losses from 13 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 519 | Jase Richardson pr under 11.5 | 12.0 | 0.494 (Low) | pass | model 47% (against) | variance | **untagged** | root leg of a 7-leg script loss: #519, #577, #580, #584, #601, #602, #606; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 521 | Yaxel Lendeborg pra under 30.5 | 31.0 | 0.5225 (Low) | pass | model 63%, market 50% (against) | model bias | **untagged** | root leg of a 10-leg script loss: #521, #522, #592, #595, #596, #597, #598, #599, #600, #611; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 522 | Brandin Podziemski pa over 19.5 | 12.0 | 0.511 (Low) | pass | model 56% | correlated | **untagged** | same game script as #521 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 526 | Malik Willis pass_td over 1.0 | 0.0 | 0.6574 (Low) | pass | model 55%, market 76%, hist 40% (against) | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 528 | Drew Lock rush_yds under 5.5 | 16.0 | 0.6547 (Low) | pass | model 58%, market 72%, hist 50% (against) | variance | **untagged** | root leg of a 3-leg script loss: #528, #531, #569; logged as a PASS: no money on it; reviewed for calibration |
| 531 | Jadarian Price rush_rec_yds under 62.5 | 78.0 | 0.5561 (Low) | pass | model 58%, market 49% (against), hist 100% | correlated | **untagged** | same game script as #528 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 532 | Dak Prescott rush_yds over 5.5 | 1.0 | 0.5344 (Low) | pass | model 52%, market 50% (against), hist 88% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration |
| 533 | Ashton Jeanty rec_yds over 33.5 | -5.0 | 0.5323 (Low) | pass | model 49% (against), market 52%, hist 88% | variance | **untagged** | root leg of a 2-leg script loss: #533, #570; logged as a PASS: no money on it; reviewed for calibration |
| 534 | Bucky Irving receptions under 2.5 | 4.0 | 0.5675 (Low) | pass | model 61%, market 50% (against), hist 75% | variance | **untagged** | root leg of a 2-leg script loss: #534, #571; logged as a PASS: no money on it; reviewed for calibration |
| 535 | Geno Smith completions over 19.5 | 18.0 | 0.5622 (Low) | pass | model 53%, market 57%, hist 62% | variance | **untagged** | root leg of a 2-leg script loss: #535, #566; logged as a PASS: no money on it; reviewed for calibration |
| 543 | Dawson Knox receptions under 1.5 | 4.0 | 0.5743 (Low) | pass | model 56%, hist 71% | variance | **untagged** | root leg of a 3-leg script loss: #543, #544, #548; logged as a PASS: no money on it; reviewed for calibration |
| 544 | Jordan Mason receptions under 0.5 | 2.0 | 0.5502 (Low) | pass | model 54%, market 52%, hist 100% | correlated | **untagged** | same game script as #543 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 546 | Zay Flowers rec_yds over 47.5 | 6.0 | 0.5331 (Low) | pass | model 52%, market 50% (against), hist 86% | variance | **untagged** | root leg of a 3-leg script loss: #546, #565, #575; logged as a PASS: no money on it; reviewed for calibration |
| 548 | Dawson Knox rec_yds under 12.5 | 37.0 | 0.5653 (Low) | pass | model 54%, hist 86% | correlated | **untagged** | same game script as #543 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 555 | Mitch Marner nhl_assists over 0.5 | 0.0 | 0.4978 (Low) | pass | model 48% (against), market 50% | variance | **untagged** | we priced this side at 50%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 562 | Vincent Trocheck nhl_sog over 1.5 | 1.0 | 0.5364 (Low) | pass | model 56%, market 53% | variance | **untagged** | logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 565 | Joe Fagnano pass_td over 0.5 | 0.0 | 0.5384 (Low) | pass | model 57%, market 50% (against), hist 0% (against) | correlated | **untagged** | same game script as #546 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 566 | Geno Smith rush_yds under 6.5 | 8.0 | 0.5428 (Low) | pass | model 57%, market 50% (against), hist 50% (against) | correlated | **untagged** | same game script as #535 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 569 | Jadarian Price rush_rec_yds under 63.5 | 78.0 | 0.5619 (Low) | pass | model 59%, market 50% (against), hist 100% | correlated | **untagged** | same game script as #528 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 570 | Ashton Jeanty rec_yds over 35.5 | -5.0 | 0.5193 (Low) | pass | model 49% (against), market 50% (against), hist 88% | correlated | **untagged** | same game script as #533 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 571 | Bucky Irving rec_yds under 14.5 | 28.0 | 0.5412 (Low) | pass | model 54%, market 50% (against), hist 88% | correlated | **untagged** | same game script as #534 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 575 | Zay Flowers rec_yds over 48.5 | 6.0 | 0.5325 (Low) | pass | model 52%, market 50% (against), hist 86% | correlated | **untagged** | same game script as #546 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 576 | Rachaad White rush_rec_yds under 62.5 | 69.0 | 0.5712 (Low) | pass | model 62%, market 49% (against), hist 83% | model bias | **untagged** | logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 577 | Jalen Green pra over 22.5 | 9.0 | 0.5651 (Medium) | pass | model 62%, market 55% | correlated | **untagged** | same game script as #519 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 580 | Jalen Green pr over 19.5 | 6.0 | 0.5161 (Low) | pass | model 58% | correlated | **untagged** | same game script as #519 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 584 | Collin Gillespie ast over 3.5 | 2.0 | 0.566 (Medium) | lean | model 74%, market 52% | correlated | **untagged** | same game script as #519 (variance); own read: variance |
| 592 | Draymond Green pa under 12.5 | 13.0 | 0.5366 (Low) | pass | model 59%, market 52% | correlated | **untagged** | same game script as #521 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 595 | Stephen Curry pra over 35.5 | 34.0 | 0.5178 (Low) | pass | model 49% (against), market 52% | correlated | **untagged** | same game script as #521 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 596 | Stephen Curry ast over 4.5 | 4.0 | 0.5121 (Low) | pass | model 40% (against), market 54% | correlated | **untagged** | same game script as #521 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 597 | Stephen Curry reb over 3.5 | 1.0 | 0.5106 (Low) | pass | model 50%, market 51% | correlated | **untagged** | same game script as #521 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 598 | Stephen Curry pa under 32.5 | 33.0 | 0.5069 (Low) | pass | model 53%, market 50% (against) | correlated | **untagged** | same game script as #521 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 599 | Stephen Curry pr over 31.0 | 30.0 | 0.5063 (Low) | pass | model 49% (against), market 51% | correlated | **untagged** | same game script as #521 (model bias); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 600 | Stephen Curry pts under 27.5 | 29.0 | 0.501 (Low) | pass | model 51%, market 50% (against) | correlated | **untagged** | same game script as #521 (model bias); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 601 | Devin Booker pts under 25.5 | 30.0 | 0.5179 (Low) | pass | model 50% (against), market 52% | correlated | **untagged** | same game script as #519 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 602 | Jalen Green pra over 23.0 | 9.0 | 0.5402 (Medium) | pass | model 61%, market 52% | correlated | **untagged** | same game script as #519 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 606 | Oso Ighodaro ast over 2.5 | 1.0 | 0.5729 (Low) | pass | model 74%, market 52% | correlated | **untagged** | same game script as #519 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 611 | Draymond Green pa under 11.5 | 13.0 | 0.4813 (Low) | pass | model 52%, market 47% (against) | correlated | **untagged** | same game script as #521 (model bias); own read: model bias; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |

Detail from the feeds:
- #555 Mitch Marner: error=HTTPError
- #562 Vincent Trocheck: error=HTTPError

## 2026-11-04: 163 losses from 14 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 206 | Nickeil Alexander-Walker pr under 25.5 | 30.0 | 0.5975 (Medium) | pass | model 68%, market 51%, hist 50% (against) | variance | model bias | root leg of a 8-leg script loss: #206, #207, #324, #325, #422, #461, #466, #499; logged as a PASS: no money on it; reviewed for calibration |
| 207 | Luguentz Dort pra over 13.5 | 12.0 | 0.5995 (Medium) | pass | model 60%, hist 62% | correlated | variance | same game script as #206 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 208 | Joel Embiid pr under 27.5 | 41.0 | 0.593 (Medium) | pass | model 65%, market 53%, hist 50% (against) | variance | model bias | root leg of a 18-leg script loss: #208, #209, #212, #213, #214, #215, #216, #322, #328, #329, #330, #331, #334, #421, #423, #460, #507, #516; logged as a PASS: no money on it; reviewed for calibration |
| 209 | Joel Embiid pts under 19.5 | 26.0 | 0.5995 (Medium) | pass | model 65%, market 55%, hist 50% (against) | correlated | model bias | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 212 | Daniss Jenkins pa over 13.5 | 9.0 | 0.6195 (Medium) | pass | model 69%, market 55%, hist 43% (against) | correlated | model bias | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 213 | Anfernee Simons pra over 12.5 | 1.0 | 0.7047 (Medium) | pass | model 74%, hist 50% (against) | correlated | role/lineup | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 214 | Anfernee Simons pr over 10.5 | 1.0 | 0.6824 (Medium) | pass | model 71%, hist 50% (against) | correlated | role/lineup | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 215 | Anfernee Simons pts over 8.5 | 0.0 | 0.6047 (Medium) | pass | model 69%, market 51%, hist 50% (against) | correlated | role/lineup | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 216 | Daniss Jenkins reb over 2.5 | 1.0 | 0.6059 (Medium) | pass | model 68%, market 52%, hist 57% | correlated | model bias | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 218 | Paul George pr under 25.5 | 28.0 | 0.4048 (Low) | pass | model 36% (against), hist 67% | variance | model bias | root leg of a 29-leg script loss: #218, #219, #220, #221, #222, #223, #224, #225, #229, #230, #233, #336, #337, #338, #341, #343, #425, #426, #427, #428, #430, #431, #432, #467, #468, #469, #470, #500, #501; we priced this side at 40%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 219 | Tyler Herro pa under 25.5 | 28.0 | 0.6254 (Medium) | pass | model 64%, hist 57% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 220 | Derrick White pra under 23.5 | 35.0 | 0.4642 (Low) | pass | model 44% (against), market 44% (against), hist 71% | correlated | model bias | same game script as #218 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 221 | Paul George pts under 20.5 | 25.0 | 0.4727 (Low) | pass | model 40% (against), market 49% (against), hist 83% | correlated | model bias | same game script as #218 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 222 | Derrick White pa under 19.5 | 31.0 | 0.459 (Low) | pass | model 42% (against), hist 71% | correlated | model bias | same game script as #218 (variance); own read: variance; we priced this side at 46%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 223 | Derrick White pr under 19.5 | 28.0 | 0.6091 (Medium) | pass | model 60%, hist 86% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 224 | Kyle Kuzma pra over 16.5 | 15.0 | 0.5552 (Low) | pass | model 60%, market 49% (against), hist 57% | correlated | variance | same game script as #218 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 225 | Derrick White pts under 16.5 | 24.0 | 0.5905 (Medium) | lean | model 63%, market 52%, hist 86% | correlated | model bias | same game script as #218 (variance); own read: variance |
| 229 | Kel'el Ware pts over 9.5 | 2.0 | 0.6015 (Medium) | pass | model 68%, market 51%, hist 57% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 230 | Kel'el Ware reb over 7.5 | 5.0 | 0.5959 (Low) | pass | model 68%, market 49% (against), hist 71% | correlated | model bias | same game script as #218 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 233 | AJ Green pts over 6.5 | 5.0 | 0.5353 (Low) | pass | model 58%, market 47% (against), hist 57% | correlated | variance | same game script as #218 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 236 | Dennis Schröder pa over 11.5 | 9.0 | 0.6578 (Medium) | pass | model 78%, market 51%, hist 62% | variance | model bias | root leg of a 10-leg script loss: #236, #238, #345, #346, #347, #471, #472, #473, #479, #502; logged as a PASS: no money on it; reviewed for calibration |
| 238 | Noah Clowney pr over 9.5 | 8.0 | 0.6092 (Medium) | pass | model 68%, market 52%, hist 57% | correlated | model bias | same game script as #236 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 246 | Jarrett Allen pr over 20.5 | 1.0 | 0.5971 (Medium) | pass | model 68%, market 50% (against), hist 57% | variance | role/lineup | root leg of a 10-leg script loss: #246, #356, #358, #359, #360, #361, #363, #436, #481, #482; logged as a PASS: no money on it; reviewed for calibration |
| 249 | Lauri Markkanen pr under 28.5 | 31.0 | 0.6157 (Medium) | pass | model 70%, market 51%, hist 67% | variance | model bias | root leg of a 16-leg script loss: #249, #250, #253, #254, #257, #259, #364, #366, #368, #370, #372, #379, #441, #483, #486, #511; logged as a PASS: no money on it; reviewed for calibration |
| 250 | Lauri Markkanen pa under 23.5 | 25.0 | 0.6323 (Medium) | pass | model 64%, hist 67% | correlated | model bias | same game script as #249 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 253 | Karlo Matković pra over 14.5 | 11.0 | 0.7699 (Medium) | pass | model 81%, hist 50% (against) | correlated | variance | same game script as #249 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 254 | Isaiah Collier pra over 13.5 | 1.0 | 0.8016 (Medium) | lean | model 84%, hist 57% | correlated | role/lineup | same game script as #249 (variance); own read: variance |
| 257 | Ace Bailey ra over 7.5 | 6.0 | 0.6789 (Medium) | pass | model 68%, hist 86% | correlated | variance | same game script as #249 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 259 | Isaiah Collier ast over 4.5 | 0.0 | 0.715 (Medium) | pass | model 74%, hist 57% | correlated | role/lineup | same game script as #249 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 261 | Cedric Coward pr under 20.5 | 32.0 | 0.5679 (Low) | pass | model 62%, market 50%, hist 50% (against) | variance | model bias | root leg of a 4-leg script loss: #261, #264, #270, #375; logged as a PASS: no money on it; reviewed for calibration |
| 264 | Cedric Coward pts under 13.5 | 23.0 | 0.5816 (Medium) | pass | model 63%, market 52%, hist 50% (against) | correlated | model bias | same game script as #261 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 270 | Cam Spencer pts over 7.5 | 7.0 | 0.5875 (Medium) | pass | model 64%, market 51%, hist 86% | correlated | variance | same game script as #261 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 279 | Joan Beringer pr over 12.5 | 11.0 | 0.7491 (Medium) | pass | model 79%, hist 50% (against) | variance | role/lineup | root leg of a 12-leg script loss: #279, #282, #283, #381, #382, #385, #387, #388, #446, #448, #449, #504; logged as a PASS: no money on it; reviewed for calibration |
| 282 | Amen Thompson reb under 6.5 | 8.0 | 0.599 (Medium) | pass | model 66%, market 52%, hist 62% | correlated | model bias | same game script as #279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 283 | Joan Beringer pts over 6.5 | 4.0 | 0.7212 (Medium) | pass | model 75%, hist 50% (against) | correlated | role/lineup | same game script as #279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 286 | Collin Gillespie pa over 12.5 | 4.0 | 0.6097 (Low) | pass | model 70%, market 52%, hist 40% (against) | variance | variance | root leg of a 8-leg script loss: #286, #287, #295, #323, #391, #394, #450, #452; logged as a PASS: no money on it; reviewed for calibration |
| 287 | Donovan Clingan ast over 1.5 | 1.0 | 0.5787 (Low) | pass | model 64%, market 51%, hist 50% (against) | correlated | variance | same game script as #286 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 288 | Nikola Jokić pr under 36.5 | 42.0 | 0.635 (Medium) | pass | model 73%, market 51%, hist 83% | variance | variance | root leg of a 9-leg script loss: #288, #289, #291, #296, #297, #395, #398, #402, #506; logged as a PASS: no money on it; reviewed for calibration |
| 289 | Nikola Jokić pa under 34.5 | 43.0 | 0.6233 (Low) | pass | model 73%, market 49% (against), hist 83% | correlated | variance | same game script as #288 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 291 | Ja'Kobe Walter pra over 16.5 | 11.0 | 0.6605 (Medium) | pass | model 67%, hist 71% | correlated | variance | same game script as #288 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 295 | Damian Lillard pts under 21.5 | 25.0 | 0.5835 (Medium) | pass | model 64%, market 51%, hist 67% | correlated | model bias | same game script as #286 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 296 | Nikola Jokić pra under 46.5 | 53.0 | 0.6593 (Medium) | pass | model 78%, market 50%, hist 83% | correlated | variance | same game script as #288 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 297 | Nikola Jokić pts under 25.5 | 32.0 | 0.6137 (Medium) | pass | model 70%, market 51%, hist 67% | correlated | variance | same game script as #288 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 298 | Daniel Gafford pra over 17.5 | 7.0 | 0.684 (Medium) | pass | model 70%, hist 71% | variance | model bias | root leg of a 16-leg script loss: #298, #299, #300, #301, #302, #303, #304, #306, #403, #404, #405, #406, #407, #455, #462, #493; logged as a PASS: no money on it; reviewed for calibration |
| 299 | Keldon Johnson pra over 15.5 | 11.0 | 0.7716 (Medium) | lean | model 81%, hist 57% | correlated | model bias | same game script as #298 (variance); own read: variance |
| 300 | Zaccharie Risacher pra over 12.5 | 5.0 | 0.6478 (Medium) | pass | model 76%, market 50%, hist 71% | correlated | model bias | same game script as #298 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 301 | Keldon Johnson pr over 12.5 | 9.0 | 0.7073 (Medium) | pass | model 84%, market 52%, hist 86% | correlated | model bias | same game script as #298 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 302 | Keldon Johnson pts over 8.5 | 4.0 | 0.651 (Medium) | pass | model 77%, market 52%, hist 57% | correlated | model bias | same game script as #298 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 303 | Daniel Gafford ra over 8.5 | 5.0 | 0.6743 (Medium) | pass | model 70%, hist 57% | correlated | model bias | same game script as #298 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 304 | Zaccharie Risacher pts over 7.5 | 2.0 | 0.5841 (Medium) | pass | model 65%, market 50%, hist 57% | correlated | model bias | same game script as #298 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 306 | Zaccharie Risacher reb over 3.5 | 1.0 | 0.7203 (Medium) | pass | model 73%, hist 100% | correlated | model bias | same game script as #298 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 309 | Matisse Thybulle pts over 6.5 | 3.0 | 0.6015 (Medium) | pass | model 67%, market 53%, hist 50% (against) | variance | variance | root leg of a 6-leg script loss: #309, #310, #410, #412, #413, #513; logged as a PASS: no money on it; reviewed for calibration |
| 310 | Quentin Grimes ra over 5.5 | 2.0 | 0.6273 (Medium) | pass | model 64%, hist 50% (against) | correlated | variance | same game script as #309 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 311 | Rui Hachimura pra under 22.5 | 37.0 | 0.595 (Medium) | pass | model 60%, hist 60% | variance | model bias | root leg of a 13-leg script loss: #311, #312, #314, #316, #317, #320, #419, #458, #495, #496, #497, #514, #515; logged as a PASS: no money on it; reviewed for calibration |
| 312 | Keaton Wagler pra over 19.5 | 14.0 | 0.6186 (Medium) | pass | model 63%, hist 57% | correlated | model bias | same game script as #311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 314 | Bobby Portis Jr. pr over 14.5 | 14.0 | 0.6853 (Medium) | pass | model 71%, hist 57% | correlated | model bias | same game script as #311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 316 | Isaiah Jackson pts over 8.5 | 2.0 | 0.574 (Low) | pass | model 63%, market 50% (against), hist 57% | correlated | role/lineup | same game script as #311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 317 | Bobby Portis Jr. pts over 8.5 | 4.0 | 0.6276 (Medium) | pass | model 68%, market 57%, hist 57% | correlated | model bias | same game script as #311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 320 | Keaton Wagler ast over 3.5 | 1.0 | 0.5225 (Low) | pass | model 59%, market 43% (against), hist 57% | correlated | model bias | same game script as #311 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 322 | Tyrese Maxey pa over 27.5 | 26.0 | 0.5008 (Low) | pass | model 41% (against), market 53%, hist 100% | correlated | variance | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 323 | Toumani Camara tpm over 2.5 | 1.0 | 0.5399 (Low) | pass | model 54%, market 49% (against), hist 100% | correlated | variance | same game script as #286 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 324 | Anthony Davis pa under 26.5 | 29.0 | 0.5825 (Medium) | pass | model 63%, market 52%, hist 57% | correlated | variance | same game script as #206 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 325 | Nickeil Alexander-Walker pts under 21.5 | 26.0 | 0.5924 (Medium) | pass | model 67%, market 50%, hist 50% (against) | correlated | model bias | same game script as #206 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 328 | Cade Cunningham ra under 14.0 | 18.0 | 0.7301 (Medium) | pass | model 75%, hist 71% | correlated | model bias | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 329 | Daniss Jenkins pr over 12.5 | 6.0 | 0.6122 (Medium) | pass | model 62%, hist 57% | correlated | model bias | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 330 | Anfernee Simons pra over 11.5 | 1.0 | 0.739 (Medium) | pass | model 77%, hist 50% (against) | correlated | role/lineup | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 331 | Kevin Huerter pra over 11.5 | 9.0 | 0.7356 (Medium) | pass | model 77%, hist 57% | correlated | variance | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 334 | John Collins ra over 7.0 | 1.0 | 0.5833 (Medium) | pass | model 58%, hist 57% | correlated | variance | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 336 | Derrick White pts under 17.5 | 24.0 | 0.619 (Medium) | pass | model 68%, market 52%, hist 100% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 337 | Kel'el Ware pra over 16.5 | 8.0 | 0.7835 (Low) | pass | model 83%, hist 43% (against) | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 338 | Baylor Scheierman pr under 13.5 | 20.0 | 0.6002 (Medium) | pass | model 59%, hist 86% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 341 | Kel'el Ware ra over 8.5 | 6.0 | 0.5843 (Medium) | pass | model 59%, hist 57% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 343 | Jaime Jaquez Jr. reb over 5.0 | 2.0 | 0.5854 (Medium) | pass | model 59%, market 55%, hist 86% | correlated | variance | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 345 | Moussa Diabaté ra over 10.5 | 8.0 | 0.5846 (Medium) | pass | model 57%, hist 75% | correlated | variance | same game script as #236 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 346 | Noah Clowney pr over 10.0 | 8.0 | 0.6355 (Medium) | pass | model 65%, hist 57% | correlated | model bias | same game script as #236 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 347 | Dennis Schröder pts over 7.5 | 5.0 | 0.6221 (Medium) | pass | model 72%, market 50%, hist 62% | correlated | model bias | same game script as #236 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 349 | Karl-Anthony Towns ra over 16.5 | 13.0 | 0.6361 (Medium) | pass | model 65%, hist 57% | variance | role/lineup | root leg of a 4-leg script loss: #349, #434, #435, #476; logged as a PASS: no money on it; reviewed for calibration |
| 356 | Shai Gilgeous-Alexander pa under 38.5 | 50.0 | 0.5591 (Low) | pass | model 55%, hist 71% | correlated | model bias | same game script as #246 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 358 | Donovan Mitchell ra over 10.0 | 9.0 | 0.5854 (Medium) | pass | model 59%, hist 57% | correlated | variance | same game script as #246 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 359 | Shai Gilgeous-Alexander ra under 10.0 | 12.0 | 0.6625 (Medium) | lean | model 68%, hist 67% | correlated | model bias | same game script as #246 (variance); own read: variance |
| 360 | Jarrett Allen reb over 8.0 | 1.0 | 0.5989 (Medium) | pass | model 68%, market 50%, hist 60% | correlated | role/lineup | same game script as #246 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 361 | Jared McCain ra over 5.0 | 1.0 | 0.6792 (Medium) | pass | model 70%, hist 57% | correlated | variance | same game script as #246 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 363 | Jared McCain reb over 3.0 | 1.0 | 0.6172 (Medium) | pass | model 72%, market 51%, hist 50% (against) | correlated | variance | same game script as #246 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 364 | Lauri Markkanen pr under 27.5 | 31.0 | 0.5813 (Low) | pass | model 66%, market 48% (against), hist 67% | correlated | model bias | same game script as #249 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 366 | Karlo Matković pra over 15.5 | 11.0 | 0.7414 (Medium) | pass | model 78%, hist 50% (against) | correlated | variance | same game script as #249 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 368 | Brice Sensabaugh pts over 7.5 | 6.0 | 0.6803 (Medium) | pass | model 70%, hist 57% | correlated | model bias | same game script as #249 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 370 | Isaiah Collier pts over 6.5 | 0.0 | 0.7172 (Medium) | pass | model 73%, hist 86% | correlated | role/lineup | same game script as #249 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 372 | Brice Sensabaugh reb over 2.5 | 2.0 | 0.5868 (Medium) | pass | model 59%, hist 57% | correlated | model bias | same game script as #249 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 375 | Jerami Grant pra over 14.5 | 14.0 | 0.5857 (Medium) | pass | model 59%, hist 57% | correlated | variance | same game script as #261 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 379 | Keyonte George ast under 6.0 | 9.0 | 0.5708 (Low) | pass | model 64%, market 48% (against), hist 67% | correlated | model bias | same game script as #249 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 381 | Marcus Smart pra over 11.5 | 6.0 | 0.6078 (Medium) | pass | model 68%, market 51%, hist 80% | correlated | model bias | same game script as #279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 382 | Joan Beringer pra over 11.5 | 11.0 | 0.8435 (Medium) | lean | model 88%, hist 62% | correlated | opportunity | same game script as #279 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 385 | Marcus Smart ra over 4.5 | 2.0 | 0.6523 (Medium) | pass | model 67%, hist 60% | correlated | model bias | same game script as #279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 387 | Fred VanVleet tpm under 2.5 | 4.0 | 0.6039 (Medium) | pass | model 66%, market 55%, hist 50% (against) | correlated | model bias | same game script as #279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 388 | Alperen Şengün reb under 9.0 | 12.0 | 0.5776 (Low) | pass | model 63%, market 52%, hist 50% (against) | correlated | model bias | same game script as #279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 391 | Khaman Maluach pra over 14.5 | 14.0 | 0.6081 (Medium) | pass | model 62%, hist 60% | correlated | model bias | same game script as #286 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 394 | Jalen Green ra over 6.0 | 4.0 | 0.6689 (Low) | pass | model 70%, hist 40% (against) | correlated | variance | same game script as #286 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 395 | Nikola Jokić pr under 37.5 | 42.0 | 0.6618 (Medium) | pass | model 76%, market 54%, hist 83% | correlated | variance | same game script as #288 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 398 | Jamal Murray ast under 6.0 | 7.0 | 0.6123 (Medium) | pass | model 68%, market 53%, hist 67% | correlated | variance | same game script as #288 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 402 | Trevon Brazile tpm over 0.5 | 0.0 | 0.6695 (Medium) | pass | model 68%, hist 67% | correlated | variance | same game script as #288 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 403 | Kyrie Irving pts under 20.5 | 29.0 | 0.5857 (Medium) | pass | model 62%, market 54%, hist 60% | correlated | model bias | same game script as #298 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 404 | Stephon Castle pts under 16.5 | 17.0 | 0.587 (Medium) | pass | model 62%, market 53%, hist 71% | correlated | model bias | same game script as #298 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 405 | Keldon Johnson pra over 14.5 | 11.0 | 0.8095 (Medium) | lean | model 84%, hist 86% | correlated | model bias | same game script as #298 (variance); own read: variance |
| 406 | Victor Wembanyama reb under 11.5 | 24.0 | 0.5871 (Medium) | pass | model 65%, market 51%, hist 57% | correlated | model bias | same game script as #298 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 407 | Keldon Johnson pts over 9.0 | 4.0 | 0.6349 (Medium) | pass | model 74%, market 52%, hist 50% (against) | correlated | model bias | same game script as #298 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 410 | Quentin Grimes pr over 10.5 | 7.0 | 0.5857 (Medium) | pass | model 65%, market 51%, hist 50% (against) | correlated | variance | same game script as #309 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 412 | Matisse Thybulle pra over 10.5 | 6.0 | 0.6852 (Medium) | pass | model 70%, hist 62% | correlated | variance | same game script as #309 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 413 | Matisse Thybulle pr over 9.5 | 4.0 | 0.5712 (Low) | pass | model 64%, market 49% (against), hist 50% (against) | correlated | variance | same game script as #309 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 419 | Isaiah Jackson pr over 15.5 | 6.0 | 0.6194 (Medium) | pass | model 63%, hist 57% | correlated | role/lineup | same game script as #311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 421 | Tyrese Maxey pa over 28.5 | 26.0 | 0.4735 (Low) | pass | model 36% (against), market 52%, hist 100% | correlated | role/lineup | same game script as #208 (variance); own read: variance; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 422 | CJ McCollum ast under 4.0 | 5.0 | 0.5837 (Medium) | pass | model 59%, market 55%, hist 75% | correlated | variance | same game script as #206 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 423 | Javonte Green pra over 9.5 | 5.0 | 0.7368 (Low) | pass | model 78%, hist 43% (against) | correlated | model bias | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 425 | Derrick White pra under 27.5 | 35.0 | 0.5874 (Medium) | pass | model 64%, market 50%, hist 86% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 426 | Derrick White pr under 21.5 | 28.0 | 0.6258 (Medium) | pass | model 69%, market 52%, hist 100% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 427 | Kel'el Ware pra over 17.5 | 8.0 | 0.7419 (Low) | pass | model 78%, hist 43% (against) | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 428 | Baylor Scheierman pra under 16.5 | 21.0 | 0.5913 (Medium) | pass | model 58%, hist 86% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 430 | Jaime Jaquez Jr. ra over 8.5 | 4.0 | 0.5852 (Medium) | pass | model 58%, hist 71% | correlated | variance | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 431 | Mitchell Robinson pts over 5.5 | 3.0 | 0.6394 (Medium) | pass | model 74%, market 53%, hist 50% (against) | correlated | variance | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 432 | Paul George reb over 5.0 | 3.0 | 0.5889 (Medium) | pass | model 65%, market 50%, hist 100% | correlated | variance | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 434 | OG Anunoby pra over 25.5 | 25.0 | 0.6138 (Medium) | pass | model 69%, market 54%, hist 43% (against) | correlated | role/lineup | same game script as #349 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 435 | Karl-Anthony Towns reb over 13.0 | 12.0 | 0.6326 (Medium) | pass | model 74%, market 52%, hist 50% (against) | correlated | role/lineup | same game script as #349 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 436 | Jarrett Allen pr over 21.5 | 1.0 | 0.5641 (Low) | pass | model 63%, market 49% (against), hist 43% (against) | correlated | role/lineup | same game script as #246 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 441 | Karlo Matković pra over 16.5 | 11.0 | 0.6998 (Medium) | pass | model 73%, hist 50% (against) | correlated | variance | same game script as #249 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 446 | Tari Eason pra over 16.5 | 16.0 | 0.601 (Medium) | pass | model 60%, hist 62% | correlated | variance | same game script as #279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 448 | Joan Beringer pr over 11.5 | 11.0 | 0.7878 (Medium) | pass | model 82%, hist 62% | correlated | role/lineup | same game script as #279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 449 | Fred VanVleet ra over 8.5 | 6.0 | 0.6111 (Medium) | pass | model 60%, hist 83% | correlated | variance | same game script as #279 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 450 | Damian Lillard pa under 26.5 | 30.0 | 0.5833 (Medium) | pass | model 64%, market 50%, hist 83% | correlated | model bias | same game script as #286 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 452 | Khaman Maluach pr over 12.5 | 12.0 | 0.6177 (Medium) | pass | model 63%, hist 60% | correlated | model bias | same game script as #286 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 455 | Cooper Flagg ra under 12.0 | 15.0 | 0.6806 (Medium) | pass | model 71%, hist 50% (against) | correlated | model bias | same game script as #298 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 458 | Klay Thompson reb under 2.5 | 5.0 | 0.6376 (Medium) | pass | model 66%, market 60%, hist 86% | correlated | model bias | same game script as #311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 460 | Tyrese Maxey pa over 29.5 | 26.0 | 0.4423 (Low) | pass | model 32% (against), market 49% (against), hist 100% | correlated | variance | same game script as #208 (variance); own read: variance; we priced this side at 44%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 461 | AJ Dybantsa reb under 5.5 | 6.0 | 0.5496 (Low) | pass | model 57%, market 51%, hist 67% | correlated | model bias | same game script as #206 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 462 | Kyrie Irving pa under 24.5 | 34.0 | 0.5476 (Low) | pass | model 57%, market 51%, hist 60% | correlated | model bias | same game script as #298 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 466 | Dyson Daniels ra under 11.0 | 24.0 | 0.6149 (Medium) | pass | model 62%, hist 60% | correlated | model bias | same game script as #206 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 467 | Derrick White pa under 23.5 | 31.0 | 0.5914 (Medium) | pass | model 62%, market 53%, hist 86% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 468 | Neemias Queta ra under 9.5 | 15.0 | 0.6784 (Medium) | pass | model 68%, hist 100% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 469 | Derrick White ra under 9.5 | 11.0 | 0.5858 (Medium) | pass | model 59%, hist 57% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 470 | Baylor Scheierman ra under 7.5 | 12.0 | 0.6729 (Medium) | pass | model 68%, hist 86% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 471 | Naz Reid ra under 9.5 | 11.0 | 0.6483 (Medium) | pass | model 66%, hist 62% | correlated | model bias | same game script as #236 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 472 | Day'Ron Sharpe ra under 9.5 | 13.0 | 0.5894 (Medium) | pass | model 58%, hist 71% | correlated | model bias | same game script as #236 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 473 | Michael Porter Jr. ra under 8.5 | 10.0 | 0.6162 (Medium) | pass | model 62%, hist 57% | correlated | model bias | same game script as #236 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 476 | Matas Buzelis ra under 6.5 | 8.0 | 0.6486 (Medium) | pass | model 66%, hist 57% | correlated | variance | same game script as #349 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 479 | Coby White ra under 6.0 | 7.0 | 0.7217 (Low) | pass | model 75%, hist 100% | correlated | variance | same game script as #236 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 481 | Evan Mobley ra under 12.5 | 13.0 | 0.5885 (Medium) | pass | model 59%, hist 57% | correlated | variance | same game script as #246 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 482 | Isaiah Hartenstein pts over 9.5 | 3.0 | 0.5863 (Medium) | pass | model 61%, market 55%, hist 57% | correlated | variance | same game script as #246 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 483 | Keyonte George ra under 9.5 | 11.0 | 0.5877 (Medium) | pass | model 66%, market 50% (against), hist 71% | correlated | model bias | same game script as #249 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 486 | Darryn Peterson ra under 8.0 | 9.0 | 0.6272 (Medium) | pass | model 64%, hist 60% | correlated | variance | same game script as #249 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 493 | Kyrie Irving ra under 8.0 | 12.0 | 0.5931 (Medium) | pass | model 60%, hist 60% | correlated | model bias | same game script as #298 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 495 | Darius Garland pr under 24.5 | 27.0 | 0.6177 (Medium) | pass | model 63%, hist 57% | correlated | model bias | same game script as #311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 496 | Rui Hachimura pr under 20.5 | 30.0 | 0.5854 (Medium) | pass | model 59%, hist 60% | correlated | model bias | same game script as #311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 497 | Bam Adebayo ra under 12.5 | 14.0 | 0.6169 (Medium) | pass | model 61%, hist 86% | correlated | model bias | same game script as #311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 499 | Nickeil Alexander-Walker pra under 28.5 | 32.0 | 0.5812 (Medium) | pass | model 65%, market 50% (against), hist 62% | correlated | model bias | same game script as #206 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 500 | Kel'el Ware ra over 7.5 | 6.0 | 0.6679 (Medium) | pass | model 68%, hist 71% | correlated | model bias | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 501 | Brayden Burries ast under 2.5 | 3.0 | 0.5922 (Medium) | pass | model 61%, market 54%, hist 86% | correlated | variance | same game script as #218 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 502 | Mikel Brown Jr. pr under 15.5 | 20.0 | 0.5851 (Medium) | pass | model 58%, hist 80% | correlated | variance | same game script as #236 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 504 | Marcus Smart pa over 9.5 | 5.0 | 0.5782 (Low) | pass | model 64%, market 49% (against), hist 80% | correlated | model bias | same game script as #279 (variance); own read: model bias; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 506 | Nikola Jokić pra under 47.0 | 53.0 | 0.6821 (Medium) | pass | model 81%, market 52%, hist 83% | correlated | variance | same game script as #288 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 507 | Tyrese Maxey pr over 28.5 | 20.0 | 0.3816 (Low) | pass | model 31% (against), hist 100% | correlated | variance | same game script as #208 (variance); own read: variance; we priced this side at 38%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 511 | Brice Sensabaugh pra over 11.5 | 8.0 | 0.7345 (Medium) | pass | model 76%, hist 71% | correlated | model bias | same game script as #249 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 513 | Quentin Grimes pa over 9.5 | 7.0 | 0.6423 (Medium) | pass | model 75%, market 52%, hist 62% | correlated | variance | same game script as #309 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 514 | Darius Garland pra under 32.5 | 34.0 | 0.6105 (Medium) | pass | model 65%, market 54%, hist 86% | correlated | model bias | same game script as #311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 515 | Brook Lopez tpm under 1.5 | 2.0 | 0.5849 (Medium) | pass | model 59%, market 56%, hist 71% | correlated | model bias | same game script as #311 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 516 | Cade Cunningham pr under 29.5 | 33.0 | 0.5802 (Medium) | pass | model 58%, hist 57% | correlated | model bias | same game script as #208 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #206: 32 min vs 27 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #207: minutes as projected (31 vs 26): rate variance or the game script
- #208: 33 min vs 27 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #209: 33 min vs 27 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #212: 21 min vs 25 projected on an over (starter): v1 minutes allocation (exponent 0.8), fixed by v2
- #213: 10 min vs 24 projected: out of his usual role tonight
- #214: 10 min vs 24 projected: out of his usual role tonight
- #215: 10 min vs 24 projected: out of his usual role tonight
- #216: 21 min vs 25 projected on an over (starter): v1 minutes allocation (exponent 0.8), fixed by v2
- #218: 35 min vs 26 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #219: 33 min vs 27 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #220: 36 min vs 25 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #221: 35 min vs 26 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #222: 36 min vs 25 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #223: 36 min vs 25 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #224: minutes as projected (27 vs 23): rate variance or the game script
- #225: 36 min vs 25 projected; with Tatum out Boston leaned on its starters (White 36, George 35). v1 starter squeeze (exponent 0.8); fixed by v2.
- #229: 16 min vs 22 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #230: 16 min vs 22 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #233: minutes as projected (20 vs 23): rate variance or the game script
- #236: 20 min vs 27 projected on an over (starter): v1 minutes allocation (exponent 0.8), fixed by v2
- #238: 17 min vs 22 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #246: 7 min vs 30 projected: out of his usual role tonight
- #249: 39 min vs 24 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #250: 39 min vs 24 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #253: minutes as projected (21 vs 23): rate variance or the game script
- #254: 3 min vs 19 projected: dropped from the rotation (Keyonte George 44 min). PrizePicks pulled his line before tip and verify withdrew it: a pulled line is a role signal.
- #257: minutes as projected (35 vs 29): rate variance or the game script
- #259: 3 min vs 19 projected: out of his usual role tonight
- #261: 33 min vs 24 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #264: 33 min vs 24 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #270: minutes as projected (24 vs 20): rate variance or the game script
- #279: 13 min vs 22 projected: out of his usual role tonight
- #282: 32 min vs 26 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #283: 13 min vs 22 projected: out of his usual role tonight
- #286: minutes as projected (23 vs 24): rate variance or the game script
- #287: minutes as projected (29 vs 24): rate variance or the game script
- #288: minutes as projected (30 vs 30): rate variance or the game script
- #289: minutes as projected (30 vs 30): rate variance or the game script
- #291: minutes as projected (27 vs 29): rate variance or the game script
- #295: 33 min vs 28 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #296: minutes as projected (30 vs 30): rate variance or the game script
- #297: minutes as projected (30 vs 30): rate variance or the game script
- #298: 18 min vs 25 projected on an over (starter): v1 minutes allocation (exponent 0.8), fixed by v2
- #299: Same leg as #405 at 15.5: 19 min vs 25.2 projected, v1 bench-minutes inflation (exponent 0.8). Fixed by v2.
- #300: 18 min vs 26 projected on an over (starter): v1 minutes allocation (exponent 0.8), fixed by v2
- #301: 19 min vs 25 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #302: 19 min vs 25 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #303: 18 min vs 25 projected on an over (starter): v1 minutes allocation (exponent 0.8), fixed by v2
- #304: 18 min vs 26 projected on an over (starter): v1 minutes allocation (exponent 0.8), fixed by v2
- #306: 18 min vs 26 projected on an over (starter): v1 minutes allocation (exponent 0.8), fixed by v2
- #311: 37 min vs 25 projected on an under: v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #312: 16 min vs 22 projected on an over: v1 minutes allocation (exponent 0.8), fixed by v2
- #314: 18 min vs 23 projected on an over: v1 minutes allocation (exponent 0.8), fixed by v2
- #316: 13 min vs 21 projected: out of his usual role
- #317: 18 min vs 23 projected on an over: v1 minutes allocation (exponent 0.8), fixed by v2
- #320: 16 min vs 22 projected on an over: v1 minutes allocation (exponent 0.8), fixed by v2
- #322: minutes as projected (34 vs 29): rate variance or the game script
- #323: Minutes as projected (32 vs 26.5); 1 three on 9 FGA. 3-pointers made is the noisiest stat; DraftKings had the over at 49%.
- #324: minutes as projected (30 vs 30): rate variance or the game script
- #325: 32 min vs 27 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #328: 40 min vs 30 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #329: 21 min vs 25 projected on an over (starter): v1 minutes allocation (exponent 0.8), fixed by v2
- #330: 10 min vs 24 projected: out of his usual role tonight
- #331: minutes as projected (20 vs 23): rate variance or the game script
- #334: minutes as projected (26 vs 25): rate variance or the game script
- #336: 36 min vs 29 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #337: 16 min vs 22 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #338: 29 min vs 23 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #341: 16 min vs 22 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #343: minutes as projected (31 vs 24): rate variance or the game script
- #345: minutes as projected (29 vs 26): rate variance or the game script
- #346: 17 min vs 22 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #347: 20 min vs 27 projected on an over (starter): v1 minutes allocation (exponent 0.8), fixed by v2
- #349: 25 min vs 33 projected: out of his usual role tonight
- #356: 35 min vs 32 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #358: minutes as projected (33 vs 33): rate variance or the game script
- #359: 35 min vs 31.5 projected (v1 starter squeeze, exponent 0.8); with Caruso, Holmgren and J. Williams out he ran the offense (8 ast). Starter unders lose when starter minutes are under-projected.
- #360: 7 min vs 30 projected: out of his usual role tonight
- #361: minutes as projected (25 vs 27): rate variance or the game script
- #363: minutes as projected (25 vs 27): rate variance or the game script
- #364: 39 min vs 24 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #366: minutes as projected (21 vs 23): rate variance or the game script
- #368: 12 min vs 17 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #370: 3 min vs 19 projected: out of his usual role tonight
- #372: 12 min vs 17 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #375: minutes as projected (24 vs 21): rate variance or the game script
- #379: 44 min vs 27 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #381: 18 min vs 23 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #382: 13 min vs 24.6 projected: Edwards' minutes went to wings (Dosunmu 34, Clark 25), not to a backup center behind Gobert (33). Minutes freed by an absence should go to the absent player's position, and v1's minutes exponent 0.8 inflated bench minutes.
- #385: 18 min vs 23 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #387: 30 min vs 25 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #388: 39 min vs 28 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #391: 16 min vs 21 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #394: minutes as projected (32 vs 27): rate variance or the game script
- #395: minutes as projected (30 vs 30): rate variance or the game script
- #398: minutes as projected (28 vs 31): rate variance or the game script
- #402: minutes as projected (23 vs 21): rate variance or the game script
- #403: 36 min vs 28 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #404: 35 min vs 26 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #405: 19 min vs 25.2 projected; San Antonio's top five played 33-36. v1's minutes exponent 0.8 moved minutes from starters to the bench (tonight bench +2.1 min too high, starters 2.8 too low). Fixed by v2 (exponent 1.0), promoted Nov 5.
- #406: 34 min vs 28 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #407: 19 min vs 25 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #419: 13 min vs 21 projected: out of his usual role
- #421: History-only pick (8/8 over at the line) ignored that Embiid and James are back: 34 min vs 38 this season, 19 pts. The model priced the over at 36%; the history count was the wrong input.
- #422: minutes as projected (25 vs 25): rate variance or the game script
- #423: 15 min vs 22 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #425: 36 min vs 29 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #426: Same game as #225: 36 min vs 28.6 projected, 18 FGA. v1 starter squeeze; the line was also over-only on PrizePicks by tip and was withdrawn.
- #427: 16 min vs 22 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #428: 29 min vs 23 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #430: minutes as projected (31 vs 24): rate variance or the game script
- #431: minutes as projected (20 vs 22): rate variance or the game script
- #432: minutes as projected (35 vs 30): rate variance or the game script
- #434: 24 min vs 35 projected: out of his usual role tonight
- #435: 25 min vs 33 projected: out of his usual role tonight
- #436: 7 min vs 30 projected: out of his usual role tonight
- #441: minutes as projected (21 vs 23): rate variance or the game script
- #446: minutes as projected (24 vs 25): rate variance or the game script
- #448: 13 min vs 25 projected: out of his usual role tonight
- #449: minutes as projected (30 vs 26): rate variance or the game script
- #450: 33 min vs 28 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #452: 16 min vs 21 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #455: 40 min vs 32 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #458: 35 min vs 24 projected on an under: v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #460: minutes as projected (34 vs 29): rate variance or the game script
- #461: 32 min vs 28 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #462: 36 min vs 28 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #466: 34 min vs 27 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #467: 36 min vs 29 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #468: 29 min vs 23 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #469: 36 min vs 29 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #470: 29 min vs 23 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #471: 36 min vs 25 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #472: 27 min vs 22 projected on an under (bench): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #473: 38 min vs 28 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #476: minutes as projected (26 vs 23): rate variance or the game script
- #479: minutes as projected (18 vs 17): rate variance or the game script
- #481: minutes as projected (33 vs 33): rate variance or the game script
- #482: minutes as projected (26 vs 26): rate variance or the game script
- #483: 44 min vs 27 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #486: minutes as projected (30 vs 28): rate variance or the game script
- #493: 36 min vs 28 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #495: 39 min vs 27 projected on an under: v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #496: 37 min vs 25 projected on an under: v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #497: 41 min vs 30 projected on an under: v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #499: 32 min vs 27 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #500: 16 min vs 22 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #501: minutes as projected (22 vs 22): rate variance or the game script
- #502: minutes as projected (20 vs 22): rate variance or the game script
- #504: 18 min vs 23 projected on an over (bench): v1 minutes allocation (exponent 0.8), fixed by v2
- #506: minutes as projected (30 vs 30): rate variance or the game script
- #507: minutes as projected (34 vs 29): rate variance or the game script
- #511: 12 min vs 17 projected; Utah's starters played 44/39/35. v1 bench-minutes inflation (exponent 0.8); fixed by v2.
- #514: 39 min vs 27 projected on an under: v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #515: 35 min vs 20 projected on an under: v1 starter minutes squeeze (exponent 0.8), fixed by v2
- #516: 40 min vs 30 projected on an under (starter): v1 starter minutes squeeze (exponent 0.8), fixed by v2

## 2026-10-13: 53 losses from 11 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 86 | EliGE cs_headshots_m12 over 18.5 | 17 | 0.492 (Low) | pass | model 45% (against), hist 69% | variance | variance | we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 88 | dev1ce cs_headshots_m12 over 9.5 | 9 | 0.466 (Low) | pass | model 44% (against), hist 41% (against) | variance | variance | root leg of a 2-leg script loss: #88, #92; we priced this side at 47%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 89 | foggers cs_kills_m12 over 30.5 | 26 | 0.489 (Low) | pass | model 51%, hist 24% (against) | variance | variance | we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 92 | dev1ce cs_kills_m12 over 31.5 | 30 | 0.413 (Low) | user_entry | model 38% (against), hist 41% (against) | correlated | variance | same game script as #88 (variance); own read: variance; we priced this side at 41%: losing was the more likely outcome; closest possible loss (missed by the minimum) |
| 94 | Jorko cs_kills_m12 under 30.5 | 35 | 0.6129 (Low) | pass | model 62%, hist 46% (against) | variance | model bias | root leg of a 4-leg script loss: #94, #95, #98, #104; logged as a PASS: no money on it; reviewed for calibration |
| 95 | malbsMd cs_kills_m12 under 32 | 40 | 0.6809 (Medium) | pass | model 67%, hist 75% | correlated | correlated | same game script as #94 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 98 | JT cs_kills_m12 under 25.5 | 28 | 0.5934 (Low) | pass | model 60%, hist 46% (against) | correlated | correlated | same game script as #94 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 101 | NickyB cs_kills_m12 over 26.5 | 26 | 0.5499 (Low) | pass | model 52%, hist 60% | variance | variance | root leg of a 7-leg script loss: #101, #102, #108, #109, #152, #157, #158; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 102 | MIstR cs_kills_m12 over 25.5 | 23 | 0.5545 (Low) | pass | model 51%, hist 65% | correlated | correlated | same game script as #101 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 104 | malbsMd cs_headshots_m12 under 20 | 23 | 0.5638 (Low) | pass | model 54%, hist 64% | correlated | correlated | same game script as #94 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 108 | salazar cs_headshots_m12 over 9.5 | 8 | 0.5460 (Low) | pass | model 52%, hist 53% | correlated | correlated | same game script as #101 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 109 | NickyB cs_headshots_m12 over 13.5 | 13 | 0.5977 (Medium) | lean | model 57%, hist 67% | correlated | correlated | same game script as #101 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 112 | SkulL cs_kills_m12 under 30.5 | 32 | 0.7284 (High) | lean | model 72%, hist 80% | variance | model bias | root leg of a 3-leg script loss: #112, #117, #138; closest possible loss (missed by the minimum) |
| 117 | ju1ces cs_kills_m12 under 30.5 | 35 | 0.6748 (High) | lean | model 66%, hist 75% | correlated | correlated | same game script as #112 (variance); own read: variance |
| 124 | detr0ittJ cs_headshots_m12 under 11.5 | 13 | 0.6101 (Medium) | lean | model 61%, hist 59% | variance | variance | root leg of a 11-leg script loss: #124, #125, #126, #127, #128, #129, #131, #137, #139, #148, #155 |
| 125 | gbb cs_kills_m12 under 31.5 | 42 | 0.5802 (Medium) | lean | model 60%, hist 63% | correlated | correlated | same game script as #124 (variance); own read: variance |
| 126 | PKL cs_headshots_m12 under 13.0 | 14 | 0.6057 (Medium) | lean | model 60%, hist 60% | correlated | correlated | same game script as #124 (variance); own read: variance |
| 127 | detr0ittJ cs_kills_m12 under 29.0 | 33 | 0.5749 (Low) | lean | model 60%, hist 60% | correlated | correlated | same game script as #124 (variance); own read: variance |
| 128 | PKL cs_kills_m12 under 24.5 | 25 | 0.5735 (Low) | lean | model 60%, hist 59% | correlated | correlated | same game script as #124 (variance); own read: variance; closest possible loss (missed by the minimum) |
| 129 | gbb cs_headshots_m12 under 16.5 | 27 | 0.6032 (Low) | pass | model 62%, hist 48% (against) | correlated | correlated | same game script as #124 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 131 | drg cs_headshots_m12 under 16.5 | 20 | 0.5869 (Medium) | lean | model 59%, hist 50% (against) | correlated | correlated | same game script as #124 (variance); own read: variance |
| 134 | sirah cs_headshots_m12 under 17.5 | 18 | 0.5827 (Medium) | lean | model 57%, hist 56% | variance | variance | root leg of a 9-leg script loss: #134, #141, #142, #144, #147, #149, #150, #151, #153; closest possible loss (missed by the minimum) |
| 137 | destiny cs_headshots_m12 under 14.5 | 27 | 0.5683 (Low) | pass | model 57%, hist 48% (against) | correlated | correlated | same game script as #124 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 138 | ju1ces cs_headshots_m12 under 14.5 | 21 | 0.5756 (Low) | pass | model 54%, hist 65% | correlated | correlated | same game script as #112 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 139 | destiny cs_kills_m12 under 30.0 | 52 | 0.5441 (Low) | pass | model 59%, hist 38% (against) | correlated | correlated | same game script as #124 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 141 | sinnopsyy cs_headshots_m12 over 14.5 | 7 | 0.5692 (Low) | pass | model 54%, hist 59% | correlated | correlated | same game script as #134 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 142 | 0SAMAS cs_kills_m12 over 27.5 | 24 | 0.5622 (Low) | pass | model 52%, hist 68% | correlated | correlated | same game script as #134 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 144 | CacaNito cs_kills_m12 over 30.5 | 22 | 0.5574 (Low) | pass | model 50%, hist 73% | correlated | correlated | same game script as #134 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 147 | 0SAMAS cs_headshots_m12 over 15.5 | 9 | 0.5496 (Low) | pass | model 50%, hist 68% | correlated | correlated | same game script as #134 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 148 | drg cs_kills_m12 under 28.5 | 31 | 0.5057 (Low) | pass | model 53%, hist 50% (against) | correlated | correlated | same game script as #124 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 149 | Gizmy cs_kills_m12 over 26.5 | 17 | 0.5391 (Low) | pass | model 51%, hist 55% | correlated | correlated | same game script as #134 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 150 | m1N1 cs_kills_m12 over 30.5 | 15 | 0.5384 (Low) | pass | model 48% (against), hist 73% | correlated | correlated | same game script as #134 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 151 | sinnopsyy cs_kills_m12 over 26.5 | 16 | 0.5347 (Low) | pass | model 50% (against), hist 59% | correlated | correlated | same game script as #134 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 152 | MIstR cs_headshots_m12 over 14.5 | 11 | 0.5336 (Low) | pass | model 50% (against), hist 61% | correlated | correlated | same game script as #101 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 153 | Gizmy cs_headshots_m12 over 14.0 | 8 | 0.5334 (Low) | pass | model 53%, hist 41% (against) | correlated | correlated | same game script as #134 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 155 | ckzao cs_kills_m12 under 31.5 | 32 | 0.494 (Low) | pass | model 53%, hist 25% (against) | correlated | correlated | same game script as #124 (variance); own read: variance; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 157 | leakz cs_kills_m12 under 30.5 | 37 | 0.5227 (Low) | pass | model 51%, hist 47% (against) | correlated | correlated | same game script as #101 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 158 | EliGe cs_headshots_m12 over 19.5 | 17 | 0.4817 (Low) | pass | model 44% (against), hist 54% | correlated | correlated | same game script as #101 (variance); own read: variance; we priced this side at 48%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration |
| 165 | Freddy Peralta pitcher_hits_allowed under 3.5 | 4 | 0.529 (Low) | pass | market 52% | correlated | variance | same game script as #177 (opportunity); own read: variance; logged as a PASS: no money on it; reviewed for calibration; line: 18 outs, 25 BF, 99 pitches, 4 H, 2 BB, 6 K, 0 ER; closest possible loss (missed by the minimum) |
| 166 | Parker Messick pitcher_earned_runs over 1.5 | 0 | 0.5083 (Low) | pass | market 50% | correlated | correlated | same game script as #177 (opportunity); own read: variance; logged as a PASS: no money on it; reviewed for calibration; line: 15 outs, 22 BF, 82 pitches, 6 H, 2 BB, 3 K, 0 ER |
| 167 | Junior Caminero batter_hrr over 1.5 | 1 | 0.5092 (Low) | pass | market 50% | correlated | correlated | same game script as #177 (opportunity); own read: variance; logged as a PASS: no money on it; reviewed for calibration; 4 PA from the 3 slot; opposing starter Parker Messick went 15 outs / 0 ER; 1 of 1 H+R+RBI came off the starter, 0 off the bullpen; closest possible loss (missed by the minimum) |
| 168 | Yandy Díaz batter_hrr over 1.5 | 0 |  (Low) | pass | none logged | correlated | correlated | same game script as #177 (opportunity); own read: variance; logged as a PASS: no money on it; reviewed for calibration; 4 PA from the 1 slot; opposing starter Parker Messick went 15 outs / 0 ER |
| 177 | Patrick Bailey batter_total_bases over 0.5 | 0 |  (Low) | pass | none logged | opportunity | role/lineup | root leg of a 8-leg script loss: #165, #166, #167, #168, #177, #178, #181, #182; logged as a PASS: no money on it; reviewed for calibration; only 2 plate appearances; 2 PA from the 8 slot; opposing starter Freddy Peralta went 18 outs / 0 ER |
| 178 | Patrick Bailey batter_hits over 0.5 | 0 | 0.5171 (Low) | pass | market 51% | correlated | role/lineup | same game script as #177 (opportunity); own read: opportunity; logged as a PASS: no money on it; reviewed for calibration; only 2 plate appearances; 2 PA from the 8 slot; opposing starter Freddy Peralta went 18 outs / 0 ER |
| 181 | Brayan Rocchio batter_total_bases over 0.5 | 0 |  (Low) | pass | none logged | correlated | correlated | same game script as #177 (opportunity); own read: variance; logged as a PASS: no money on it; reviewed for calibration; 4 PA from the 9 slot; opposing starter Freddy Peralta went 18 outs / 0 ER; closest possible loss (missed by the minimum) |
| 182 | Brayan Rocchio batter_hits over 0.5 | 0 | 0.529 (Low) | pass | market 52% | correlated | correlated | same game script as #177 (opportunity); own read: variance; logged as a PASS: no money on it; reviewed for calibration; 4 PA from the 9 slot; opposing starter Freddy Peralta went 18 outs / 0 ER; closest possible loss (missed by the minimum) |
| 191 | Roman Gagliano pass_yds under 208.5 | 291.0 | 0.5389 (Low) | pass | hist 60% | variance | variance | root leg of a 5-leg script loss: #191, #192, #193, #195, #196; logged as a PASS: no money on it; reviewed for calibration |
| 192 | Antonio Martin rush_yds over 74.5 | 48.0 | 0.5389 (Low) | pass | hist 60% | correlated | correlated | same game script as #191 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 193 | Cam'Ron Lacy rec_yds over 64.5 | 34.0 | 0.5389 (Low) | pass | hist 60% | correlated | correlated | same game script as #191 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 195 | Da'Wain Lofton rec_yds over 43.5 | 40.0 | 0.576 (Low) | pass | hist 75% | correlated | correlated | same game script as #191 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |
| 196 | Da'Wain Lofton receptions over 3.5 | 3.0 | 0.5063 (Low) | pass | hist 50% (against) | correlated | correlated | same game script as #191 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 198 | Caden Creel pass_yds over 218.5 | 214.0 | 0.5673 (Low) | pass | hist 67% | variance | variance | root leg of a 2-leg script loss: #198, #204; logged as a PASS: no money on it; reviewed for calibration; closest possible loss (missed by the minimum) |
| 204 | Devonte Lyons rush_yds under 38.5 | 73.0 | 0.5389 (Low) | pass | hist 60% | correlated | correlated | same game script as #198 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration |

Lessons:
- #86: Priced the over at 49%: correct pass; HS 17 vs 18.5
- #88: Priced the over at 47%: correct pass; missed by one HS
- #89: Correct pass (priced over at 49%); he had 26.
- #92: User entry leg we priced at 41% (Low): L20, never put a leg under break-even in an entry
- #94: CS2 kill unders now 7 of 20 vs 59% predicted (z<-2): segment auto-added to AVOID; no kill unders until the model is refit
- #95: Same Nuke/Mirage match as #94
- #98: Same Nuke/Mirage match as #94
- #101: Coin-flip pass (55%); 26 vs 26.5
- #102: Same Nuke/Mirage match as #101
- #104: Same Nuke/Mirage match as #94
- #108: Same Nuke/Mirage match as #101
- #109: Same Nuke/Mirage match as #101
- #112: Rooster stomped Fruju (16- and 19-round maps) and SkulL had 32 kills in 35 rounds (0.91 per round) against a projected median of 27. Same stomp effect as divine #14 (L21), on a roster that changed the day before.
- #117: Same Rooster stomp as #112: ju1ces 35 kills.
- #124: Ancient went to overtime (30 rounds): 6+ extra rounds sank every kill/HS under in the match
- #125: Same overtime match as #124 (Ancient 30 rounds)
- #126: Same overtime match as #124 (Ancient 30 rounds)
- #127: Same overtime match as #124 (Ancient 30 rounds)
- #128: Same overtime match as #124 (Ancient 30 rounds)
- #129: Same overtime match as #124 (Ancient 30 rounds)
- #131: Same overtime match as #124 (Ancient 30 rounds)
- #134: HS under missed by one (18 vs 17.5)
- #137: Same overtime match as #124 (Ancient 30 rounds)
- #138: Same Rooster stomp as #112; was a pass.
- #139: Same overtime match as #124 (Ancient 30 rounds)
- #141: Same Cache/Dust2 match as #134: underdog players' overs died in a 13-3 Dust2 stomp (map-winner effect, L9)
- #142: Same Cache/Dust2 match as #134: underdog players' overs died in a 13-3 Dust2 stomp (map-winner effect, L9)
- #144: Same Cache/Dust2 match as #134: underdog players' overs died in a 13-3 Dust2 stomp (map-winner effect, L9)
- #147: Same Cache/Dust2 match as #134: underdog players' overs died in a 13-3 Dust2 stomp (map-winner effect, L9)
- #148: Same overtime match as #124 (Ancient 30 rounds)
- #149: Same Cache/Dust2 match as #134: underdog players' overs died in a 13-3 Dust2 stomp (map-winner effect, L9)
- #150: Same Cache/Dust2 match as #134: underdog players' overs died in a 13-3 Dust2 stomp (map-winner effect, L9)
- #151: Same Cache/Dust2 match as #134: underdog players' overs died in a 13-3 Dust2 stomp (map-winner effect, L9)
- #152: Same Nuke/Mirage match as #101
- #153: Same Cache/Dust2 match as #134: underdog players' overs died in a 13-3 Dust2 stomp (map-winner effect, L9)
- #155: Same overtime match as #124 (Ancient 30 rounds)
- #157: Same Nuke/Mirage match as #101
- #158: Same Nuke/Mirage match as #101
- #165: Both starters dominated (Peralta 18 outs 0 ER, Messick 15 outs 0 ER); hits U3.5 missed by one
- #166: Same low-scoring ALCS script as #165 (both starters 0 ER)
- #167: Same low-scoring ALCS script as #165 (both starters 0 ER)
- #168: Same low-scoring ALCS script as #165 (both starters 0 ER)
- #177: Bailey did not start (entered in the 7th, 2 PA): log hitter props only after the lineup is posted (L5)
- #178: Same as #177: not in the starting lineup
- #181: Same low-scoring ALCS script as #165 (both starters 0 ER)
- #182: Same low-scoring ALCS script as #165 (both starters 0 ER)
- #191: History-only single source (Low): correct pass; QB threw for 291
- #192: Same CFB game script as #191
- #193: Same CFB game script as #191
- #195: Same CFB game script as #191
- #196: Same CFB game script as #191
- #198: History-only single source (Low): pass yds 214 vs 218.5
- #204: Same CFB game as #198

Detail from the feeds:
- #86 EliGE: de_nuke: 22 rds, L, 9 K / 5 HS; de_mirage: 21 rds, W, 17 K / 12 HS
- #88 dev1ce: de_cache: 20 rds, W, 14 K / 3 HS; de_dust2: 16 rds, W, 16 K / 6 HS
- #89 foggers: de_inferno: 16 rds, W, 16 K / 9 HS; de_cache: 19 rds, W, 10 K / 5 HS
- #92 dev1ce: de_cache: 20 rds, W, 14 K / 3 HS; de_dust2: 16 rds, W, 16 K / 6 HS
- #94 Jorko: de_nuke: 22 rds, L, 19 K / 2 HS; de_mirage: 21 rds, W, 16 K / 5 HS
- #95 malbsMd: de_nuke: 22 rds, L, 18 K / 8 HS; de_mirage: 21 rds, W, 22 K / 15 HS
- #98 JT: de_nuke: 22 rds, L, 15 K / 7 HS; de_mirage: 21 rds, W, 13 K / 5 HS
- #101 NickyB: de_nuke: 22 rds, W, 13 K / 7 HS; de_mirage: 21 rds, L, 13 K / 6 HS
- #102 MIstR: de_nuke: 22 rds, W, 13 K / 8 HS; de_mirage: 21 rds, L, 10 K / 3 HS
- #104 malbsMd: de_nuke: 22 rds, L, 18 K / 8 HS; de_mirage: 21 rds, W, 22 K / 15 HS
- #108 salazar: de_nuke: 22 rds, W, 20 K / 6 HS; de_mirage: 21 rds, L, 9 K / 2 HS
- #109 NickyB: de_nuke: 22 rds, W, 13 K / 7 HS; de_mirage: 21 rds, L, 13 K / 6 HS
- #112 SkulL: de_inferno: 16 rds, W, 16 K / 9 HS; de_cache: 19 rds, W, 16 K / 5 HS
- #117 ju1ces: de_inferno: 16 rds, W, 13 K / 9 HS; de_cache: 19 rds, W, 22 K / 12 HS
- #124 detr0ittJ: de_dust2: 19 rds, W, 17 K / 3 HS; de_ancient: 30 rds, W, 16 K / 10 HS
- #125 gbb: de_dust2: 19 rds, W, 13 K / 8 HS; de_ancient: 30 rds, W, 29 K / 19 HS
- #126 PKL: de_dust2: 19 rds, W, 12 K / 9 HS; de_ancient: 30 rds, W, 13 K / 5 HS
- #127 detr0ittJ: de_dust2: 19 rds, W, 17 K / 3 HS; de_ancient: 30 rds, W, 16 K / 10 HS
- #128 PKL: de_dust2: 19 rds, W, 12 K / 9 HS; de_ancient: 30 rds, W, 13 K / 5 HS
- #129 gbb: de_dust2: 19 rds, W, 13 K / 8 HS; de_ancient: 30 rds, W, 29 K / 19 HS
- #131 drg: de_dust2: 19 rds, L, 9 K / 6 HS; de_ancient: 30 rds, L, 22 K / 14 HS
- #134 sirah: de_cache: 20 rds, W, 15 K / 8 HS; de_dust2: 16 rds, W, 14 K / 10 HS
- #137 destiny: de_dust2: 19 rds, W, 21 K / 10 HS; de_ancient: 30 rds, W, 31 K / 17 HS
- #138 ju1ces: de_inferno: 16 rds, W, 13 K / 9 HS; de_cache: 19 rds, W, 22 K / 12 HS
- #139 destiny: de_dust2: 19 rds, W, 21 K / 10 HS; de_ancient: 30 rds, W, 31 K / 17 HS
- #141 sinnopsyy: de_cache: 20 rds, L, 9 K / 5 HS; de_dust2: 16 rds, L, 7 K / 2 HS
- #142 0SAMAS: de_cache: 20 rds, L, 12 K / 7 HS; de_dust2: 16 rds, L, 12 K / 2 HS
- #144 CacaNito: de_cache: 20 rds, L, 17 K / 9 HS; de_dust2: 16 rds, L, 5 K / 1 HS
- #147 0SAMAS: de_cache: 20 rds, L, 12 K / 7 HS; de_dust2: 16 rds, L, 12 K / 2 HS
- #148 drg: de_dust2: 19 rds, L, 9 K / 6 HS; de_ancient: 30 rds, L, 22 K / 14 HS
- #149 Gizmy: de_cache: 20 rds, W, 5 K / 4 HS; de_dust2: 16 rds, W, 12 K / 4 HS
- #150 m1N1: de_cache: 20 rds, L, 7 K / 2 HS; de_dust2: 16 rds, L, 8 K / 2 HS
- #151 sinnopsyy: de_cache: 20 rds, L, 9 K / 5 HS; de_dust2: 16 rds, L, 7 K / 2 HS
- #152 MIstR: de_nuke: 22 rds, W, 13 K / 8 HS; de_mirage: 21 rds, L, 10 K / 3 HS
- #153 Gizmy: de_cache: 20 rds, W, 5 K / 4 HS; de_dust2: 16 rds, W, 12 K / 4 HS
- #155 ckzao: de_dust2: 19 rds, L, 18 K / 11 HS; de_ancient: 30 rds, L, 14 K / 6 HS
- #157 leakz: de_nuke: 22 rds, W, 21 K / 12 HS; de_mirage: 21 rds, L, 16 K / 6 HS
- #158 EliGe: de_nuke: 22 rds, L, 9 K / 5 HS; de_mirage: 21 rds, W, 17 K / 12 HS
- #165 Freddy Peralta: outs=18, bf=25, pitches=99, h=4, er=0, bb=2, k=6, p_per_pa=3.96
- #166 Parker Messick: outs=15, bf=22, pitches=82, h=6, er=0, bb=2, k=3, p_per_pa=3.73
- #167 Junior Caminero: inn 1 vs Messick: Double; inn 4 vs Messick: Walk; inn 5 vs Messick: Flyout; inn 8 vs Cecconi: Strikeout
- #168 Yandy Díaz: inn 1 vs Messick: Groundout; inn 3 vs Messick: Grounded Into DP; inn 5 vs Messick: Flyout; inn 7 vs Armstrong: Strikeout
- #177 Patrick Bailey: inn 7 vs Kelly: Walk; scored inn 7 (bullpen); inn 9 vs Baker: Strikeout
- #178 Patrick Bailey: inn 7 vs Kelly: Walk; scored inn 7 (bullpen); inn 9 vs Baker: Strikeout
- #181 Brayan Rocchio: inn 2 vs Peralta: Strikeout; inn 5 vs Peralta: Flyout; inn 7 vs Kelly: Flyout; inn 9 vs Baker: Flyout
- #182 Brayan Rocchio: inn 2 vs Peralta: Strikeout; inn 5 vs Peralta: Flyout; inn 7 vs Kelly: Flyout; inn 9 vs Baker: Flyout

## 2026-10-12: 20 losses from 14 independent causes

| # | Leg | Result | Our p | Action | Sources | Auto tag | Confirmed | Evidence |
|---|---|---|---|---|---|---|---|---|
| 1 | Kirill Kaprizov skater_sog under 3.5 | 4 | 0.6054 (Medium) | bet | model 66%, market 55%, hist 59% | variance | variance | root leg of a 2-leg script loss: #1, #2; closest possible loss (missed by the minimum) |
| 2 | Ryan Hartman skater_sog under 1.5 | 2 | 0.4935 (Low) | pass | model 54%, market 42% (against), hist 80% | correlated | correlated | same game script as #1 (variance); own read: model bias; we priced this side at 49%: losing was the more likely outcome; logged as a PASS: no money on it; reviewed for calibration; model was on our side, the market was against it, and the market was right |
| 6 | Yoshinobu Yamamoto pitcher_outs over 17.5 | 8 | 0.6912 (Medium) | bet | market 63%, hist 90% | opportunity | opportunity | root leg of a 4-leg script loss: #6, #13, #24, #29; pulled after 8 outs (75 pitches, 14 BF, 5.36 P/PA) |
| 8 | Drew Rasmussen pitcher_hits_allowed under 4.5 | 8 | 0.5791 (Medium) | bet | model 59%, market 55%, hist 64% | variance | model bias | root leg of a 2-leg script loss: #8, #28; line: 18 outs, 25 BF, 91 pitches, 8 H, 0 BB, 7 K, 2 ER |
| 9 | Foster Griffin pitcher_outs over 12.5 | 12 | 0.6106 (Medium) | lean | model 59%, market 54%, hist 90% | variance | opportunity | line: 12 outs, 18 BF, 63 pitches, 5 H, 0 BB, 3 K, 2 ER; closest possible loss (missed by the minimum) |
| 11 | Victor Mesa Jr. batter_walks over 0.5 | 0 | 0.2656 (Low) | lean | model 30% (against), market 22% (against) | variance | variance | we priced this side at 27%: losing was the more likely outcome; 4 PA from the 5 slot; opposing starter Foster Griffin went 12 outs / 2 ER; closest possible loss (missed by the minimum) |
| 12 | Josh Allen rush_yds under 36.5 | 121.0 | 0.5288 (Low) | user_entry | model 54%, market 50% (against), hist 75% | variance | variance |  |
| 13 | Yoshinobu Yamamoto pitcher_earned_runs under 1.5 | 3 | 0.4715 (Low) | user_entry | market 46% (against), hist 52% | correlated | correlated | same game script as #6 (opportunity); own read: variance; we priced this side at 47%: losing was the more likely outcome; line: 8 outs, 14 BF, 75 pitches, 4 H, 2 BB, 1 K, 3 ER |
| 14 | divine cs_kills_m12 under 29.5 | 32 | 0.6356 (High) | bet | model 65%, hist 67% | variance | model bias | root leg of a 2-leg script loss: #14, #15 |
| 15 | lash cs_headshots_m12 over 10.5 | 6 | 0.6302 (Medium) | lean | model 64%, hist 80% | correlated | correlated | same game script as #14 (variance); own read: variance |
| 17 | jared cs_headshots_m12 under 14.5 | 17 | 0.6281 (High) | bet | model 61%, hist 80% | variance | variance |  |
| 22 | Logan Henderson pitcher_walks under 1.5 | 2 | 0.588 (Medium) | lean | model 60%, market 54%, hist 74% | variance | variance | line: 12 outs, 18 BF, 64 pitches, 3 H, 2 BB, 2 K, 2 ER; closest possible loss (missed by the minimum) |
| 24 | Yoshinobu Yamamoto pitcher_pitches over 93.5 | 75 | 0.602 (Medium) | lean | model 60%, hist 66% | correlated | correlated | same game script as #6 (opportunity); own read: opportunity; pulled after 8 outs (75 pitches, 14 BF, 5.36 P/PA) |
| 28 | Drew Rasmussen pitcher_earned_runs under 1.5 | 2 | 0.528 (Low) | pass | model 54%, market 50%, hist 58% | correlated | correlated | same game script as #8 (variance); own read: variance; logged as a PASS: no money on it; reviewed for calibration; line: 18 outs, 25 BF, 91 pitches, 8 H, 0 BB, 7 K, 2 ER; closest possible loss (missed by the minimum) |
| 29 | Christian Yelich batter_hrr under 1.5 | 4 | 0.603 (Medium) | lean | model 64%, market 59%, hist 52% | correlated | correlated | same game script as #6 (opportunity); own read: variance; 5 PA from the 5 slot; opposing starter Yoshinobu Yamamoto went 8 outs / 3 ER; 3 of 4 H+R+RBI came off the starter, 1 off the bullpen |
| 31 | Jo Adell batter_hrr under 1.5 | 3 | 0.573 (Medium) | lean | model 59%, market 57%, hist 52% | variance | model bias | 5 PA from the 4 slot; opposing starter Drew Rasmussen went 18 outs / 2 ER; 0 of 3 H+R+RBI came off the starter, 3 off the bullpen (the bullpen part alone beat the line: not just the starter's fault) |
| 32 | José Ramírez batter_hrr under 1.5 | 6 | 0.57 (Medium) | lean | model 59%, market 56%, hist 52% | variance | model bias | 5 PA from the 2 slot; opposing starter Drew Rasmussen went 18 outs / 2 ER; 1 of 6 H+R+RBI came off the starter, 5 off the bullpen (the bullpen part alone beat the line: not just the starter's fault) |
| 33 | Brice Turang batter_hrr under 1.5 | 6 | 0.553 (Low) | pass | model 58%, market 57%, hist 43% (against) | variance | variance | logged as a PASS: no money on it; reviewed for calibration; 5 PA from the 2 slot; opposing starter Yoshinobu Yamamoto went 8 outs / 3 ER; 3 of 6 H+R+RBI came off the starter, 3 off the bullpen (the bullpen part alone beat the line: not just the starter's fault) |
| 36 | Mookie Betts batter_hrr under 1.5 | 2 | 0.5146 (Low) | pass | model 57%, market 52%, hist 55% | variance | variance | logged as a PASS: no money on it; reviewed for calibration; 4 PA from the 1 slot; opposing starter Logan Henderson went 12 outs / 2 ER; 2 of 2 H+R+RBI came off the starter, 0 off the bullpen; closest possible loss (missed by the minimum) |
| 41 | David Hamilton batter_hrr under 1.5 | 5 | 0.6837 (High) | lean | model 76%, hist 65% | variance | model bias | 4 PA from the 9 slot; opposing starter Yoshinobu Yamamoto went 8 outs / 3 ER; 2 of 5 H+R+RBI came off the starter, 3 off the bullpen (the bullpen part alone beat the line: not just the starter's fault) |

Lessons:
- #1: Lost by the minimum (4 SOG on 19.7 TOI, normal ice time). Minnesota trailed and pushed shots late.
- #2: Same Minnesota game script as #1. Was a pass at 49%.
- #6: Pulled after 8 outs (75 pitches, 14 BF, 5.4 pitches per batter). Our 69% leaned on 18+ outs in 26 of 29 regular-season starts; playoff hooks are quicker. Fixed by L17 (halve postseason leash history, cap starter-length props at Medium).
- #8: 8 hits on 25 BF with 7 K and 0 BB: balls in play fell in. Exactly the L18 case (hits-allowed unders, contact lineup), written mid-game; now capped at Medium.
- #9: Pulled at 12 outs after only 63 pitches: playoff leash again (L17), same cause as Yamamoto #6.
- #11: Priced at 27%; a long-odds lean that didn't land. No change.
- #12: Allen ran for 121 yards. QB rushing has a fat right tail; a 54% under is a coin flip and doesn't belong in a 5x entry.
- #13: Same script as #6. Process miss: this entry leg was priced at 47% (we had the over at 55%). Every entry leg must be priced and clear break-even before submitting (L20, edge card).
- #14: LP won maps 1-2 (13-5, 13-11) and divine had 32 kills, 1.0 per round in the stomp map. The model uses average map-win KPR; a star's kill rate in blowouts runs higher (L21).
- #15: Same LP-sweep script as #14 (ex-Keyd lost both maps).
- #17: jared hit 14 headshots on 17 kills on Ancient (82%), far above his ~55%. HS% spike, not a model input failure.
- #22: Lost by the minimum: 2 BB in 18 BF. He had walked 3 in each of his previous 2 starts; we noted it but the model doesn't weight recent walk rate. Watch for a repeat before changing the model.
- #24: Same script as #6, and there was no sportsbook price to check it.
- #28: Same Rasmussen game as #8; was a pass.
- #29: 3 of his 4 H+R+RBI came off Yamamoto (2-RBI single in the 3rd). Hitter unders against a starter are a bet on that starter (L16).
- #31: All 3 of Adell's H+R+RBI came off the bullpen (2-RBI double in the 9th). Hitter unders lose on late bullpen innings the model treats as average (L22).
- #32: 5 of Ramirez's 6 H+R+RBI came off the bullpen in the 8th-9th. Second bullpen loss in this segment tonight (L22).
- #33: Correct pass: his history leaned over (57%). Half his production came off the bullpen.
- #36: Correct pass. Lost by the minimum (walk and run in the 1st, single in the 3rd).
- #41: Rated High with no sportsbook price, on a market where our model runs about 7.6 points toward unders and needs a -0.31 logit fix. 9-hole hitter reached 4 of 4; 3 of his 5 H+R+RBI came off the bullpen, so it wasn't the Yamamoto script. Now capped at Medium without a market (L19).

Detail from the feeds:
- #1 Kirill Kaprizov: toi=19.7, sog=4, shifts=18, pp_goals=0, score=2-4
- #2 Ryan Hartman: toi=15.3, sog=2, shifts=18, pp_goals=0, score=2-4
- #6 Yoshinobu Yamamoto: outs=8, bf=14, pitches=75, h=4, er=3, bb=2, k=1, p_per_pa=5.36
- #8 Drew Rasmussen: outs=18, bf=25, pitches=91, h=8, er=2, bb=0, k=7, p_per_pa=3.64
- #9 Foster Griffin: outs=12, bf=18, pitches=63, h=5, er=2, bb=0, k=3, p_per_pa=3.5
- #11 Victor Mesa Jr.: inn 1 vs Griffin: Single; inn 3 vs Griffin: Strikeout; inn 6 vs Cantillo: Bunt Pop Out; inn 8 vs Sabrowski: Strikeout
- #13 Yoshinobu Yamamoto: outs=8, bf=14, pitches=75, h=4, er=3, bb=2, k=1, p_per_pa=5.36
- #14 divine: de_dust2: 18 rds, W, 18 K / 7 HS; de_inferno: 24 rds, W, 14 K / 6 HS
- #15 lash: de_dust2: 18 rds, L, 11 K / 2 HS; de_inferno: 24 rds, L, 14 K / 4 HS
- #17 jared: de_ancient: 18 rds, W, 17 K / 14 HS; de_nuke: 18 rds, W, 8 K / 3 HS
- #22 Logan Henderson: outs=12, bf=18, pitches=64, h=3, er=2, bb=2, k=2, p_per_pa=3.56
- #24 Yoshinobu Yamamoto: outs=8, bf=14, pitches=75, h=4, er=3, bb=2, k=1, p_per_pa=5.36
- #28 Drew Rasmussen: outs=18, bf=25, pitches=91, h=8, er=2, bb=0, k=7, p_per_pa=3.64
- #29 Christian Yelich: inn 1 vs Yamamoto: Groundout; inn 3 vs Yamamoto: Single, 2 RBI; inn 5 vs Bubic: Single; inn 6 vs Scott: Strikeout; inn 8 vs Wrobleski: Lineout
- #31 Jo Adell: inn 1 vs Rasmussen: Groundout; inn 3 vs Rasmussen: Groundout; inn 6 vs Rasmussen: Strikeout; inn 8 vs Wells: Groundout; inn 9 vs Kelly: Double, 2 RBI
- #32 José Ramírez: inn 1 vs Rasmussen: Single; inn 3 vs Rasmussen: Flyout; inn 5 vs Rasmussen: Strikeout; inn 8 vs Wells: Single; scored inn 8 (bullpen); inn 9 vs Sulser: Single, 1 RBI; scored inn 9 (bullpen)
- #33 Brice Turang: inn 1 vs Yamamoto: Double; scored inn 1 (starter); inn 3 vs Yamamoto: Walk; scored inn 3 (starter); inn 5 vs Bubic: Strikeout; inn 6 vs Stewart: Intent Walk; inn 8 vs Henriquez: Single, 1 RBI; scored inn 8 (bullpen)
- #36 Mookie Betts: inn 1 vs Henderson: Walk; scored inn 1 (starter); inn 3 vs Henderson: Single; inn 5 vs May: Groundout; inn 8 vs Uribe: Strikeout
- #41 David Hamilton: inn 3 vs Yamamoto: Single; scored inn 3 (starter); inn 4 vs Sasaki: Forceout; inn 6 vs Stewart: Hit By Pitch; scored inn 6 (bullpen); inn 8 vs Henriquez: Single; scored inn 8 (bullpen)
