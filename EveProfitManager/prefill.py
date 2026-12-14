"""Cargo before prefill and stale-result guard, kept free of the GUI so they run headless."""
import itertools


def cargo_before_text(tracker, session_id):
    """Cargo before from the session's latest cargo run, or "" when it has none."""
    latest = tracker.latest_cargo_after(session_id) if session_id else None
    return "" if latest is None else f"{latest:.15g}"


class LatestRequest:
    """Numbers async requests so a result from a superseded one can be ignored."""

    def __init__(self):
        self._counter = itertools.count(1)
        self._current = 0

    def start(self):
        self._current = next(self._counter)
        return self._current

    def cancel(self):
        self._current = next(self._counter)

    def is_current(self, token):
        return token == self._current
