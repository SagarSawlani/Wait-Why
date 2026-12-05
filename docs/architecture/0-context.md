# Level 0: System context

At this level the whole system is one blue box. The diagrams show only **who** uses it and **which outside
services** it talks to. There are two views, because they tell different stories:

- **0a, a fan's run:** what one "Explain this decision" touches.
- **0b, operations:** how the app is deployed, configured and watched.

## 0a: A fan's run

![Level 0a: fan context](img/0a-fan-context.png)

```mermaid
---
config:
  layout: elk
---
flowchart TB
    classDef person fill:#1f3b57,stroke:#0d2238,color:#fff
    classDef system fill:#2f6fb0,stroke:#1a4a7a,color:#fff
    classDef ai fill:#ffd65c,stroke:#b8901a,color:#222
    classDef ext fill:#e6e6e6,stroke:#888,color:#222
    classDef offline fill:#fff,stroke:#888,stroke-dasharray:4 3,color:#444

    Data["Match data files<br/>Cricsheet · StatsBomb · SoccerNet"]:::offline
    Fan(["Fan / evaluator<br/>web browser"]):::person
    WW["<b>Wait, Why?</b><br/>web app + 8-stage pipeline<br/>wait-why.onrender.com"]:::system
    Books["Official rulebooks<br/>MCC · IFAB · NBA · Tennis"]:::offline
    Gemini["Google Gemini API<br/>vision: find + check moments<br/>text: rule wording, captions"]:::ai
    Jev["TypeSafe Jev API<br/>boxes around people, objects"]:::ai
    YT["YouTube<br/>library clips"]:::ext

    Data -. "downloaded, then uploaded" .-> Fan
    Fan <== "in: password, clip, sport, decision, match file<br/>out: progress, explained MP4, replay plan" ==> WW
    Fan -. "Watch preview, embedded" .-> YT
    Books -- "parsed once offline into JSON" --> WW
    WW -- "contact sheets, crops, rule text" --> Gemini
    WW -. "frames, if TYPESAFE_API_KEY" .-> Jev
    WW -. "yt-dlp cut, first use" .-> YT
```

| Arrow | What it carries | Required? | Code |
|---|---|---|---|
| Fan ⇄ Wait, Why? | **In:** password, clip (an MP4 upload or one of the 19 library clips), sport, decision, optional match file, optional trim start/end. **Out:** stage-by-stage progress, the explained MP4, the replay plan JSON (headline, rule, moments). | yes | `templates/index.html`, `app.py` routes `/run`, `/status`, `/video` |
| Match data → Fan | Cricsheet (cricket), StatsBomb or SoccerNet (football) JSON. **The server never downloads these.** The fan uploads the file, and the app picks one ball/event from it to name the decision and the players. | optional | `sports/cricket/events.py`, `sports/football/events.py` |
| Rulebooks → Wait, Why? | MCC Laws (2022 + 2026 editions), IFAB 2026/27, NBA 2026-27, Rules of Tennis 2026. Parsed **once, offline** (`python -m sports.<sport>.laws`) into `sports/<sport>/data/laws/<edition>.json`. At run time only the JSON is read. | yes, already in the repo | `sports/*/laws.py`, `pipeline/rules.py` |
| → Gemini | The only "brain". **Vision:** numbered contact sheets to find each key moment, then zoomed crops to check it. **Text:** rewrites the rule for beginners and writes the captions. | **yes** | every call goes through `pipeline/llm.py: generate` |
| → Jev (TypeSafe) | Single frames, to get a box around a person or object: for cropping in the zoomed check, and for the ring/arrow/feet marker. Without the key, crops use the full frame and no marker is drawn. | optional (`TYPESAFE_API_KEY`) | `pipeline/verify.py`, `pipeline/spotlight.py` |
| → YouTube (server) | `yt-dlp` cuts a library clip the first time it is used. Only IDs listed in `library.json` are fetched, never a link from a visitor. | optional (`ALLOW_FETCH`) | `app.py: fetch_clip` |
| Fan → YouTube | The **Watch** button plays the clip in an embedded `youtube-nocookie.com` player in the fan's own browser. It never goes through the server. | optional | `index.html: togglePlayer` |

