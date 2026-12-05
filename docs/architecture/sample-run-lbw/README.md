# Sample run 2: LBW (`videos/cricket/clip12_lbw.mp4`)

India v West Indies, T20 broadcast; 147 frames at 30 fps (4.9 s), 1600 × 852. Run on 2026-12-05 with the wider
step 5 window (fix 2). No hand-checked truth for this clip; frames below were checked by eye. Total time about 35 s.

| Step | Output |
|---|---|
| 1. Video processing | Already H.264 at a fixed 30 fps, so **kept as it is** (not re-encoded) |
| 2. Read the decision | cricket · lbw · "Leg before wicket" · dismissal · manual (no players) |
| 3. Find the rule | Saved explanation (no AI call): "The batter is out if their body blocks a ball headed for the stumps." Conditions: ball hits player before the bat · would have hit the stumps · hit in line with the stumps. Cites Law 36.1 |
| 4. Find the key moments | Gemini 3.6 Flash, every 2nd frame: release 14 · ball lands 28 · hits pad 34 · appeal 52 · umpire's signal **none** |
| 5. Double check | Gemini 3.6 Flash, ±6 frames: release **14 → 11** · lands **28 → 32** · pad **34 → 33** · appeal **52 → 54** · nothing dropped |
| 6. Write captions | Gemini 3.1 Flash-Lite. Headline "Leg before wicket decision". E.g. pad: "The ball hits the pad before touching the bat." |
| 7. Mark the action | Jev: release ring on the ball (0.80) · lands ring on the ball (0.76) · pad: ball ring 0.36 rejected → feet under the batter (0.91) · appeal: 0.05, **no marker** |
| 8. Render video | `output.mp4`: rule card, replay pausing 4 times, summary card |

Checked by eye:
- Release ~11 to 12, landing just in front of the batter (a full ball), pad 33 to 34, appeal from about 54: all plausible.
- **Umpire's signal: correctly none.** The clip cuts from the appeal to the batter walking off; the umpire is never shown.
- **Appeal has no marker**, because Jev was not confident at the appeal's first frame (arms only starting to rise).

Images: `step4-contact-sheet-frames-24-46.jpg`, `step5-zoomed-ball_hits_pad.jpg`, `rule-card.jpg`,
`release-paused.jpg`, `ball-hits-pad-paused.jpg`, `summary-card.jpg`.

Note: the pad caption says "before touching the bat", which the clip cannot prove; the decision's limits say to
present such points as what the umpire had to judge. Same open issue as in sample run 1.
