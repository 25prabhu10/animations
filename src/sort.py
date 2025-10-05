from __future__ import annotations

import manim as m

from utils import (
    COLOR_SCHEME,
    Pointer,
    clear_highlight,
    create_array_visual,
    highlight_element,
    mark_sorted,
)


class SelectionSortScene(m.Scene):
    def construct(self) -> None:
        """Animates the Selection Sort algorithm."""

        unsorted_array: list[int] = [5, 2, 9, 5, 1]
        array_visual = create_array_visual(unsorted_array)

        title = m.Text("Selection Sort").next_to(array_visual.group, m.UP, buff=1)

        self.add(title)
        self.play(m.Create(array_visual.group))
        self.wait(0.5)

        i_pointer = Pointer("i", color=COLOR_SCHEME["pointer_i"])
        j_pointer = Pointer("j", color=COLOR_SCHEME["pointer_j"])

        n = len(array_visual)
        for i in range(n - 1):
            min_index = i
            current_element = array_visual[i]

            if i_pointer.visible:
                self.play(i_pointer.move_to(current_element.box))
            else:
                i_pointer.place_at(current_element.box)
                self.play(i_pointer.show())
            self.play(highlight_element(current_element, COLOR_SCHEME["min_candidate"]))
            self.wait(0.3)

            for j in range(i + 1, n):
                candidate_element = array_visual[j]

                if j_pointer.visible:
                    self.play(j_pointer.move_to(candidate_element.box))
                else:
                    j_pointer.place_at(candidate_element.box)
                    self.play(j_pointer.show())

                self.play(
                    highlight_element(candidate_element, COLOR_SCHEME["comparison"])
                )
                self.wait(0.2)

                if unsorted_array[j] < unsorted_array[min_index]:
                    self.play(
                        clear_highlight(array_visual[min_index]),
                        highlight_element(
                            candidate_element, COLOR_SCHEME["min_candidate"]
                        ),
                    )
                    min_index = j
                else:
                    self.play(clear_highlight(candidate_element))
                self.wait(0.1)

            if j_pointer.visible:
                self.play(j_pointer.hide())

            if min_index != i:
                swap_animations: list[m.Animation] = [
                    m.Swap(array_visual[i].value, array_visual[min_index].value),
                    m.Swap(array_visual[i].box, array_visual[min_index].box),
                    m.Swap(
                        array_visual[i].original_index_label,
                        array_visual[min_index].original_index_label,
                    ),
                ]

                self.play(*swap_animations)
                unsorted_array[i], unsorted_array[min_index] = (
                    unsorted_array[min_index],
                    unsorted_array[i],
                )
                (
                    array_visual.elements[i].value,
                    array_visual.elements[min_index].value,
                ) = (
                    array_visual.elements[min_index].value,
                    array_visual.elements[i].value,
                )
                array_visual.elements[i].box, array_visual.elements[min_index].box = (
                    array_visual.elements[min_index].box,
                    array_visual.elements[i].box,
                )
                (
                    array_visual.elements[i].original_index_label,
                    array_visual.elements[min_index].original_index_label,
                ) = (
                    array_visual.elements[min_index].original_index_label,
                    array_visual.elements[i].original_index_label,
                )
                self.play(clear_highlight(array_visual[min_index]))

            self.play(mark_sorted(array_visual[i]))

        if i_pointer.visible:
            self.play(i_pointer.hide())
        self.play(mark_sorted(array_visual[-1]))
        self.wait(1)


class BubbleSortScene(m.Scene):
    def construct(self) -> None:
        """Animates the Bubble Sort algorithm."""

        unsorted_array: list[int] = [5, 2, 9, 5, 1]
        array_visual = create_array_visual(unsorted_array)

        title = m.Text("Bubble Sort").next_to(array_visual.group, m.UP, buff=1)

        self.add(title)
        self.play(m.Create(array_visual.group))
        self.wait(0.5)

        i_pointer = Pointer("i", color=COLOR_SCHEME["pointer_i"])
        j_pointer = Pointer("j", color=COLOR_SCHEME["pointer_j"])

        n = len(array_visual)
        for i in range(n):
            for j in range(n - i - 1):
                current_element = array_visual[j]
                next_element = array_visual[j + 1]

                if i_pointer.visible:
                    self.play(i_pointer.move_to(current_element.box))
                else:
                    i_pointer.place_at(current_element.box)
                    self.play(i_pointer.show())

                if j_pointer.visible:
                    self.play(j_pointer.move_to(next_element.box))
                else:
                    j_pointer.place_at(next_element.box)
                    self.play(j_pointer.show())

                self.play(
                    highlight_element(current_element, COLOR_SCHEME["comparison"]),
                    highlight_element(next_element, COLOR_SCHEME["comparison"]),
                )
                self.wait(0.2)

                if unsorted_array[j] > unsorted_array[j + 1]:
                    swap_animations: list[m.Animation] = [
                        m.Swap(current_element.value, next_element.value),
                        m.Swap(current_element.box, next_element.box),
                        m.Swap(
                            current_element.original_index_label,
                            next_element.original_index_label,
                        ),
                    ]

                    self.play(*swap_animations)
                    unsorted_array[j], unsorted_array[j + 1] = (
                        unsorted_array[j + 1],
                        unsorted_array[j],
                    )
                    (
                        array_visual.elements[j].value,
                        array_visual.elements[j + 1].value,
                    ) = (
                        array_visual.elements[j + 1].value,
                        array_visual.elements[j].value,
                    )
                    array_visual.elements[j].box, array_visual.elements[j + 1].box = (
                        array_visual.elements[j + 1].box,
                        array_visual.elements[j].box,
                    )
                    (
                        array_visual.elements[j].original_index_label,
                        array_visual.elements[j + 1].original_index_label,
                    ) = (
                        array_visual.elements[j + 1].original_index_label,
                        array_visual.elements[j].original_index_label,
                    )
                    self.play(clear_highlight(current_element))
                else:
                    self.play(clear_highlight(current_element))
                    self.play(clear_highlight(next_element))
                self.wait(0.1)
            self.play(mark_sorted(array_visual[n - i - 1]))
        if i_pointer.visible:
            self.play(i_pointer.hide())
        if j_pointer.visible:
            self.play(j_pointer.hide())
        self.wait(1)
