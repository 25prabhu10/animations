from __future__ import annotations

import manim as m


class SelectionSortScene(m.Scene):
    @staticmethod
    def create_pointer(position: m.Mobject, label_text: str) -> m.VGroup:
        """Creates a pointer with a label below the given position."""
        pointer = m.Triangle(fill_opacity=1, color=m.RED).scale(0.2)
        pointer.next_to(position, m.DOWN, buff=0.2)
        label = m.Text(label_text, font_size=24).next_to(pointer, m.DOWN * 0.2)
        return m.VGroup(pointer, label)

    def construct(self) -> None:
        """Animates the Selection Sort algorithm."""
        unsorted_array: list[int] = [5, 2, 9, 5, 1]
        array_len = len(unsorted_array)

        boxes = m.VGroup()

        for index, element in enumerate(unsorted_array):
            num = m.Integer(element, color=m.WHITE).scale(1)
            box = m.SurroundingRectangle(
                num,
                corner_radius=0.15,
                color=m.WHITE,
                buff=m.MED_LARGE_BUFF,
            )
            og_idx = (
                m.Integer(index, color=m.YELLOW).next_to(box, m.UR, buff=0).scale(0.5)
            )
            idx = (
                m.Integer(index, color=m.BLUE).next_to(box, m.DOWN, buff=0.2).scale(0.8)
            )
            boxes.add(m.VGroup(num, box, og_idx, idx))

        title = m.Text("Selection Sort").next_to(boxes, m.UP, buff=1)

        self.add(title)
        self.play(m.Create(boxes.arrange(m.RIGHT)))

        for i in range(array_len - 1):
            min_index = i

            i_pointer = SelectionSortScene.create_pointer(boxes[i], "i")
            self.play(m.Create(i_pointer))
            self.wait(0.5)

            for j in range(i + 1, array_len):
                j_pointer = SelectionSortScene.create_pointer(boxes[j], "j")
                self.play(m.Create(j_pointer))
                self.wait(0.5)

                if unsorted_array[j] < unsorted_array[min_index]:
                    self.play(boxes[min_index][1].animate.set_fill(opacity=0))
                    min_index = j
                    self.play(boxes[min_index][1].animate.set_fill(m.RED, opacity=0.4))

                else:
                    self.play(boxes[j][1].animate.set_fill(opacity=0))

                self.play(m.FadeOut(j_pointer))

            if min_index != i:
                self.play(
                    m.Swap(boxes[i][0], boxes[min_index][0]),
                    m.Swap(boxes[i][1], boxes[min_index][1]),
                    m.Swap(boxes[i][2], boxes[min_index][2]),
                )
                unsorted_array[i], unsorted_array[min_index] = (
                    unsorted_array[min_index],
                    unsorted_array[i],
                )
                boxes[i][0], boxes[min_index][0] = boxes[min_index][0], boxes[i][0]
                boxes[i][1], boxes[min_index][1] = boxes[min_index][1], boxes[i][1]
                boxes[i][2], boxes[min_index][2] = boxes[min_index][2], boxes[i][2]

            self.play(boxes[i][1].animate.set_fill(m.GREEN, opacity=0.4))
            self.play(m.FadeOut(i_pointer))
        self.play(boxes[array_len - 1][1].animate.set_fill(m.GREEN, opacity=0.4))
        self.wait(1)
