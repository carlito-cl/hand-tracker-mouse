from typing import Protocol


class MouseSink(Protocol):
    def move(self, nx: float, ny: float) -> None: ...    # nx, ny in 0..1 over the whole screen
    def button(self, name: str, down: bool) -> None: ...  # name: "left" | "right"


class FakeSink:
    """Records events; used by tests so nothing touches the real pointer."""

    def __init__(self):
        self.events = []

    def move(self, nx, ny):
        self.events.append(("move", nx, ny))

    def button(self, name, down):
        self.events.append(("button", name, down))

    def buttons(self):
        return [(e[1], e[2]) for e in self.events if e[0] == "button"]

    def last_move(self):
        m = [e for e in self.events if e[0] == "move"]
        return (m[-1][1], m[-1][2]) if m else None
