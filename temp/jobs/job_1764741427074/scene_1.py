
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 1: The Limitations of Sequ", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the scene elements
        # Inputs: Represented as Blue Squares (x1, x2, ...)
        inputs = VGroup(*[Square(side_length=0.8, color=BLUE) for _ in range(5)])
        inputs.arrange(RIGHT, buff=1.2)
        inputs.shift(DOWN * 1.5)
        input_labels = VGroup(*[Text(f"x{i+1}", font_size=24) for i in range(5)])
        for label, box in zip(input_labels, inputs):
            label.move_to(box.get_center())
        # Hidden States: Represented as Teal Circles (h1, h2, ...)
        hiddens = VGroup(*[Circle(radius=0.4, color=TEAL) for _ in range(5)])
        for i, h in enumerate(hiddens):
            h.move_to(inputs[i].get_center() + UP * 2.5)
        hidden_labels = VGroup(*[Text(f"h{i+1}", font_size=24) for i in range(5)])
        for label, circ in zip(hidden_labels, hiddens):
            label.move_to(circ.get_center())
        # Title
        title = Text("RNN: Sequential Computation", font_size=32, color=WHITE)
        title.to_edge(UP)
        # Show Inputs first
        self.play(
            Write(title),
            FadeIn(inputs, shift=UP),
            FadeIn(input_labels),
            run_time=1
        )
        # Sequential Processing Animation
        # We iterate through steps to show that h_t depends on h_{t-1}
        prev_hidden = None
        recurrent_arrows = VGroup()
        for i in range(5):
            # Arrow from Input to Hidden (Vertical)
            in_arrow = Arrow(
                start=inputs[i].get_top(), 
                end=hiddens[i].get_bottom(), 
                buff=0.1, 
                color=GREY, 
                stroke_width=2
            )
            # Arrow from Previous Hidden to Current Hidden (Horizontal/Recurrent)
            rec_arrow = None
            if prev_hidden is not None:
                rec_arrow = Arrow(
                    start=prev_hidden.get_right(), 
                    end=hiddens[i].get_left(), 
                    buff=0.1, 
                    color=YELLOW, # Highlight the dependency
                    max_tip_length_to_length_ratio=0.15
                )
                recurrent_arrows.add(rec_arrow)
            # Animate the dependency flow
            # 1. Input flows up
            # 2. Recurrent state flows right (if not first)
            animations = [Create(in_arrow)]
            if rec_arrow:
                animations.append(Create(rec_arrow))
            self.play(*animations, run_time=0.4)
            # Reveal the hidden state only after arrows arrive
            self.play(
                FadeIn(hiddens[i]), 
                Write(hidden_labels[i]),
                hiddens[i].animate.set_fill(TEAL, opacity=0.5),
                run_time=0.3
            )
            prev_hidden = hiddens[i]
        # Emphasize the limitation
        # The chain of yellow arrows represents the bottleneck
        bottleneck_label = Text("Waiting for previous step...", color=YELLOW, font_size=24)
        bottleneck_label.next_to(recurrent_arrows, UP, buff=0.2)
        self.play(
            recurrent_arrows.animate.set_stroke(width=6),
            FadeIn(bottleneck_label, shift=DOWN),
            run_time=1
        )
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
