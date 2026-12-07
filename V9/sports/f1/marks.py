"""What to mark at each F1 moment, best first. Shapes are described in sports/cricket/marks.py. Cars are too big
for a ring and are not people, so they get an arrow; a ring is only for a small thing like a wheel."""

CAR = ("arrow", "the Formula 1 car the incident is about")
CARS = ("arrow", "the two Formula 1 cars touching or closest together")

MARKS = {
    "cars_close": [CARS],
    "contact": [("ring", "the point where the two Formula 1 cars touch, such as a wheel against a wing"), CARS],
    "aftermath": [CAR],
    "at_the_line": [("ring", "the car's wheel at the white line on the edge of the track"), CAR],
    "fully_off": [("ring", "the car's wheels beyond the white line on the edge of the track"), CAR],
    "back_on": [CAR],
    "off_track": [CAR],
    "rejoin": [CAR],
    "conflict": [CARS],
    "incident": [CAR],
    "reaction": [CARS],
    "car_moves": [CAR],
    "lights_out": [("arrow", "the red start lights above the track")],
    "overtake": [CARS],
    "sc_shown": [("arrow", "the safety car")],
    "stopped": [("arrow", "the Formula 1 car stopped in its pit box")],
    "released": [CAR],
    "pit_entry": [CAR],
}
