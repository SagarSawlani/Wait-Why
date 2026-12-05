# Sample run: what each step outputs

One real run of the pipeline on `videos/cricket/clip.mp4` (Test match, bowled; 50 frames at 25 fps).
Hand-checked truth for this clip: ball hits the stumps at frame 17, bail first seen in the air at frame 21.
Run on 2026-12-05 with Gemini and Jev. Each card below is the output of one step, ready for the board.

## 1. Video processing
`clip.meta.json`
> 25 fps · 50 frames · 1920 × 1080 · re-encoded once (the upload was VP9, not H.264)

## 2. Read the decision
`event.json` (no match file, so no players)
> sport: cricket · decision: bowled · outcome: "Bowled" · type: dismissal · source: manual

## 3. Find the rule
`rule.json` (already saved, so no AI call this time)
> **Bowled**: "The batter is out if the ball hits their wooden stumps."
> Conditions: the ball hits the stumps · the delivery is not a No ball · the ball has not touched another player
> Cited: Laws of Cricket 32.1, 32.2 · written by Gemini 3.1 Flash-Lite

## 4. Find the key moments
Image: `4-contact-sheet-1.jpg` (frames 0 to 22, every 2nd frame, numbered). `detections.json`, Gemini 3.6 Flash:

| Moment | Gemini's frame | Truth | Evidence |
|---|---|---|---|
| release | 2 | ~4 to 6 | "The ball has just left the bowler's hand." |
| bat miss (worked out = stumps hit − 1) | 13 | 16 | |
| stumps hit | 14 | 17 | "The ball reaches the off stump at the batter's end." |
| bails off | 16 | 21 | "The off stump is visibly tilted and disturbed." |

## 5. Double check
Images: `5-zoomed-release.jpg`, `5-zoomed-stumps_hit.jpg` (7 frames around each answer, zoomed by Jev's box). Gemini 3.6 Flash:

| Moment | Result |
|---|---|
| release | **moved** 2 → 4 (closer to the truth) |
| stumps hit | **dropped**: frames 11 to 17 never clearly show the hit (it is clear at 18) |
| bails off | **dropped**: same reason (truth 21, window 13 to 19) |

Finding: step 5 can only correct a moment that step 4 placed within 3 frames. Further off, it can only drop it.

## 6. Write captions
`plan.json`, Gemini 3.1 Flash-Lite
> Headline: "The umpire decides the batter is out"
> release, frame 4 · **Ball is released**: "The bowler releases the ball with a fair delivery."

## 7. Mark the action
`markers.json`, Jev
> release: ring round the ball, score 0.12, **rejected** (below 0.5) → feet under the bowler, score 0.93, **used**

## 8. Render video
`8-output.mp4` (no sound) and stills: `8a-rule-card.jpg`, `8b-paused-moment.jpg` (caption + feet marker + timeline), `8c-summary-card.jpg`.

Timings: step 4 26 s, step 5 55 s, everything else under 3 s each.
