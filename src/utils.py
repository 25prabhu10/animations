from __future__ import annotations

from dataclasses import dataclass

import manim as m

COLOR_SCHEME = {
    "array_box": m.WHITE,
    "array_value": m.WHITE,
    "original_index": m.YELLOW,
    "current_index": m.BLUE,
    "comparison": m.BLUE_A,
    "min_candidate": m.RED,
    "sorted": m.GREEN,
    "pointer_i": m.ORANGE,
    "pointer_j": m.PURPLE,
    "pointer_label": m.WHITE,
}

POINTER_SCALE = 0.25
POINTER_BUFF = 0.6
POINTER_LABEL_FONT_SIZE = 24
CURRENT_INDEX_FONT_SCALE = 0.8
ORIGINAL_INDEX_FONT_SCALE = 0.5


@dataclass
class ArrayElement:
    group: m.VGroup
    value: m.Integer
    box: m.SurroundingRectangle
    original_index_label: m.Mobject
    index_label: m.Mobject


@dataclass
class ArrayVisual:
    group: m.VGroup
    elements: list[ArrayElement]
    length: int

    def __getitem__(self, index: int) -> ArrayElement:
        return self.elements[index]

    def __len__(self) -> int:
        return self.length


def create_array_visual(values: list[int]) -> ArrayVisual:
    """Builds a reusable visual representation of an integer array."""

    element_groups = m.VGroup()
    elements: list[ArrayElement] = []

    for index, value in enumerate(values):
        number = m.Integer(value, color=COLOR_SCHEME["array_value"])
        box = m.SurroundingRectangle(
            number,
            corner_radius=0.15,
            color=COLOR_SCHEME["array_box"],
            buff=m.MED_LARGE_BUFF,
        )
        original_index_label = (
            m.Integer(index, color=COLOR_SCHEME["original_index"])
            .scale(ORIGINAL_INDEX_FONT_SCALE)
            .next_to(box, m.UR, buff=0)
        )
        index_label = (
            m.Integer(index, color=COLOR_SCHEME["current_index"])
            .scale(CURRENT_INDEX_FONT_SCALE)
            .next_to(box, m.DOWN, buff=0.2)
        )

        element_group = m.VGroup(*[number, box, original_index_label, index_label])
        elements.append(
            ArrayElement(
                group=element_group,
                value=number,
                box=box,
                original_index_label=original_index_label,
                index_label=index_label,
            )
        )
        element_groups.add(element_group)

    element_groups.arrange(m.RIGHT, buff=m.MED_SMALL_BUFF)
    return ArrayVisual(group=element_groups, elements=elements, length=len(elements))


def highlight_element(element: ArrayElement, color: str) -> m.Animation:
    """Returns an animation that highlights the given array element."""

    return element.box.animate.set_fill(color, opacity=0.4)


def clear_highlight(element: ArrayElement) -> m.Animation:
    """Returns an animation that clears any highlight from the array element."""

    return element.box.animate.set_fill(opacity=0)


def mark_sorted(element: ArrayElement) -> m.Animation:
    """Returns an animation marking the element as sorted."""

    return element.box.animate.set_fill(COLOR_SCHEME["sorted"], opacity=0.4)


class Pointer:
    """Utility to manage labeled pointers reused across algorithm scenes."""

    def __init__(
        self, label_text: str, color: m.ManimColor = COLOR_SCHEME["pointer_i"]
    ) -> None:
        self._direction = m.DOWN
        self._buff = POINTER_BUFF
        self._visible = False

        pointer = m.Triangle(fill_opacity=1, color=color).scale(POINTER_SCALE)
        label = m.Text(
            label_text,
            font_size=POINTER_LABEL_FONT_SIZE,
            color=COLOR_SCHEME["pointer_label"],
        )
        label.next_to(pointer, self._direction, buff=0.2)

        self.group = m.VGroup(pointer, label)

    @property
    def visible(self) -> bool:
        return self._visible

    def place_at(self, target: m.Mobject) -> None:
        """Position the pointer next to the target without animating."""

        self.group.next_to(target, self._direction, buff=self._buff)

    def show(self) -> m.Animation:
        """Show the pointer with an animation."""

        self._visible = True
        return m.Create(self.group)

    def move_to(self, target: m.Mobject) -> m.Animation:
        """Animate the pointer moving to a new target."""

        return self.group.animate.next_to(target, self._direction, buff=self._buff)

    def hide(self) -> m.Animation:
        """Hide the pointer with an animation."""

        self._visible = False
        return m.FadeOut(self.group)
