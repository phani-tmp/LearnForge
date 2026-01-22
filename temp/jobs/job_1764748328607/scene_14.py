
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 14: Final Output Generatio", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup main objects
        # 1. Hidden State Vector (The input)
        vector_box = VGroup(*[
            Rectangle(height=0.5, width=0.5, fill_opacity=0.9, color=BLUE, stroke_color=WHITE, stroke_width=2)
            for _ in range(8)
        ]).arrange(DOWN, buff=0)
        vector_box.to_edge(LEFT, buff=1)
        vector_label = Text("Hidden State", font_size=24, color=BLUE).next_to(vector_box, UP)
        # 2. Vocabulary Matrix (The projection weights)
        # Represented as a dense grid
        matrix_rect = Rectangle(height=5, width=3, color=GREEN, fill_opacity=0.2)
        matrix_grid = VGroup()
        for i in range(1, 6): # Vertical lines
            line = Line(matrix_rect.get_top() + (RIGHT * (i * 0.5 - 1.5)), 
                        matrix_rect.get_bottom() + (RIGHT * (i * 0.5 - 1.5)), 
                        color=GREEN, stroke_opacity=0.5)
            matrix_grid.add(line)
        for i in range(1, 10): # Horizontal lines
            line = Line(matrix_rect.get_left() + (DOWN * (i * 0.5 - 2.5)), 
                        matrix_rect.get_right() + (DOWN * (i * 0.5 - 2.5)), 
                        color=GREEN, stroke_opacity=0.5)
            matrix_grid.add(line)
        vocab_matrix = VGroup(matrix_rect, matrix_grid).next_to(vector_box, RIGHT, buff=1)
        vocab_label = Text("Vocabulary Matrix", font_size=24, color=GREEN).next_to(vocab_matrix, UP)
        # 3. Logits (The raw output)
        # Create axes for bar chart
        axes = Axes(
            x_range=[0, 12, 1],
            y_range=[-4, 6, 2],
            x_length=8,
            y_length=5,
            axis_config={"include_tip": False, "color": GREY},
            x_axis_config={"stroke_opacity": 0} # Hide x axis line mostly
        )
        axes.center()
        # Raw Logit Values (jagged, positive and negative)
        raw_heights = [1.5, -2.0, 0.5, -3.0, 4.5, -1.0, 2.0, -0.5, 0.8, -1.5, 3.0, -2.5]
        logit_bars = VGroup()
        for i, h in enumerate(raw_heights):
            color = RED if h < 0 else BLUE
            bar = Rectangle(
                width=0.5, 
                height=abs(h), 
                fill_opacity=0.8, 
                color=color, 
                stroke_width=1
            )
            # Position bar based on height (if negative, it grows down from 0, if positive, up from 0)
            if h >= 0:
                bar.move_to(axes.c2p(i + 0.5, h/2))
            else:
                bar.move_to(axes.c2p(i + 0.5, h/2))
            logit_bars.add(bar)
        logits_label = Text("Logits (Raw Scores)", font_size=32).to_edge(UP)
        # 4. Probability Distribution (Post-Softmax)
        # All positive, sum to 1 visual (scaled up for visibility)
        # Index 4 was 4.5 (highest), so it becomes the winner
        prob_heights = [0.2, 0.1, 0.2, 0.05, 5.0, 0.1, 1.5, 0.1, 0.3, 0.1, 2.0, 0.05]
        prob_bars = VGroup()
        for i, h in enumerate(prob_heights):
            bar = Rectangle(
                width=0.5, 
                height=h, 
                fill_opacity=0.9, 
                color=TEAL, 
                stroke_width=1
            )
            bar.move_to(axes.c2p(i + 0.5, h/2)) # All positive now, growing from 0
            prob_bars.add(bar)
        softmax_label = Text("Softmax Probabilities", font_size=32).to_edge(UP)
        sum_label = Text("Sum = 1.0", font_size=24, color=YELLOW).next_to(axes, RIGHT)
        # Final Token
        winner_idx = 4
        winner_bar = prob_bars[winner_idx]
        prediction_text = Text("galaxy", font_size=48, color=YELLOW).move_to(winner_bar.get_top() + UP * 1)
        # --- ANIMATION SEQUENCE (Total ~15.64s) ---
        # 1. Intro: Hidden State meets Matrix (3s)
        self.play(
            FadeIn(vector_box, shift=RIGHT),
            Write(vector_label),
            run_time=1.5
        )
        self.play(
            FadeIn(vocab_matrix, shift=LEFT),
            Write(vocab_label),
            run_time=1.5
        )
        # 2. Projection: Vector passes through Matrix to become Logits (4s)
        # Group vector and matrix, transform into logits chart
        projection_group = VGroup(vector_box, vocab_matrix, vector_label, vocab_label)
        self.play(
            ReplacementTransform(projection_group, logit_bars),
            Create(axes),
            Write(logits_label),
            run_time=3
        )
        self.wait(1)
        # 3. Softmax: Exponentiate and Normalize (5s)
        # Visual trick: "Exp" text slides down, bars fix themselves
        exp_label = Text("exp()", font_size=40, color=YELLOW).move_to(axes.c2p(6, 3))
        self.play(FadeIn(exp_label, scale=0.5), run_time=0.5)
        # Transform negative bars (RED) to small positive bars (TEAL) and tall bars adjust
        self.play(
            Transform(logit_bars, prob_bars),
            ReplacementTransform(logits_label, softmax_label),
            FadeOut(exp_label),
            run_time=2.5
        )
        self.play(
            Write(sum_label),
            # Highlight the bars slightly
            prob_bars.animate.set_stroke(WHITE, 2),
            run_time=1.5
        )
        self.wait(0.5)
        # 4. Selection: Pick the winner (3.64s)
        # Focus on the winner bar
        other_bars = VGroup(*[bar for i, bar in enumerate(prob_bars) if i != winner_idx])
        target_bar = prob_bars[winner_idx]
        self.play(
            other_bars.animate.set_opacity(0.2),
            target_bar.animate.set_color(YELLOW).set_opacity(1),
            FadeOut(axes),
            FadeOut(sum_label),
            run_time=1.5
        )
        # Morph bar into text
        self.play(
            Transform(target_bar, prediction_text),
            FadeOut(softmax_label),
            run_time=1.5
        )
        self.wait(0.64)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(15.64)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
