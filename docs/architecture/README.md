# Wait, Why? — architecture diagrams

Drawn from the code in `V9/` (not from the older design notes), one level at a time, zooming in each step.
Each level is a Mermaid source block in its own file; the rendered picture is next to it in `img/`.

| Level | File | Question it answers | Status |
|---|---|---|---|
| 0 | [0-context.md](0-context.md) | Who uses the system, which outside services it calls, how it is deployed | done |
| 1 | 1-containers.md | What runs where: browser, Render container, processes, threads, disk | next |
| 2 | 2-components.md | The modules inside the app: web layer, pipeline, sports plug-ins, LLM layer | planned |
| 3 | 3-pipeline.md | One job, stage by stage: data in and out of each of the 8 stages | planned |
| 4a | 4a-detection.md | Finding key moments: contact sheets, two passes, validation, zoomed check | planned |
| 4b | 4b-rules.md | Rulebook lookup, simplification, citation check, cache | planned |
| 4c | 4c-render.md | Captions, markers and the output video | planned |
| X | x-crosscutting.md | Model fallback chain, failure fallbacks, security, temp-file lifecycle, job states | planned |

Conventions used in every diagram:

- **Solid arrow**: always happens on a run. **Dotted arrow**: optional (needs a key, a setting or a user choice).
- Yellow boxes are AI services, grey are other outside systems, blue are parts of Wait, Why?
