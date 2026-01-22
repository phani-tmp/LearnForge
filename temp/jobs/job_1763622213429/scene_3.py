
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Demonstrate how Multi-Head Att", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Input: A token entering the model
        input_text = Text("Input", font_size=24, color=WHITE)
        input_box = Rectangle(width=1.5, height=1, color=WHITE).surround(input_text)
        input_group = VGroup(input_box, input_text).to_edge(LEFT, buff=1)
        # 2. Setup Heads: Parallel layers representing different linguistic features
        # Head 1: Blue (Syntax/Grammar)
        head_1 = Rectangle(width=2.5, height=0.8, color=BLUE)
        label_1 = Text("Grammar", font_size=20, color=BLUE).move_to(head_1)
        group_1 = VGroup(head_1, label_1)
        # Head 2: Green (Context/Reference)
        head_2 = Rectangle(width=2.5, height=0.8, color=GREEN)
        label_2 = Text("Context", font_size=20, color=GREEN).move_to(head_2)
        group_2 = VGroup(head_2, label_2)
        # Head 3: Red (Meaning/Semantics)
        head_3 = Rectangle(width=2.5, height=0.8, color=RED)
        label_3 = Text("Meaning", font_size=20, color=RED).move_to(head_3)
        group_3 = VGroup(head_3, label_3)
        # Arrange heads vertically in the center
        heads_group = VGroup(group_1, group_2, group_3).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        # 3. Setup Output: The combined representation
        out_text = Text("Unified", font_size=24, color=YELLOW)
        out_box = Rectangle(width=1.5, height=1, color=YELLOW).surround(out_text)
        out_group = VGroup(out_box, out_text).to_edge(RIGHT, buff=1)
        # 4. Setup Arrows
        arrows_in = VGroup(
            Arrow(input_box.get_right(), head_1.get_left(), color=WHITE, buff=0.1),
            Arrow(input_box.get_right(), head_2.get_left(), color=WHITE, buff=0.1),
            Arrow(input_box.get_right(), head_3.get_left(), color=WHITE, buff=0.1)
        )
        arrows_out = VGroup(
            Arrow(head_1.get_right(), out_box.get_left(), color=WHITE, buff=0.1),
            Arrow(head_2.get_right(), out_box.get_left(), color=WHITE, buff=0.1),
            Arrow(head_3.get_right(), out_box.get_left(), color=WHITE, buff=0.1)
        )
        # Title
        title = Text("Multi-Head Attention: Parallel Processing", font_size=30).to_edge(UP)
        # --- ANIMATION SEQUENCE (approx 7 seconds) ---
        # Step 1: Introduce title and input (1.5s)
        self.play(Write(title), Create(input_group), run_time=1.5)
        # Step 2: Split input into parallel heads (2s)
        self.play(
            LaggedStart(
                GrowArrow(arrows_in[0]), GrowArrow(arrows_in[1]), GrowArrow(arrows_in[2]),
                lag_ratio=0.2
            ),
            FadeIn(heads_group, shift=RIGHT),
            run_time=2
        )
        # Step 3: Emphasize simultaneous processing (1s)
        self.play(
            heads_group.animate.scale(1.1).set_color(YELLOW),
            run_time=0.5
        )
        self.play(
            heads_group.animate.scale(1/1.1), # Return to original size
            # Reset colors manually since set_color overwrote them
            head_1.animate.set_color(BLUE), label_1.animate.set_color(BLUE),
            head_2.animate.set_color(GREEN), label_2.animate.set_color(GREEN),
            head_3.animate.set_color(RED), label_3.animate.set_color(RED),
            run_time=0.5
        )
        # Step 4: Merge into final output (2s)
        self.play(
            LaggedStart(
                GrowArrow(arrows_out[0]), GrowArrow(arrows_out[1]), GrowArrow(arrows_out[2]),
                lag_ratio=0.2
            ),
            Create(out_group),
            run_time=2
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
