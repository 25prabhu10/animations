from __future__ import annotations

from manim import PINK, Circle, Create, Scene


class CreateCircle(Scene):
    def construct(self) -> None:
        circle = Circle()
        circle.set_fill(PINK, opacity=0.5)
        self.play(Create(circle))