## 0b: Operations

![Level 0b: operations context](img/0b-operations.png)

```mermaid
---
config:
  layout: elk
---
flowchart LR
    classDef person fill:#1f3b57,stroke:#0d2238,color:#fff
    classDef system fill:#2f6fb0,stroke:#1a4a7a,color:#fff
    classDef ai fill:#ffd65c,stroke:#b8901a,color:#222
    classDef ext fill:#e6e6e6,stroke:#888,color:#222

    Op(["Operator<br/>you"]):::person
    GH["GitHub repo<br/>main branch"]:::ext
    Render["Render platform<br/>free plan · Singapore<br/>512 MB · 0.1 CPU"]:::ext
    WW["<b>Wait, Why?</b><br/>running container"]:::system
    Gemini["Google Gemini API<br/>free daily quota"]:::ai
    Ntfy["ntfy.sh"]:::ext

    Op -- "1 · push code" --> GH
    GH -- "2 · deploy by API or dashboard<br/>builds V9/Dockerfile" --> Render
    Op -- "secrets, limits, model order<br/>as env vars" --> Render
    Render -- "3 · runs container<br/>health check GET /healthz" --> WW
    WW -- "USAGE log lines" --> Render
    WW -- "4 · model calls" --> Gemini
    WW -. "5 · on 429 quota error:<br/>one alert per model per day" .-> Ntfy
    Ntfy -. "phone push, e-mail" .-> Op
    Op -. "usage_report.py<br/>reads logs via Render API" .-> Render
```

| Step | What happens | Code / config |
|---|---|---|
| 1 · push | Code goes to `main` on GitHub. | |
| 2 · deploy | Auto-deploy is **off**. A deploy is started from the Render API or dashboard. Render builds `V9/Dockerfile` (python 3.12-slim + ffmpeg, runs as uid 1000). | `render.yaml`, `V9/Dockerfile` |
| env vars | Set only in Render, never in the repo: `APP_PASSWORD`, `GEMINI_API_KEY`, `TYPESAFE_API_KEY`, `SECRET_KEY`, limits (`DAILY_JOBS`, `VISITOR_DAILY_JOBS`), model order (`DETECT_MODELS_PASS1/PASS2`, `CHECK_MODELS`), `NOTIFY_URL`, `KEEP_AWAKE_MINUTES`, `REDIRECT_TO`. | `config.py` |
| 3 · run | One container, health-checked at `/healthz`. The free plan sleeps after 15 min idle; with `KEEP_AWAKE_MINUTES` the app pings its own `/healthz` to stay up. | `app.py: healthz, keep_awake` |
| USAGE lines | Every page view, login, run, refusal and result prints one `USAGE {json}` line. The visitor is a random session id, never an address. | `app.py: log_usage` |
| 4 · model calls | Gemini on the free tier, about 20 requests a day for the main vision model. | `config.py` chains |
| 5 · alert | On a 429 `RESOURCE_EXHAUSTED` from a watched model, one ntfy alert per model per quota day (resets at midnight Pacific, about 13:30 IST). | `pipeline/notify.py` |
| report | `usage_report.py [days]` pulls the USAGE lines from Render's log API and prints totals. | `V9/usage_report.py` |

## What this level leaves out

Everything inside the blue box: the browser page vs. the server, gunicorn, the job thread, ffmpeg, and the
folders on disk. That is **Level 1**.

> Note: the diagrams use Mermaid's ELK layout. Where ELK isn't available (GitHub's renderer may not have it),
> Mermaid falls back to its default layout, which is messier. The PNGs in `img/` are the reference rendering.
