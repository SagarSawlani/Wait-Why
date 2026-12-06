# Sample run 3: football offside (`videos/football/clip_OI58_-4ezU8_0000_0006.mp4`)

Chelsea v Man Utd broadcast, wide camera; 150 frames at 25 fps (6 s), 1280 × 720. Run on 2026-12-06 with the
wider step 5 window. No hand-checked truth; checked by eye. **Total 36 s.**

| Step | Time | Model | Output |
|---|---|---|---|
| 1. Video processing | 0.1 s | none | Already H.264 at a fixed 25 fps, kept as is |
| 2. Read the decision | 0.0 s | none | football · offside · manual (no players) |
| 3. Find the rule | 0.0 s | saved (written earlier by Gemini 3.1 Flash-Lite) | "You are offside if you join a play while ahead of the defenders." 4 conditions, 2 exceptions (goal kick or throw-in, corner), cites IFAB Law 11.1 to 11.3 |
| 4. Find the key moments | 16.7 s | Gemini 3.6 Flash | pass played 2 · attacker involved 38 · flag raised 144 |
| 5. Double check | 15.0 s | Gemini 3.6 Flash (+ Jev for crops) | pass **2 → 0** · attacker **38 → 33** · flag **144 → 139** · nothing dropped |
| 6. Write captions | 1.9 s | Gemini 3.1 Flash-Lite (fixed wording for offside wins) | "A team-mate plays the ball. Offside is judged at this instant…" · "This view cannot prove it." |
| 7. Mark the action | 0.4 s | Jev | pass: ball ring 0.42 rejected → nearest player 0.52 used · attacker: #25 0.73 used · flag: 0.10, no marker |
| 8. Render video | 2.2 s | none | `output.mp4`: rule card, 3 pauses, summary card |

**Checked by eye, this run is weak:**
- At frame 33 the ball is with a blue player near the box who is crossing or shooting it; the marker is on #25,
  far from the ball. That cross is more likely the "pass played" moment than frame 0.
- At frame 139 no flag is visible; Jev agreed (0.10).
- Step 4 described the attackers as "red shirt" (Man Utd); they are Chelsea in blue. Step 5's evidence corrected
  the team, so the captions never used the wrong one.
- What held up: the rule card, and the captions, which use the offside decision's fixed wording and never claim
  what the camera cannot show.

Why: a wide shot with small players and a small ball, where the attacker's touch and the assistant referee are
barely visible. Football offside needs a closer or replay angle; this matches the README's limits.

Images: `rule-card.jpg`, `pass-played-paused.jpg`, `attacker-paused.jpg`, `flag-raised-paused.jpg`.
