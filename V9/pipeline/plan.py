"""Builds the replay plan. The LLM writes the words; frames only ever come from the detections."""
import re
import sports
from config import TEXT_CHAIN
from pipeline import llm


def check_reply(data):
    if not isinstance(data.get("steps"), list):
        raise ValueError("reply has no steps")


FRAME_TALK = re.compile(r"\s*\(?\b(?:(?:in|at|on|by|from|around|of)\s+)?(?:the\s+)?(?:frames?|cells?)\s*#?\d+(?:\s*(?:-|to|and|or)\s*\d+)*\)?", re.I)
INTERNAL = re.compile(r"\b(frames?|cells?|sheets?|worked out)\b|_", re.I)


def plain_caption(m):
    """The fan-facing caption when no model wrote one: a fixed sentence for derived moments, else the
    detector's own note with frame numbers removed, else nothing (the title alone is shown)."""
    if m.get("plain"):
        return m["plain"]
    text = FRAME_TALK.sub("", str(m.get("evidence") or "")).strip()
    text = re.sub(r"\s+([.,;:])", r"\1", text)
    if not text or INTERNAL.search(text) or len(text) > 140:
        return ""
    return text[0].upper() + text[1:]


def merge_steps(data, moments, fixed=None):
    """One step per detected moment, in time order. A moment the LLM skipped keeps its plain label,
    and anything it added is ignored, along with any frame it wrote. fixed wording always wins."""
    written = {s.get("moment"): s for s in data.get("steps", []) if isinstance(s, dict)}
    fixed = fixed or {}
    steps = []
    for m in moments:
        s = written.get(m["key"], {})
        steps.append({"moment": m["key"], "frame": m["frame"], "timestamp": m.get("timestamp"),
                      "title": str(s.get("title") or m["label"]),
                      "caption": fixed.get(m["key"]) or str(s.get("caption") or plain_caption(m)),
                      "evidence": m.get("evidence", ""), "highlight": None})   # filled by pipeline/spotlight.py
    return steps


def build(decision, event, rule, detections, fps):
    prompts = sports.decisions(event["sport"])
    d, moments = prompts.DECISIONS[decision], detections["moments"]
    data, source = {}, "plain labels"
    cite = getattr(prompts, "cite", str)
    if moments:
        try:
            data, source = llm.generate(TEXT_CHAIN, prompts.PLAN_SYSTEM, [prompts.plan_prompt(decision, event, rule, moments)],
                                        check=check_reply)
        except RuntimeError as e:
            print(f"  using plain labels: {e}")
    return {"decision": decision, "rulebook": prompts.RULEBOOK, "label": d["label"], "headline": str(data.get("headline") or d["label"]),
            "fps": fps, "rule": {"title": rule["title"], "summary": rule["summary"],
                                 "conditions": rule.get("conditions", []), "exceptions": rule.get("exceptions", []), "citations": list(dict.fromkeys(cite(c) for c in rule.get("citations", []))),
                                 "limits": d.get("limits", "")},
            "steps": merge_steps(data, moments, d.get("captions")), "caption_source": source}
