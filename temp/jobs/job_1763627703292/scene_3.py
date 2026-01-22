
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Demonstrate the interaction of", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup - Title
        title = Text("Self-Attention Mechanism", font_size=36, color=WHITE).to_edge(UP)
        self.play(Write(title), run_time=1)
        # 1. Initialize Components
        # Query (Blue) and Key (Green) on the left
        q_box = Rectangle(height=1, width=1.5, color=BLUE).move_to(LEFT * 4 + UP * 1.5)
        q_lbl = Text("Query", font_size=24, color=BLUE).move_to(q_box)
        q_grp = VGroup(q_box, q_lbl)
        k_box = Rectangle(height=1, width=1.5, color=GREEN).move_to(LEFT * 4 + DOWN * 1.5)
        k_lbl = Text("Key", font_size=24, color=GREEN).move_to(k_box)
        k_grp = VGroup(k_box, k_lbl)
        # Value (Yellow) at bottom center
        v_box = Rectangle(height=1, width=1.5, color=YELLOW).move_to(DOWN * 2.5)
        v_lbl = Text("Value", font_size=24, color=YELLOW).move_to(v_box)
        v_grp = VGroup(v_box, v_lbl)
        self.play(
            FadeIn(q_grp, shift=RIGHT),
            FadeIn(k_grp, shift=RIGHT),
            FadeIn(v_grp, shift=UP),
            run_time=1.5
        )
        # 2. Interaction: Query + Key -> Attention Score
        score_circle = Circle(radius=0.8, color=RED).move_to(LEFT * 0.5)
        score_lbl = Text("Score", font_size=20, color=RED).move_to(score_circle)
        score_grp = VGroup(score_circle, score_lbl)
        # Arrows connecting Q and K to Score
        arrow_q = Arrow(start=q_box.get_right(), end=score_circle.get_top(), color=BLUE, buff=0.1)
        arrow_k = Arrow(start=k_box.get_right(), end=score_circle.get_bottom(), color=GREEN, buff=0.1)
        self.play(
            Create(arrow_q),
            Create(arrow_k),
            run_time=1
        )
        self.play(
            FadeIn(score_grp, scale=0.5),
            run_time=1
        )
        # 3. Interaction: Score + Value -> Output
        output_box = Square(side_length=1.5, color=WHITE).move_to(RIGHT * 4)
        output_lbl = Text("Output", font_size=24, color=WHITE).move_to(output_box)
        output_grp = VGroup(output_box, output_lbl)
        # Arrows connecting Score and Value to Output
        arrow_score = Arrow(start=score_circle.get_right(), end=output_box.get_left(), color=RED, buff=0.1)
        arrow_v = Arrow(start=v_box.get_right(), end=output_box.get_bottom(), color=YELLOW, buff=0.1)
        self.play(
            Create(arrow_score),
            Create(arrow_v),
            run_time=1
        )
        self.play(
            Transform(score_grp.copy(), output_grp), # Visual effect: Score travels to output
            Transform(v_grp.copy(), output_grp),     # Visual effect: Value travels to output
            run_time=1.5
        )
        # Finalize Output visualization
        self.add(output_grp)
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
