"""Builds the event from the form. F1 has no match data adapter yet (OpenF1 race control messages would fit)."""
from sports import shared
from sports.f1.decisions import DECISIONS


def from_form(decision, date="", fmt="", notes=""):
    return shared.form_event("f1", DECISIONS, decision, date, fmt, notes)
