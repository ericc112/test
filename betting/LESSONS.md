# Lessons (binding checklist rules)

Each lesson came from a real mistake or near-miss. Before publishing a number, check every rule. `python -m edge learn` appends auto-learned items at the bottom.

| # | What happened (2026-10-12) | Root cause | Rule now enforced |
|---|---|---|---|
| L1 | Traded hitters (Adell, Lowe, Bailey, Hicks, Mateo) showed one team's season stats | Stats feed returned per-team splits; the last one overwrote the season total | Use combined-team totals only (team = none); check PA sums |
| L2 | Prop over/under sides were assumed from list order | Feed has no side label | Verify the side against the "N+" milestone price before using any prop |
| L3 | sml showed a 100% probability | Kill share divided by team kills on maps he didn't play | Rates only over games/maps the player played. Any p > 95% or < 5% is a bug until proven otherwise |
| L4 | Recommended Bo Nix to Squad Ride for rushing upside; the contest scored **passing yards** | Didn't read what the contest scores | Confirm the scored stat, line type, push rules and multipliers before choosing players |
| L5 | Hartman under (role cut) was recommended, then line projections showed him at 2C/PP2 | Role-change thesis without lineup confirmation | Role-change edges stay LEAN until lines, batting order or inactives confirm them |
| L6 | Many NHL/MLB props showed 9–12% "edges" against DraftKings | Model error read as edge; Gritsyuk's ice-time demotion was already priced | Halving test: an edge must survive being shrunk halfway to the market |
| L7 | Hitter model ran +3.6 pts above market on hits overs across the board | Postseason bullpens and run environment not modeled | Measure model-vs-market bias per market type every scan; apply `model_bias_logit` |
| L8 | CS2 ex-Keyd overs (raw) flipped to unders after opponent adjustment | Raw stats came against weak opponents | Raw-vs-adjusted test: pass when they disagree on the side |
| L9 | User asked "why the favorite's player under?" Map winner effect was under-modeled at first | Team kills/round differ by map result (~3.9 winner vs ~2.9 loser) | Simulate map/game winners explicitly; show conditional hit rates by result |
| L10 | PrizePicks "last 5" chart (3/5 over) suggested More on 1st-inning pitches; full season was 9/19 | Recency-cherry-picked display | Always use full season plus simulation; app charts are not evidence |
| L11 | App showed 5:00 PM for a game MLB lists at 8:00 PM ET | App time zone/display error | Take lock time from the official schedule |
| L12 | A $100 entry was built on a $239 balance (42%) | No stake check in the flow | Flag any entry > 2% of bankroll before discussing picks |
| L13 | Griffin outs 12.5 vs 13.5 were treated as meaningfully different | Exits cluster at inning boundaries | Value alt lines by the mass at exact values (13 outs: 1 of 31 starts) |
| L14 | Conflicting odds in search summaries (LAD −110/MIL −102 at one source) | Summaries/pages can be wrong or stale | Use primary feeds for prices; record pull time |
| L15 | Henderson K under 5.5 was offered at ~55% while his history said over in 12 of 18 starts | History source not checked | Three-source agreement rule: model, market and history must agree for Medium/High |
| L16 | Yamamoto was pulled after 2.2 IP / 75 pitches; one blow-up sank four legs (his outs over, pitches over and ER under, plus Yelich's H+R+RBI under: 3 of his 4 came off Yamamoto) | Correlation was checked per pair, never across the whole card | Cap total exposure to any single game script (e.g. "starter dominates") at 2% of bankroll across all entries; list each card's scripts before adding legs |
| L17 | Yamamoto outs over rated ~69% partly on 18+ outs in 26/29 regular-season starts; in the playoffs the Dodgers hooked him at 75 pitches | Regular-season leash history overstates playoff leash (deep, rested bullpens; must-win games) | In the postseason, shrink outs/pitch-count history halfway toward the market and cap starter-length props at Medium. Second case 2026-10-12: Griffin pulled at 12 outs on 63 pitches. In hit-rate mode, no postseason starter outs/pitches overs at all |
| L18 | Rasmussen hits-allowed U4.5 (~59%, Medium) gave up 4 hits to the first 7 batters vs a low-strikeout Cleveland lineup | Hits model used his overall H/BF with a light opponent tweak; ignored that low-K opponents put more balls in play; single-game hits are BABIP-luck heavy | Model hits allowed as BF × (1 − K% − BB%) × hit-rate-on-contact with opponent contact rate; cap hits-allowed unders at Medium and never play them vs bottom-third-K% lineups in hit-rate mode |
| L19 | David Hamilton H+R+RBI U1.5 was rated High (68%) with no sportsbook price; he reached base 4 of 4 and 3 of his 5 came off the bullpen | Our H+R+RBI model runs ~7.6 pts toward unders (needs a -0.31 logit fix), and with no market nothing checked it | A segment whose model needs a correction of 0.25 logit or more can't be High without a sportsbook price (enforced in `blend.py`) |
| L20 | Yamamoto ER U1.5 sat in a $50 Boom entry while we priced that side at 47% (we had the over at 55%) | Entry legs weren't run through the model before submitting | Price every leg of an entry before it's submitted; `python -m edge card` flags any leg that is unpriced or under the entry's break-even |
| L21 | CS2 favourite-player kill unders lost in stomps: divine U29.5 had 32 (LP 13-5, 13-11), SkulL U30.5 had 32 and ju1ces U30.5 had 35 (Rooster 13-3, 13-6 over Fruju) | The model uses a player's average kills per round in map wins; in blowouts the winning side's stars frag closer to 1 per round, which outweighs the shorter maps | When a team is 65%+ per map, its players' kill unders are capped at Medium and never go in hit-rate entries; headshot unders survived (SkulL HS U15.5 won) because HS% doesn't rise in stomps |
| L22 | H+R+RBI unders lost on late bullpen innings: Ramirez 5 of 6 off the bullpen, Adell 3 of 3 (2-RBI double in the 9th), Turang and Hamilton earlier | The hitter model treats late relief innings as average; postseason middle relief and blowout arms gave up most of the damage | Segment is capped at Medium by `edge learn` (50% vs 57% predicted over 12); no H+R+RBI unders in hit-rate entries until it recovers |
| L23 | Cuzz U10.5 (LoL maps 1-3 kills) was labelled High with history "80% of 40"; counted by series it was 13 of 20 (65%), which drops it to Medium | History was counted per game (or from simulated blocks), not at the unit the prop settles on | Count history at the prop's own unit: series totals for "maps 1-3" props, maps 1-2 totals for CS2, games for single-game props. Never per-game rows for a multi-game prop |
| L24 | In one night: Cuzz and Tangyuan published as High on per-game history, a model number mistyped into a blend (0.78 for 0.728), malbsMd U32 recommended when PrizePicks only offered the over, labels left stale after the weights changed | Picks went out on a single pass, with numbers copied by hand and nothing re-derived | Every pick passes `edge verify` before it is named: recompute, recount from raw data at the prop's unit, re-price on current odds, line offered, lesson rules, correlation. NOT VERIFIED means not published |
| L25 | CS2 maps 1-2 kill unders hit 7 of 20 (35%) against 59% predicted over 2026-10-12/13. One overtime map (Ancient, 30 rounds) sank six unders at once; three losses were tagged `model bias` | The model treats overtime as rare, and it leans on kill-per-round rates that run low for players who are good in close maps | The segment is on the AVOID list and capped at Medium. No CS2 kill unders until the model prices P(overtime) × 6+ extra rounds explicitly and a fresh 20-bet sample lands within 5 pts of prediction |
| L26 | A tout's post (2026-11-02 MNF) showed "50,000-run" sim averages within a few yards of the box score and a ✅ on every pick, including 76% and 71% on WR overs | A list of post-game winners is not a track record. It hides the losses and the number of picks; one game's result is mostly noise (receiving yards have an sd of ~35); 50,000 runs shrink simulation error, not model error. Our own 50k sim, backtested on 5,354 DraftKings closing props, missed by more than the line and showed no edge alone | Judge a model only by calibration and Brier against closing lines over hundreds of props (`edge nfl --backtest`, `edge report`). Never quote a single game's hits as accuracy. Any side above ~60% against a fair DraftKings line is a bug or missing news until a price confirms it |
| L27 | A tout's NBA write-up (2026-11-04, Keldon Johnson o3.5 reb) rested on 7/7 this season, 5/5 vs DAL, 6+ in 4 of the last 5, and "Dallas allows 43.1 rebounds" | Hit rates against tonight's line are already in the line. Tested on 2,330 DraftKings lines with prices (2026-27): season and last-5 hit rates carry no weight beyond the no-vig price (−0.08 ± 0.11, −0.06 ± 0.11); players over in 80–100% of their last 5 went over 39% (84 lines) vs 50% priced. His 5/5 vs DAL was 8.8 reb per 36, his normal 8.7. Dallas's 43.1 was 20th of 30, below the league's 44.2 | Never cite a hit rate, streak or head-to-head record as a reason for a side. Read head-to-head as per-36 against his own rate (the Sim Lab research card does), and the opponent's allowed numbers with their rank. Only head-to-head improved projections in the fair test (~0.1%, already in the sim via `nba_research.H2H_COEF`) |
| L28 | Nov 4, first graded NBA night: 266 legs hit 45.9% vs 63.3% predicted. Bench overs lost on minutes (Keldon Johnson 19 min vs 25 projected, Sensabaugh 12 vs 17, Beringer 13 vs 25) and starter unders lost on minutes (Derrick White 36 vs 25, SGA 35 vs 31.5). Across the board v1 projected starters 2.8 min short and the bench 2.1 long; 74 of 134 pass losses and 6 of 10 published losses trace to it | v1's minutes exponent 0.8 moved minutes from starters to the bench (found in Fix 1, still published); Beringer's also took minutes freed by Anthony Edwards that went to wings, not to a backup center | v2 (exponent 1.0) promoted 2026-11-05 on 848 graded shadow legs (log loss 0.7121 → 0.6945, label gap 11.6 → 4.4 pts). `edge verify` WARNs when an over is projected 3+ min above his last-5 minutes or an under 3+ below (`minutes` check): such a pick rests on the minutes projection, not his rate. Minutes freed by an absence should go to the same position (open model work) |
| L29 | Isaiah Collier (3 min) and Jaylin Williams (out) had their PrizePicks lines pulled before tip; Collier's lean still graded as a loss | A pulled or moved line before tip is role or injury news the box scores don't show yet | When `verify` reports a line pulled from the board, withdraw the leg and treat the player's other legs in that game as unconfirmed until the injury report or lineup confirms him |
| L30 | User rule (2026-11-06), for tennis: "only evaluate picks based off aspects that make a difference" — a tennis player's last 5 came against different opponents. NBA, NFL and NHL are excluded at the user's direction ("it matters for basketball"; "revert everything except for tennis"): their lists keep this season, last 5 / last 3, head-to-head, matchup, usage and ice-time reasons and the history-only list, with L27's test result shown beside them. The rule below applies to tennis. The lists still showed season / last-5 hit rates, head-to-head records, opponent allowances and usage, and the most-likely gate dropped legs on them: on the Nov 6 NBA board 117 of 127 dropped legs were dropped only for those | Tested twice. NBA (L27): hit rates and streaks add nothing beyond the price; recent form, opponent allowances and positional allowances add nothing beyond the simulation. Tennis (742 walk-forward matches, line at the simulation's median, fit on one half and scored on the other): recent record +0.02 ± 0.08, last 5 −0.09 ± 0.08, head-to-head (64 matches) −0.36 ± 0.26, average games +0.08 ± 0.08 for total games, all worse out of sample; games won and match winner the same (earlier win rate +0.22 ± 0.11 but unstable out of sample) | A reason counts only if it is a tested input or a real risk: the most likely game, the simulation's median, the sportsbook's price, availability, role and sample flags. Hit rates, streaks, head-to-head records, opponent allowances and usage summaries are never shown as reasons and never drop a leg; there is no history-only list. A new factor (fatigue, opponent-adjusted form, surface type) earns a place only by improving the walk-forward test |
| L31 | Tennis factors 1-3 (2026-11-06): does opponent strength, recent form, fatigue, indoor/outdoor or handedness make the simulation better? Tested walk-forward on the TennisMyLife match database (91,679 matches; tuned Jan 2025 - Aug 2026, scored Sep - Nov 2026) and Tennis Explorer closing odds | Opponent-adjusted serve/return ratings: winner log loss ATP 0.669 -> 0.640 (accuracy 59% -> 65%), WTA 0.666 -> 0.657. The market's winner price beats every model input (ATP 0.608; model and Elo add nothing beyond it: weights -0.03, -0.12 vs 1.22) and, used as the simulation's winner, improves ATP games-won lines 0.686 -> 0.673 (not WTA, 350 matches). Total games at a median line stayed at a coin flip (0.692-0.698) for every version. Heavier recency (half-life 180 days) was worse than 1-2 years; Elo helped only without a market; fatigue (minutes at the event), indoor and handedness made no reliable difference | Tennis ratings are opponent-adjusted; ATP games won and totals take the market's winner price when listed; no fatigue, indoor, handedness or recent-form terms. A tennis total without Dabble's price stays Low: nothing tested predicts it beyond the line |
| L32 | User audit of Collin Murray-Boyles (2026-11-06): the card printed High and "verified" while the simulation and market were 10+ points apart, tonight's tilt in that stat had no logged cause, his minutes weren't confirmed, a 14.5 line 2+ points off DraftKings' was priced from one book, and the history block listed season, last-5 and H2H hit rates as three separate reasons | High meant "the blended number cleared 62%", not "the sources agree"; the display showed the pricer's label instead of the gate's, and a PrizePicks line far from the book's was converted through one book with no second look | NBA High = agreement: a market price, simulation and market within 5 points, tilt in limits or explained, minutes confirmed (L28), and a line 2+ points from DraftKings' confirmed by a second book. Any miss holds the leg at Medium and the card shows why. `verify` FAILs a gap line with no agreeing second book. History is one minutes-weighted line (season, last-5 average, H2H only at similar minutes). Shrinking to the market on disagreement runs as shadow v3 |
| L33 | User (2026-11-07): "you're only looking at the numbers... you need to watch and study" how each player plays | The tennis model knew each player as two numbers (serve and return points won), so a WTA 125 regular could read as a 67% favourite with nothing on the card about who she is or how her game meets the opponent's | Every simulated match carries a scouting card per player (edge/tennis_scout.py): style from the Match Charting Project (shot-by-shot human-charted matches: rally length, net, wings, slice, serve and return) and every match's serve/return/pressure stats, percentiles against the tour's current top 150, opponent-adjusted serve and return, the level the numbers came from, and factual matchup notes. Style enters the probability only when a walk-forward test shows it adds to the ratings: tested 2026-11-07 (data/tennis_bt/style_test.json): ATP small but real (big servers vs strong first-serve returners), WTA none, charted terms nothing extra: context only |
| L34 | User (2026-11-11): every player's breakdown should show serve, return, second serve, second-serve return, break points and tiebreaks, and the winner should consider surface, form against who they beat, margin, trend, fatigue and rest, retirements and layoffs, head-to-head, event history, handedness, pressure stats, first serves, aces and double faults, altitude, weather, ball type, court speed, travel, motivation and crowd | The card listed a stat only when it stood out (top or bottom quarter of the top 150), so most players showed few of those lines; none of the form, schedule or head-to-head factors had been tested on the match winner beyond Elo, fatigue at the event, indoor and handedness (L31) | Cards always show twelve core lines with percentiles and sample sizes (small samples flagged as noise), plus surface record, margin, trend, last 10 and who they came against, schedule and fatigue, retirements and layoffs, event history, comebacks and the head-to-head. Walk-forward winner test (data/tennis_bt/winner_factors.json, fit Jan 2025 - Aug 2026, scored Sep - Nov 2026): ATP ratings 0.638 -> 0.624 with Elo, form vs expected, matches in 14 days (+), minutes at the event (-), layoff, head-to-head; WTA no gain (367 matches). Against the betting price on 1,892 ATP matches: price 0.606, factor model 0.624, price + factors 0.612 (worse): the price already holds them. ATP default stays the price; the factor model ran in shadow and was promoted on 2026-11-27 (415 graded matches, 16 days: log loss 0.638 vs 0.644, calibration gap 2.7 vs 5.7 pts) to replace the ratings-only number; rollback `python -m edge.tennis_winner_factors rollback`. Altitude, weather, ball type, court speed, injuries beyond recorded retirements, travel, motivation and crowd have no reliable data here and are not used |
| L35 | Nov 9-11: Ivica Zubac (projected 11 and 17 minutes, played 28 and 31) and Jarrett Allen (projected 20, played 32) lost unders on minutes; both had a 7-minute game in their last 5 | The minutes projection follows the last 5, so one short game (early exit, foul trouble, a blowout) pulled each starter 4-5 minutes under his season average; the L28 check compares with the last-5 average, which the same short game also drags down, so it stayed quiet. Starter unders projected 2+ below the season with a sub-12-minute game in the last 5 went 4-6 (Nov 5-11), the rest 68-48 | `verify` WARNs "minutes outlier" when an under is projected 3+ minutes below his season average and his last 5 hold a game under 12 minutes; the warning shows next to the pick. It doesn't change the probability or the label: at 30 graded legs, decide whether such legs come off the published lists. Hartenstein (Chet Holmgren out) and Kalkbrenner (backup center out) are the other open case: minutes freed by a frontcourt absence (L28's open model work) |
| L36 | Daily review 2026-11-28: 14 of Friday's NBA losses were unders where the player played 5-13 minutes more than projected (Flagg 42 vs 29, H. Jones 34 vs 22, Marshall 31 vs 21, Missi 31 vs 22, K. Murray 29 vs 20) | Box scores for every graded NBA leg since Nov 4 (2,310 legs, ESPN): on unders the player's actual minutes ran +2.5 above projection under v2 (Nov 4-7, 507 legs) and +2.2 under v3 (Nov 8-27, 1,121 legs); on overs -1.7 (v2) and +0.4 (v3). The gap is not explained by recent minutes (correlation 0.06 with last-5 minus projection, 218 legs). So it is selection on minutes error, present in both versions, not a v3 bug: an under looks good when the minutes projection is low, and low projections are where it is most often wrong | No live change (user's shadow rule). The fix to test in shadow is a minutes-selection correction or a stronger shrink to DraftKings when the simulation and the price disagree (v3 legs: simulation 10+ pts above the price won 44.4% vs 51.7% predicted, 198 legs). Until then the L28 and L35 minutes WARNs stay display-only. Rolling back to v2 would not remove it. Nov 28 added 11 more NBA unders lost on minutes (Tre Jones 36 vs 20, Rollins 38 vs 30, Zubac 34 vs 26, Hield 32 vs 25) and the same pattern in NHL ice time on unders (Girgensons 17:55 vs 13.3 and Barbashev 17:18 vs 13.2 on hits unders, Crosby 22:00 vs 18.7 on a time-on-ice under): include NHL in the shadow test. Dec 3: two more nba:pts:under losses on minutes (Tre Johnson 24 vs 12.6 with the L35 WARN showing, Hield 30 vs 24.9) and one NHL sog under on ice time (Will Smith 18:52 vs 14.9); the last 50 published NBA Medium and High legs (Nov 20 to Dec 2) went 21-29 against 58% predicted, 43 of them unders: the back-check drift WARN now shows on every NBA leg Dec 4: four more unders on minutes in SA @ DAL and PHI @ ATL (P.J. Washington 39 vs 26.1, Gafford 33 vs 23, Fox 34 vs 25.8, Edgecombe 36 vs 28); all were passes, none published Dec 5: six more NBA unders lost on minutes, two of them published: Ausar Thompson (model list, 35 vs 27.9) and Ja Morant (history list, 33 vs 21.4, with the L28 minutes WARN showing); passes Pritchard 33 vs 25.5, Cam Spencer 32 vs 24.6, Paul George 34 vs 28.2. Dec 6: eight NBA unders lost on minutes, four of them published: Dieng (model list, 26 vs 13.5, L28 WARN showing), DeRozan (history, 30 vs 16.4, L35 WARN showing), Sensabaugh (history, 34 vs 26.0) and Bitadze (history pts under, 29 vs 19.5); passes Watson 31 vs 25.9, Franz Wagner 37 vs 30.4, Kenrich Williams 27 vs 21.3, Achiuwa 30 vs 18.7. Dec 7: one under lost on minutes (Oubre, a pass, 32 vs 23.3). Dec 8: Pritchard (published history pa under, 33 vs 27.6) and Cam Spencer pr (pass, 37 vs 28.6). Dec 10 (NBA unders 37-39 on the night): four unders flipped on minutes and were tagged role/lineup, one published: Shamet (most-likely list, 35 vs 26.4, with the L28 WARN showing); passes Okoro 34 vs 21.3, Herro 38 vs 30.3, Maluach 28 vs 20.6. Eight more unders ran 5-9 minutes over projection but would have lost at projected minutes too (McCain, published most-likely, 34 vs 26.3; Brown Jr., Brooks, Jaquez, K. Murray, Grimes, Acuff) and one NHL shots under on ice time (McTavish 20:24 vs 15.1). Dec 12: two unders flipped on minutes and were tagged role/lineup, both passes (Diabaté 30 vs 23.9, Mobley 36 vs 24.4); Bane (+4.7) and Gobert (+4.9) ran just under the 5-minute mark; published B. Miller (most-likely list, 36 vs 28.9) and passes M. Bridges, Hyland and Lendeborg ran 6-9 minutes over but would have lost at projected minutes too. The five legs that showed the L28 minutes WARN went 4-0 with one void (Harden, Embiid, Watson, Peterson won; Tyson did not play) Dec 13: seven legs flipped on minutes and were tagged role/lineup, three published: Nembhard (model list, 38 vs 30.3), Tolu Smith (history, 21 vs 12.0) and D. Robinson r+a (most-likely list, 32 vs 26.8); passes Durant 38 vs 29.6, Queen 28 vs 18.6 and Ingram 41 vs 32.1 (withdrawn before publishing), and one over the other way (Saddiq Bey, history, 16 vs 24.8). Buzelis (most-likely reb under, 37 vs 25.1) ran 11.9 minutes over and lost, but would have lost at projected minutes too Dec 14: seven more legs flipped on minutes and were tagged role/lineup, three published: Draymond Green (most-likely list, 32 vs 20.1, with the L28 WARN showing), Marcus Smart (history, 33 vs 23.9 with Sengun questionable) and Okongwu (model list, an over, 28 vs 34.1 in an 18-point loss, L28 WARN showing); passes Caleb Martin 28 vs 20.5, Klay Thompson 28 vs 22.0, Giddey 30 vs 23.3 and Zion 34 vs 26.9. Published Okoro (most-likely, 27 vs 20.4, L28 WARN) and Ament (history, 32 vs 22.0) ran 6-10 minutes over but would have lost at projected minutes too. The eight published legs with the L28 WARN went 4-4 Dec 15: Jayson Kent played 26 min vs 11.4 projected (he had played 26 in his previous game and Holiday and Hansen were ruled out that day); all three of his published unders lost (most-likely reb, history pra, model pts), tagged role/lineup and correlated. The L28 WARN did not fire because his last-5 average (12.4 min) hid the most recent game; the reply flagged it by hand. Sam Merrill (pass, 30 vs 21.8) also flipped Dec 16: seven unders ran 5+ minutes over projection and five flipped (tagged role/lineup): Jalen Green (most-likely pts, 29 vs 22.5) and Buzelis (most-likely pts, 28 vs 22.9), both with the L28 WARN showing; passes Wagler 26 vs 18.3 (bench minutes in a 23-point loss), Kris Murray 31 vs 24.8 and LaMelo Ball 39 vs 29.4 (Hyland ruled out after pricing). Merrill (30 vs 23.6, a second straight night) and Dosunmu (42 vs 32.9) ran over but would have lost at projected minutes too. Overs went the other way in three blowouts (L42). |
| L37 | Daily review 2026-12-02: the NHL most-likely list published eight Washington plus/minus unders (Wilson, Hutson, Dubois, Tuch, Protas, St. Ivany, Roy, Fehervary) and all eight lost when Washington won 3-0 | Teammates' plus/minus moves together: one shutout decides every leg. The list kept every leg that passed its reasons (per_game 99), and the correlation WARN only said 'one leg per script'. Plus/minus unders are 37-22 overall (62.7% vs 57.6% predicted), so the legs were not bad one by one; the list just stacked one outcome eight times | NHL lists keep one plus/minus leg per team and side in a game (edge/nhl_pp.py _same_pm). Probabilities and labels are unchanged; other stats and the other team's legs are untouched |
| L38 | Auto prompts 2026-12-05: two nhl:nhl_toi:over losses tagged role/lineup (Schaefer 23:57 vs 27.6 projected, Fantilli 15:02 vs 21.0 with 9:39 at even strength) and two nhl:nhl_sog:under (O'Connor, Will Smith 18:52 vs 14.9) | Checked against the segment, not just the two losses: NHL time-on-ice overs are 25-20 (55.6% vs 48.5% predicted, 45 legs) and actual ice time runs 0.5 min below projection on average, so the overs are not over-priced; both role losses were in-game usage cuts with no pre-game signal in the lineup or the box score. The shots-under pair is the L36 ice-time pattern (ice time above projection on unders) | No checklist change for time-on-ice overs: there is nothing to check before the game that would have flagged them; re-check at four role/lineup losses in the segment. Shots unders stay in the L36 shadow test (NHL included) Auto prompt 2026-12-18: two nhl:nhl_toi:under losses tagged role/lineup (Crosby 22:00 vs 18.7 projected on Nov 28, Adam Fox 26:18 vs 21.8 with 5:57 on the power play on Dec 16). Checked against the segment: time-on-ice unders are 36-22 (62.1% vs 54.0% predicted, 58 legs, all without a book line) and actual ice time runs 0.1 min below projection on average, so the unders are under-priced, not over-priced; both losses were in-game usage spikes. No checklist change; re-check at four role/lineup losses in the segment. |
| L39 | Auto prompt 2026-12-07: two nhl:nhl_sog:over losses tagged role/lineup (Slavin 17:54 vs 22.1 projected in a 5-0 CAR win, 0 shots, priced 48%; Hayton 10:27 vs 15.1 in a 4-1 UTA loss, 1 shot on 1.5) | Checked against the segment: NHL shots overs are 72-82 (46.8% vs 49.6% predicted, 154 legs), 2.8 points over-confident; 18 of the 20 tagged losses were variance. Both role losses were ice time cut in a lopsided score, which is not known before the game | No checklist change: nothing pre-game would have flagged them. Re-check at four role/lineup losses in the segment, and look then at whether the simulation's blowout ice time is too generous on overs |
| L40 | Auto prompt 2026-12-09: six nhl:nhl_points:over losses tagged model bias on Dec 8 (Geekie, Hall, Stankoven, Konecny, Kakko, LaCombe), every one priced 58-61% while the simulation (40-54%) and DraftKings (49-53%) were both lower | Checked against every graded leg, not just the night: NHL points overs whose final price sits above both the simulation and DraftKings are 42-42 (50.0%) over 84 legs since Nov 10, against 57.6% predicted and DraftKings' 52.7%; log loss 0.712 vs DraftKings' 0.694. The lift is the learned outcome correction for the segment (+0.37 on Dec 8, +0.31 after Dec 9's learn), fitted per side; the segment's overall 55.6% hides it because the 9 legs not lifted that way went 8-1 | Until a fix wins its shadow test: an NHL points over priced above both its simulation and DraftKings is reported at DraftKings' price, never as Medium in the reply, and never put in an entry; say so next to the leg. The pricing fix (complementary sides, or shrinking the correction toward the market) goes through the shadow rule; do not hand-edit adjustments.json. Dec 10: the three such legs published (Trocheck model list, Podkolzin model list, Kent Johnson history list, all reported at DraftKings' price) lost; the tally is 43-46 (48.3%) over 89 legs against 57.7% predicted and DraftKings' 52.7%. Dec 11's learn capped nhl:nhl_points:over at Medium (9 losses tagged model bias); the cap limits the label, not the price, so this rule still applies. Dec 11: Hall (model list) lost and Horvat (history list) won, both reported at DraftKings' price; the tally is 44-47 (48.4%) over 91 legs against 57.7% predicted and DraftKings' 52.7%. Dec 12: Leonard (history list) lost and Olofsson (history list) won, both reported at DraftKings' price; the tally is 45-48 (48.4%) over 93 legs against 57.6% predicted and DraftKings' 52.6%. Same shape, not yet a rule: NHL plus/minus overs with no book line are priced about 58% off simulations of 37-48% by the learned plus/minus-over correction; they are 3-4 on 7 such legs, and Doughty's Dec 12 loss (model list) is the first tagged model bias. A second tagged loss makes it a rule; Dec 13's learn trimmed that correction 0.387 to 0.336. Dec 13: Knies (model list) and Broberg (model list) both won, reported at DraftKings' price; the tally is 47-48 (49.5%) over 95 legs against 57.6% predicted and DraftKings' 52.6%. No plus/minus overs of that shape were priced Dec 13 Dec 14: Seth Jones (history and model lists) and Michkov (history) won, Marchment (model list) lost, all reported at DraftKings' price; the tally is 49-49 (50.0%) over 98 legs against 57.7% predicted and DraftKings' 52.6% Dec 15: five such legs lost and one won (Seth Jones, Leonard and Kent Johnson published at DraftKings' price; Holloway and Tuch passes; Fox won); the tally is 50-54 (48.1%) over 104 legs against 57.7% predicted and DraftKings' 52.5%. Same mechanism on NHL legs with no book line (graded through Dec 15): where the learned correction moves the price 15+ points away from the simulation, the simulation was closer in both directions: lifted 15+ above it, 4-9 (30.8%) against 51.4% predicted and the simulation's 33.9% (plus/minus overs 0-4); cut 15+ below it, 50-28 (64.1%) against 52.2% predicted and the simulation's 72.0% (time-on-ice overs 15-7, hits unders 10-3). Candidate shadow fix: cap the learned correction on no-book NHL legs (or shrink it toward the simulation) and score it on log loss and label calibration per the shadow rule Dec 16: 1-0 (Schaefer points over, model list, reported at DraftKings' 54%); tally 51-54 (48.6%) over 105 legs vs 57.7% predicted, DraftKings 52.5%. No-book legs through Dec 16: lifted 15+ points above the simulation 5-9 (35.7%) vs 50.6% predicted and 33.0% simulated; cut 15+ below it 50-29 (63.3%) vs 52.4% predicted and 72.1% simulated, so the simulation is still closer in both directions (Celebrini's 21.0 ice-time line went 1-1: the lifted over won, the cut under lost). Dec 17: 1-1 (Cirelli won, reported at DraftKings' 54%; Eberle lost, reported at 48%); tally 52-55 (48.6%) over 107 legs vs 57.7% predicted, DraftKings 52.5%. No-book lifted 15+ above the simulation: 6-10 (37.5%) vs 50.1% predicted, 32.1% simulated (McDavid plus/minus over won, Werenski ice-time over lost at 26:17 vs 27.25); cut 15+ below: 50-29, unchanged. Dec 18: 4-0 (Novak and Slafkovský on the model list, LaCombe and Ehlers on history, all quoted at DraftKings' price); tally 56-55 (50.5%) over 111 legs vs 57.7% predicted, DraftKings 52.6%: still below the label, now level with DraftKings. No-book through Dec 18: lifted 15+ above the simulation 6-11 (35.3%) vs 50.0% predicted, 32.0% simulated (Batherson's assists over lost); cut 15+ below it 54-30 (64.3%) vs 52.4% predicted, 72.0% simulated (Batherson and Sanderson assists unders, Chaffee hits and Dahlin hits won; Aho's ice-time under lost at 22:57 with 5:21 on the power play). |
| L41 | Daily review 2026-12-16: four WTA 125 losses in three matches where the simulation priced a mismatch as near-even: Falkowska games won over 6.5 (simulation had Alexandrova 64% to win, Tennis Explorer 86%), Minnen first set over 8.5 (54% vs about 87% on Dec 13's check) and both Ponchet total-games overs (50% vs 78%) | Every tennis leg since Dec 13 whose match had a simulation-vs-market winner gap of 15+ points went 2-4 (the two wins were Alexandrova's match overs, by the minimum). Against that, the walk-forward test (data/tennis_bt/decision.json, 350 WTA matches) found that anchoring the WTA winner to the market made games-won and totals slightly worse overall, so WTA is priced from the ratings alone; the test did not look at the big-gap subset. Six legs is not proof | Until a shadow test on the big-gap subset says otherwise: when a tennis match's simulated winner probability is 15+ points from Tennis Explorer's de-vigged price (edge.tennis.market_winner), put the gap next to every leg from that match in the reply, never put such a leg in an entry, and say which side the gap leans (an underdog's games-won over or a total-games/first-set over in a market mismatch is likely overstated). No pricing change without the shadow rule; do not hand-edit decision.json Dec 17: Tennis Explorer now answers every page with a 301 redirect to flashscore.com (first seen in pages cached Dec 16 20:46 UTC; the last real page was cached Dec 15 21:07), so `edge.tennis.market_winner` returns None and this check cannot run. The ATP market anchor in data/tennis_bt/decision.json reads the same pages, so ATP games and games-won legs have had no anchor since then. Until a reliable replacement source is wired in, say next to every tennis leg that the market check did not run; do not fill the gap with search snippets or estimates. |
| L42 | Daily review 2026-12-17: four NBA over losses tagged role/lineup on Dec 16, three of them starters sitting out blowouts: Wendell Carter Jr. pts+reb 21 min vs 31.5 projected (ORL lost by 18), Derrick Jones Jr. pts+reb 20 vs 27.4 and Brandon Ingram reb 26 vs 33.4 (LAC lost by 23), Jaren Jackson Jr. pts+reb 16 vs 21.3 (UTAH lost by 35); plus Miles Bridges pts+reb 25 vs 31.7 in a 12-point win, which the L28 WARN flagged | Checked against the segment, not just the losses: nba:pr:over is 55.2% vs 55.9% predicted over 212 legs, so overs are not over-priced in general, and the three blowouts came from DraftKings spreads of 1.5 to 3.5 points: nothing before tip-off pointed to them. But across every graded NBA over with a stored DraftKings spread (data/nba_pretip, Nov 6 to Dec 16), overs in games with a 10+ point spread went 51-62 (45.1% vs 54.4% predicted, 113 legs, about two standard errors; favourites' players 46.8%, underdogs' 43.1%, and DraftKings had both near 55%), while overs at spreads under 10 ran 53.5% vs 53.2% (503 legs). Unders at 10+ (51.4% vs 55.2%) are no worse than unders overall (52.7% vs 54.9%) | Put the spread next to every NBA over in a game with a 10+ point spread, and never put such a leg in an entry. Close-spread blowouts get no rule: there is no pre-game check for them. No pricing change (for example a blowout-minutes haircut on 10+ spreads) without the shadow rule; re-check at 200 legs, and do not hand-edit adjustments.json Dec 18: the four published overs at a 12.5 spread (Hauser, Jaren Jackson Jr., Hayes, Nurkić) went 4-0 and Scheierman did not play; group 57-66 (46.3% vs 54.3% predicted, 123 legs), overs at spreads under 10 at 54.7% vs 53.3% (536). The rule stands until the 200-leg re-check. |
| L43 | Daily run 2026-12-17: Denver traded Aaron Gordon and Zeke Nnaji to the Clippers on Dec 16 (ESPN), but the NBA pricer still projected Gordon for 25 minutes in Denver's rotation on Dec 17. The injury report only listed the incoming players (Hachimura, Derrick Jones Jr., Dunn) as out with a trade pending | The rotation is built from recent box scores and the injury report removes only players it lists; a player traded away is on neither list, so his minutes are never redistributed and every teammate's minutes come out low. `edge verify` re-prices with the same roster, so it passes these legs | Before publishing, check ESPN's NBA news and injury notes for the night's teams for any trade since the last game. If a traded-away player is still in a team's projected rotation, withdraw that team's player legs (say why) until the pricer can mark him out; never quote them as VERIFIED picks. Dec 17: Braun, Cameron Johnson, Brazile and Murray withdrawn Dec 17 result: the four withdrawn legs went 2-2, and both losses were the ones Gordon's minutes reached (Brazile 30 min vs 20.7 projected, Murray 39 vs 32.7 with 10 assists); Braun and Cameron Johnson's unders won. Murray's other two unders (pra, ast), left on the board as passes, also lost. Dec 18 (Clippers: Hachimura, Derrick Jones Jr. and Dunn traded to Denver, still in the projected rotation): Sanders and Isaiah Jackson withdrawn by hand; Sanders' under won, Jackson's over lost (3 minutes as a starter). Anthony Black, withdrawn the same night on a back-check FAIL, won. |
| L44 | Daily review 2026-12-18: Jayson Kent (POR) pts+reb+ast under 12.5 lost at 19 in 34 minutes vs 17.5 projected, after 26 minutes in each of his previous two games (Holiday and Hansen out). His last-five average was 14.6, so the L28 minutes WARN (3+ min gap to the last-five average) did not fire; I had flagged it by hand. Same shape as his three under losses on Dec 15 | Checked against the segment, not just the loss: across every graded NBA leg on a stored board (data/nba_boards, Nov 4 to Dec 17, 2,495 legs matched), unders where both of the last two games ran 5+ minutes above the projection but the last-five average did not trigger L28 went 11-22 (33.3% vs 53.1% predicted, 33 legs, about two standard errors; Kris Murray, Barlow, Gafford, Kent among them). The projection leans on the five-game window and is slow to follow a fresh role change (usually an injury upstream). Overs with the mirror pattern: 1-2, too few to read | Before publishing, check each NBA under's last two minutes (role.last5_min on the board): if both are 5+ above the projected minutes and L28 did not fire, write the WARN by hand next to the pick ("last two games N and N min vs P projected") and never put it in an entry. No pricing change without the shadow rule; re-check at 100 legs. A verify check for it is a back-check change, made only with the user's go-ahead Dec 18: no listed under fit the pattern; tally unchanged at 11-22. Hartenstein's points under carried the L28 WARN (projected 23 min vs 30 over his last 5), played 30 and lost: L28 is still doing its job where it fires. |

## Every loss gets a post-mortem
`python -m edge grade` writes one for each new loss, and `python -m edge review` covers any that were missed. That includes passes, Low legs and user entries, not just High picks. Each post-mortem pulls the box score or play-by-play, finds which input failed (volume, rate, price, script), links legs that lost on the same game script, and suggests a tag. Confirm it with `python -m edge tag ID "tag" --lesson "what to change"`. The readable log is `POSTMORTEMS.md`.

## Miss-tag taxonomy
`variance` · `opportunity` · `correlated` · `role/lineup` · `model bias` · `market info` · `stale line` · `data error` · `format misread`

- `opportunity`: far less volume than projected (early hook, ice-time cut, blowout, lost plate appearances).
- `correlated`: lost because another leg's script failed; the cause is recorded on that leg.

Two losses in a segment with the same tag (other than `variance` or `correlated`) means adding a rule above; `edge learn` flags it. Three, with the segment hitting below prediction, caps that segment at Medium until results recover.

## Auto-learned

### Auto-learned 2026-10-13
- Segment mlb:batter_hrr:under capped at Medium (no High legs) until results recover: 3 losses tagged 'model bias'; hit 50% vs 57% predicted over 12.
- 2 losses in mlb:pitcher_outs:over share the cause 'opportunity': write a checklist rule for it in the table above.
- 2 losses in cs2:cs_kills_m12:under share the cause 'model bias': write a checklist rule for it in the table above.
- 3 losses in mlb:batter_hrr:under share the cause 'model bias': write a checklist rule for it in the table above.

### Auto-learned 2026-11-03
- Segment cs2:cs_kills_m12:under: results run below our probabilities; now auto-adjusting -0.40 logit.
- Segment cs2:cs_headshots_m12:over: results run below our probabilities; now auto-adjusting -0.29 logit.
- Segment cs2:cs_kills_m12:under added to AVOID list: hit rate >8 pts under prediction over 20+ bets.

### Auto-learned 2026-11-03
- Segment cs2:cs_kills_m12:under capped at Medium (no High legs) until results recover: 3 losses tagged 'model bias'; hit 35% vs 59% predicted over 20.

### Auto-learned 2026-11-05
- Segment nba:pr:under capped at Medium (no High legs) until results recover: 10 losses tagged 'model bias'; hit 19% vs 60% predicted over 16.
- Segment nba:pts:under capped at Medium (no High legs) until results recover: 9 losses tagged 'model bias'; hit 33% vs 59% predicted over 15.
- Segment nba:pa:over capped at Medium (no High legs) until results recover: 3 losses tagged 'model bias'; hit 50% vs 59% predicted over 14.
- Segment nba:pra:over capped at Medium (no High legs) until results recover: 10 losses tagged 'model bias'; hit 43% vs 70% predicted over 42.
- Segment nba:pr:over capped at Medium (no High legs) until results recover: 5 losses tagged 'role/lineup'; hit 54% vs 64% predicted over 24.
- Segment nba:pts:over capped at Medium (no High legs) until results recover: 6 losses tagged 'model bias'; hit 32% vs 63% predicted over 19.
- Segment nba:reb:over capped at Medium (no High legs) until results recover: 4 losses tagged 'model bias'; hit 53% vs 64% predicted over 19.
- Segment nba:pa:under capped at Medium (no High legs) until results recover: 7 losses tagged 'model bias'; hit 31% vs 58% predicted over 13.
- Segment nba:pra:under capped at Medium (no High legs) until results recover: 4 losses tagged 'model bias'; hit 45% vs 61% predicted over 11.
- Segment nba:reb:under capped at Medium (no High legs) until results recover: 4 losses tagged 'model bias'; hit 50% vs 59% predicted over 8.
- Segment nba:ra:over capped at Medium (no High legs) until results recover: 4 losses tagged 'model bias'; hit 58% vs 63% predicted over 31.
- Segment nba:ra:under capped at Medium (no High legs) until results recover: 12 losses tagged 'model bias'; hit 54% vs 65% predicted over 35.
- 10 losses in nba:pr:under share the cause 'model bias': write a checklist rule for it in the table above.
- 9 losses in nba:pts:under share the cause 'model bias': write a checklist rule for it in the table above.
- 3 losses in nba:pa:over share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:pra:over share the cause 'role/lineup': write a checklist rule for it in the table above.
- 10 losses in nba:pra:over share the cause 'model bias': write a checklist rule for it in the table above.
- 5 losses in nba:pr:over share the cause 'role/lineup': write a checklist rule for it in the table above.
- 5 losses in nba:pr:over share the cause 'model bias': write a checklist rule for it in the table above.
- 3 losses in nba:pts:over share the cause 'role/lineup': write a checklist rule for it in the table above.
- 6 losses in nba:pts:over share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:reb:over share the cause 'model bias': write a checklist rule for it in the table above.
- 2 losses in nba:reb:over share the cause 'role/lineup': write a checklist rule for it in the table above.
- 7 losses in nba:pa:under share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:pra:under share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:reb:under share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:ra:over share the cause 'model bias': write a checklist rule for it in the table above.
- 12 losses in nba:ra:under share the cause 'model bias': write a checklist rule for it in the table above.

### Auto-learned 2026-11-05
- 10 losses in nba:pr:under share the cause 'model bias': write a checklist rule for it in the table above.
- 9 losses in nba:pts:under share the cause 'model bias': write a checklist rule for it in the table above.
- 3 losses in nba:pa:over share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:pra:over share the cause 'role/lineup': write a checklist rule for it in the table above.
- 10 losses in nba:pra:over share the cause 'model bias': write a checklist rule for it in the table above.
- 5 losses in nba:pr:over share the cause 'role/lineup': write a checklist rule for it in the table above.
- 5 losses in nba:pr:over share the cause 'model bias': write a checklist rule for it in the table above.
- 3 losses in nba:pts:over share the cause 'role/lineup': write a checklist rule for it in the table above.
- 6 losses in nba:pts:over share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:reb:over share the cause 'model bias': write a checklist rule for it in the table above.
- 2 losses in nba:reb:over share the cause 'role/lineup': write a checklist rule for it in the table above.
- 7 losses in nba:pa:under share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:pra:under share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:reb:under share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:ra:over share the cause 'model bias': write a checklist rule for it in the table above.
- 12 losses in nba:ra:under share the cause 'model bias': write a checklist rule for it in the table above.

### Auto-learned 2026-11-05
- 10 losses in nba:pr:under share the cause 'model bias': write a checklist rule for it in the table above.
- 9 losses in nba:pts:under share the cause 'model bias': write a checklist rule for it in the table above.
- 3 losses in nba:pa:over share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:pra:over share the cause 'role/lineup': write a checklist rule for it in the table above.
- 10 losses in nba:pra:over share the cause 'model bias': write a checklist rule for it in the table above.
- 5 losses in nba:pr:over share the cause 'role/lineup': write a checklist rule for it in the table above.
- 5 losses in nba:pr:over share the cause 'model bias': write a checklist rule for it in the table above.
- 3 losses in nba:pts:over share the cause 'role/lineup': write a checklist rule for it in the table above.
- 6 losses in nba:pts:over share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:reb:over share the cause 'model bias': write a checklist rule for it in the table above.
- 2 losses in nba:reb:over share the cause 'role/lineup': write a checklist rule for it in the table above.
- 7 losses in nba:pa:under share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:pra:under share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:reb:under share the cause 'model bias': write a checklist rule for it in the table above.
- 4 losses in nba:ra:over share the cause 'model bias': write a checklist rule for it in the table above.
- 12 losses in nba:ra:under share the cause 'model bias': write a checklist rule for it in the table above.

### Auto-learned 2026-11-05
- 2 losses in nba:tpm:under share the cause 'model bias': write a checklist rule for it in the table above.

### Auto-learned 2026-11-06
- Segment nba:reb:over: results run above our probabilities; now auto-adjusting +0.15 logit.

### Auto-learned 2026-11-07
- Segment nba:reb:over: results run below our probabilities; now auto-adjusting -0.02 logit.
- Segment nhl:nhl_points:under: results run below our probabilities; now auto-adjusting -0.20 logit.
- Segment nba:pra:over: results run below our probabilities; now auto-adjusting -0.28 logit.
- Segment nba:pa:under: results run below our probabilities; now auto-adjusting -0.39 logit.
- Segment nba:pts:under: results run above our probabilities; now auto-adjusting +0.22 logit.
- Segment nba:ast:under: results run above our probabilities; now auto-adjusting +0.20 logit.
- Segment nba:ra:over: results run below our probabilities; now auto-adjusting -0.29 logit.

### Auto-learned 2026-11-07
- 2 losses in nba:pr:under share the cause 'role/lineup': write a checklist rule for it in the table above.
- 2 losses in nba:pra:over share the cause 'opportunity': write a checklist rule for it in the table above.

### Auto-learned 2026-11-08
- Segment nba:pa:over: results run below our probabilities; now auto-adjusting -0.17 logit.
- Segment nhl:nhl_toi:over: results run below our probabilities; now auto-adjusting -0.28 logit.
- Segment nba:pr:over: results run below our probabilities; now auto-adjusting -0.11 logit.
- Segment nba:pts:over: results run below our probabilities; now auto-adjusting -0.22 logit.

### Auto-learned 2026-11-08
- Segment nfl:rec_yds:under: results run above our probabilities; now auto-adjusting +0.20 logit.
- 2 losses in nba:pra:under share the cause 'role/lineup': write a checklist rule for it in the table above.
- 2 losses in nba:ra:over share the cause 'opportunity': write a checklist rule for it in the table above.
- 2 losses in nba:ast:under share the cause 'model bias': write a checklist rule for it in the table above.

### Auto-learned 2026-11-09
- Segment nfl:rush_rec_yds:under: results run below our probabilities; now auto-adjusting -0.24 logit.
- Segment nfl:rec_yds:under: results run below our probabilities; now auto-adjusting -0.15 logit.
- Segment nfl:rush_att:under: results run above our probabilities; now auto-adjusting +0.19 logit.
- Segment nfl:receptions:over: results run above our probabilities; now auto-adjusting +0.30 logit.
- Segment nfl:rush_rec_yds:over: results run above our probabilities; now auto-adjusting +0.27 logit.

### Auto-learned 2026-11-10
- Segment nba:pr:under: results run below our probabilities; now auto-adjusting -0.03 logit.
- Segment nhl:nhl_points:over: results run above our probabilities; now auto-adjusting +0.28 logit.
- Segment nhl:nhl_points:under: results run below our probabilities; now auto-adjusting -0.11 logit.
- Segment nhl:nhl_blocks:under: results run below our probabilities; now auto-adjusting -0.24 logit.
- Segment nba:tpm:under: results run below our probabilities; now auto-adjusting -0.10 logit.

### Auto-learned 2026-11-10
- Segment nba:pr:under capped at Medium (no High legs) until results recover: 4 losses tagged 'role/lineup'; hit 55% vs 56% predicted over 95.

### Auto-learned 2026-11-11
- Segment nba:pr:under: Medium cap lifted, results back in line.

### Auto-learned 2026-11-12
- 2 losses in nba:pts:under share the cause 'role/lineup': write a checklist rule for it in the table above.
- 2 losses in nba:ra:under share the cause 'role/lineup': write a checklist rule for it in the table above.

### Auto-learned 2026-11-13
- 2 losses in nba:reb:over share the cause 'opportunity': write a checklist rule for it in the table above.
- 2 losses in nba:pa:under share the cause 'role/lineup': write a checklist rule for it in the table above.

### Auto-learned 2026-11-14
- Segment nhl:nhl_blocks:over: results run below our probabilities; now auto-adjusting -0.31 logit.
- Segment nba:ra:under capped at Medium (no High legs) until results recover: 3 losses tagged 'role/lineup'; hit 54% vs 56% predicted over 118.
- Segment nba:pts:under capped at Medium (no High legs) until results recover: 3 losses tagged 'role/lineup'; hit 54% vs 57% predicted over 239.

### Auto-learned 2026-11-15
- Segment nhl:nhl_sog:over: results run below our probabilities; now auto-adjusting -0.17 logit.
- Segment nhl:nhl_points:over: results run above our probabilities; now auto-adjusting +0.02 logit.
- Segment nba:pr:under capped at Medium (no High legs) until results recover: 6 losses tagged 'role/lineup'; hit 55% vs 55% predicted over 113.
- 2 losses in nba:ast:over share the cause 'opportunity': write a checklist rule for it in the table above.
- 2 losses in nba:reb:under share the cause 'role/lineup': write a checklist rule for it in the table above.
- 2 losses in nba:ast:under share the cause 'role/lineup': write a checklist rule for it in the table above.

### Auto-learned 2026-11-16
- Segment nba:reb:under capped at Medium (no High legs) until results recover: 3 losses tagged 'role/lineup'; hit 46% vs 54% predicted over 56.

### Auto-learned 2026-11-17
- Segment tennis:tennis_games_won:over: results run below our probabilities; now auto-adjusting -0.04 logit.
- Segment nba:pr:under: Medium cap lifted, results back in line.
- 2 losses in nba:ast:under share the cause 'opportunity': write a checklist rule for it in the table above.

### Auto-learned 2026-11-18
- Segment nhl:nhl_assists:under: results run below our probabilities; now auto-adjusting -0.22 logit.

### Auto-learned 2026-11-22
- Segment nhl:nhl_fow:under: results run below our probabilities; now auto-adjusting -0.05 logit.

### Auto-learned 2026-11-24
- Segment nhl:nhl_pm:over: results run above our probabilities; now auto-adjusting +0.39 logit.
- Segment nba:ast:under capped at Medium (no High legs) until results recover: 8 losses tagged 'role/lineup'; hit 56% vs 58% predicted over 187.

### Auto-learned 2026-11-26
- Segment nba:pa:under capped at Medium (no High legs) until results recover: 3 losses tagged 'role/lineup'; hit 49% vs 52% predicted over 51.

### Auto-learned 2026-11-28
- Segment nba:pts:under: Medium cap lifted, results back in line.

### Auto-learned 2026-11-29
- Segment nba:pra:over capped at Medium (no High legs) until results recover: 3 losses tagged 'role/lineup'; hit 40% vs 51% predicted over 53.
- Segment nba:pts:under capped at Medium (no High legs) until results recover: 10 losses tagged 'role/lineup'; hit 56% vs 56% predicted over 338.

### Auto-learned 2026-11-30
- Segment nba:pra:under capped at Medium (no High legs) until results recover: 26 losses tagged 'role/lineup'; hit 55% vs 55% predicted over 350.
- Segment nba:reb:over capped at Medium (no High legs) until results recover: 3 losses tagged 'role/lineup'; hit 53% vs 55% predicted over 124.
- 2 losses in nhl:nhl_hits:under share the cause 'role/lineup': write a checklist rule for it in the table above.

### Auto-learned 2026-12-01
- Segment nba:pts:under: Medium cap lifted, results back in line.
- 2 losses in nba:ast:over share the cause 'role/lineup': write a checklist rule for it in the table above.

### Auto-learned 2026-12-02
- Segment nhl:nhl_pm:under: results run above our probabilities; now auto-adjusting +0.21 logit.
- Segment nba:pts:under capped at Medium (no High legs) until results recover: 14 losses tagged 'role/lineup'; hit 56% vs 56% predicted over 403.
- Segment nba:pra:under: Medium cap lifted, results back in line.
- 2 losses in nhl:nhl_fow:over share the cause 'role/lineup': write a checklist rule for it in the table above.

### Auto-learned 2026-12-04
- Segment nba:pts:under: Medium cap lifted, results back in line.

### Auto-learned 2026-12-05
- 2 losses in nhl:nhl_toi:over share the cause 'role/lineup': write a checklist rule for it in the table above.
- 2 losses in nhl:nhl_sog:under share the cause 'role/lineup': write a checklist rule for it in the table above.

### Auto-learned 2026-12-07
- Segment nba:pra:under capped at Medium (no High legs) until results recover: 39 losses tagged 'role/lineup'; hit 55% vs 55% predicted over 407.
- Segment nba:pts:under capped at Medium (no High legs) until results recover: 26 losses tagged 'role/lineup'; hit 55% vs 56% predicted over 450.
- 2 losses in nhl:nhl_sog:over share the cause 'role/lineup': write a checklist rule for it in the table above.

### Auto-learned 2026-12-08
- Segment nba:pra:under: Medium cap lifted, results back in line.

### Auto-learned 2026-12-09
- 6 losses in nhl:nhl_points:over share the cause 'model bias': write a checklist rule for it in the table above.

### Auto-learned 2026-12-11
- Segment nhl:nhl_points:over capped at Medium (no High legs) until results recover: 9 losses tagged 'model bias'; hit 55% vs 57% predicted over 94.

### Auto-learned 2026-12-16
- Segment nba:pra:under capped at Medium (no High legs) until results recover: 47 losses tagged 'role/lineup'; hit 55% vs 55% predicted over 514.
- Segment nba:ast:over capped at Medium (no High legs) until results recover: 3 losses tagged 'role/lineup'; hit 60% vs 60% predicted over 62.

### Auto-learned 2026-12-18
- 2 losses in nhl:nhl_toi:under share the cause 'role/lineup': write a checklist rule for it in the table above.

### Auto-learned 2026-12-19
- Segment tennis:tennis_first_set:under: results run below our probabilities; now auto-adjusting -0.16 logit.
- Segment nba:ast:over: Medium cap lifted, results back in line.
