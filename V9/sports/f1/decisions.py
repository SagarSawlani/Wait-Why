"""Every Formula 1 decision the system knows. Same entry format as sports/cricket/decisions.py.
To add a decision, add one entry to DECISIONS. Prompts come from sports/shared.py.
F1 calls are made by the stewards, often minutes later, so the "signal" is an on-screen message or graphic
that may be missing from a clip. Laws are (article, start of the section's text) in the FIA 2026 Sporting
Regulations; see sports/f1/laws.py."""
from sports import shared

RULEBOOK = "FIA 2026 F1 Sporting Regulations"

GRAPHIC = ("decision_shown", "The stewards' call", "the first frame in which an on-screen graphic or race control message about this incident is shown: noted, under investigation, or a penalty. Set this to null if none is shown")
PENALTIES = [("B1.9", "imposition of penalties"), ("B1.9", "penalties for incident(s) during a ttcs")]
JUDGEMENT = "The stewards decide who is to blame and the penalty. Do not state a penalty, a speed or a gap unless a graphic in the clip shows it."

DECISIONS = {
    # ---------- on track ----------
    "collision": {
        "label": "Causing a collision", "group": "racing", "signal": "a race control message or graphic: incident noted, under investigation, or a time penalty",
        "laws": [("B1.8", "drivers must observe the provisions of the isc"), *PENALTIES],
        "moments": [("cars_close", "Cars side by side", "the first frame in which the two cars involved are clearly close together, side by side or nose to tail, going into the place where they touch"),
                    ("contact", "Cars touch", "the first frame in which the two cars visibly touch, for example a wheel hitting another car or a front wing hitting a rear tyre"),
                    ("aftermath", "The result", "the first frame showing what the contact caused: a car spinning, leaving the track, losing parts or stopping"),
                    GRAPHIC],
        "watch": "Broadcasts show the incident live, then in replays from other cameras. Use the live shot first, and a replay only if the live shot does not show the contact. For cars_close, use the cell where the two cars are large and close together just before they touch, not an earlier wide shot.",
        "limits": JUDGEMENT + " A collision on its own is not a penalty: one driver must be wholly or mostly to blame.",
    },
    "track_limits": {
        "label": "Track limits", "group": "racing", "signal": "a race control message: lap time deleted, or a black and white flag or penalty for repeated offences",
        "laws": [("B1.8", "drivers must make every reasonable effort to use the track")],
        "moments": [("at_the_line", "Car reaches the white line", "the first frame in which the car's outside wheels reach the white line at the edge of the track, usually at a corner exit"),
                    ("fully_off", "All four wheels off", "the first frame in which all four wheels of the car are fully beyond the white line, if visible"),
                    ("back_on", "Car back on track", "the first frame in which the car's wheels are back inside the white line"),
                    GRAPHIC],
        "rule_focus": "a car is off the track when no part of it touches the track; the white line counts as track, the kerb does not.",
        "watch": "Track limits clips are often a slow replay from a camera at the corner. Follow the single car the clip is about.",
        "limits": "Kerbs are not part of the track, but the white line is. Do not claim all four wheels were off unless a frame clearly shows it. " + JUDGEMENT,
    },
    "leaving_track_advantage": {
        "label": "Leaving the track and gaining an advantage", "group": "racing", "signal": "a race control message or graphic: told to give the place back, or a time penalty",
        "laws": [("B1.8", "drivers must make every reasonable effort to use the track"), *PENALTIES],
        "moments": [("cars_close", "The battle", "the first frame in which the two cars fighting for position are close together going into the corner"),
                    ("off_track", "Car leaves the track", "the first frame in which the car that is penalised has all four wheels off the track, past the white line, or cuts the corner"),
                    ("rejoin", "Car rejoins", "the first frame in which that car is back on the track"),
                    GRAPHIC],
        "rule_focus": "leaving the track is only an offence here when the driver gains a lasting advantage from it, such as a position. It is not about speed.",
        "watch": "Overtakes around the outside or cutting a chicane are typical. Use the live shot or the clearest replay. For cars_close, use the cell where the two cars are large and side by side at the corner where the car goes off, not an earlier wide shot of a different corner.",
        "limits": "A driver may leave the track for a good reason, for example to avoid a crash. Never say which car is ahead, or who gained, unless a frame clearly shows it. " + JUDGEMENT,
    },
    "unsafe_rejoin": {
        "label": "Unsafe rejoin", "group": "racing", "signal": "a race control message or graphic: under investigation or a time penalty",
        "laws": [("B1.8", "drivers must make every reasonable effort to use the track"), *PENALTIES],
        "rule_focus": "a car that has left the track may only rejoin when it is safe to do so. Leave out gaining an advantage, which is a different offence.",
        "moments": [("off_track", "Car off the track", "the first frame in which the car is off the track, on the grass, gravel or run-off area"),
                    ("rejoin", "Car comes back on", "the first frame in which the car crosses back onto the track"),
                    ("conflict", "Another car has to react", "the first frame in which another car has to brake, swerve or touches the rejoining car, if visible"),
                    GRAPHIC],
        "limits": JUDGEMENT,
    },
    "dangerous_driving": {
        "label": "Erratic or dangerous driving", "group": "racing", "signal": "a race control message or graphic: under investigation or a penalty",
        "laws": [("B1.8", "at no time may an f1 car be driven unnecessarily slowly"), *PENALTIES],
        "moments": [("incident", "The move", "the first frame showing the slow, erratic or dangerous move, such as a sudden swerve or brake in front of another car"),
                    ("reaction", "Another car reacts", "the first frame in which another car has to brake hard, swerve or touches it, if visible"),
                    GRAPHIC],
        "limits": JUDGEMENT,
    },
    # ---------- start ----------
    "false_start": {
        "label": "False start (jump start)", "group": "start", "signal": "a race control message or graphic: false start under investigation, or a time penalty",
        "laws": [("B5.11", "during any standing start")],
        "moments": [("car_moves", "Car moves early", "the first frame in which the car the clip is about starts rolling forward while red lights are still on, if visible"),
                    ("lights_out", "Lights out", "the first frame in which all the red start lights are off, if the lights are shown"),
                    GRAPHIC],
        "watch": "Starts are often shown from above the grid or in a side-by-side replay with the lights. The car's movement before lights out is the key.",
        "limits": "Timing equipment, not the TV picture, decides whether the car moved early. Do not claim a time gap. " + JUDGEMENT,
    },
    # ---------- safety car ----------
    "safety_car_overtake": {
        "label": "Overtaking under the safety car", "group": "neutralised", "signal": "a race control message or graphic: under investigation or a time penalty",
        "laws": [("B5.13", "during a sc deployment")],
        "moments": [("sc_shown", "Safety car period", "the first frame showing that the safety car is out: an SC board, the safety car itself, or a graphic"),
                    ("overtake", "Car passes another", "the first frame in which the car the clip is about is clearly alongside and passing another car"),
                    GRAPHIC],
        "limits": "Some overtakes under the safety car are allowed, for example in the pit lane. " + JUDGEMENT,
    },
    "vsc_speeding": {
        "label": "Going too fast under the virtual safety car", "group": "neutralised", "signal": "a race control message or graphic: under investigation or a time penalty",
        "laws": [("B5.12", "during a vsc deployment")],
        "moments": [("vsc_shown", "Virtual safety car", "the first frame showing that the virtual safety car is out: a VSC graphic or light panel"),
                    ("incident", "The car the call is about", "the first frame showing the car the clip is about while the VSC is out"),
                    GRAPHIC],
        "limits": "Speed under the VSC is measured by the car's electronics, not seen on TV. Never claim a speed or how much too fast. " + JUDGEMENT,
    },
    # ---------- pit lane ----------
    "unsafe_release": {
        "label": "Unsafe release", "group": "pits", "signal": "a race control message or graphic: under investigation, or a penalty",
        "laws": [("B1.6", "pit lane safety")],
        "moments": [("stopped", "Car in the pit box", "the first frame in which the car is stopped in its pit box with the crew working on it"),
                    ("released", "Car is released", "the first frame in which the car starts moving out of its pit box"),
                    ("conflict", "Another car is in the way", "the first frame in which the released car is alongside, in front of, or touches another car coming down the pit lane"),
                    GRAPHIC],
        "watch": "Pit stops are usually shown from a camera in the pit lane or from above.",
        "limits": JUDGEMENT,
    },
    "pit_lane_speeding": {
        "label": "Speeding in the pit lane", "group": "pits", "signal": "a race control message or graphic: a time penalty or fine",
        "laws": [("B1.6", "driving in the pit entry road")],
        "moments": [("pit_entry", "Car enters the pit lane", "the first frame in which the car is clearly in the pit lane or pit entry"),
                    GRAPHIC],
        "limits": "Pit-lane speed is measured by timing equipment, not seen on TV. Never claim a speed. " + JUDGEMENT,
    },
}

GROUP_LABELS = {"racing": "Racing incidents", "start": "The start", "neutralised": "Safety car", "pits": "Pit lane"}

# What Jev should box for a moment, for the zoomed check. A moment left out gets no box.
BOX_TARGETS = {"cars_close": "the racing cars", "contact": "the racing cars touching", "aftermath": "the racing car",
               "at_the_line": "the racing car", "fully_off": "the racing car", "back_on": "the racing car",
               "off_track": "the racing car", "rejoin": "the racing car", "conflict": "the racing cars",
               "incident": "the racing car", "reaction": "the racing cars", "car_moves": "the racing car",
               "overtake": "the racing cars", "stopped": "the racing car in the pit box", "released": "the racing car",
               "pit_entry": "the racing car"}


def cite(section):
    return f"Article {section}"


DETECT_SYSTEM, LEVELS, RULE_SYSTEM, PLAN_SYSTEM, detect_prompt, rule_prompt, plan_prompt = shared.prompts(
    DECISIONS, "Formula 1", "the FIA stewards")
