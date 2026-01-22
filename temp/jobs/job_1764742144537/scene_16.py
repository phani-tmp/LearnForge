
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 16: Final Output Generatio", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup: Decoder Output Vector
        # Representation: A vertical stack of squares representing the hidden state
        decoder_output = VGroup(*[
            Square(side_length=0.4, fill_opacity=1, fill_color=TEAL, stroke_width=1)
            for _ in range(4)
        ]).arrange(DOWN, buff=0).shift(LEFT * 4)
        dec_label = Text("Decoder Output", font_size=24).next_to(decoder_output, UP)
        # 2. Setup: Linear Layer
        # Representation: A rectangular box acting as the projection matrix
        linear_layer = Rectangle(height=3, width=1.5, color=WHITE)
        linear_layer.next_to(decoder_output, RIGHT, buff=1.5)
        linear_label = Text("Linear\nProjection", font_size=20, line_spacing=1).move_to(linear_layer)
        # 3. Setup: Logits (The Vocabulary Scores)
        # Representation: A bar chart with positive and negative values
        # Values chosen to show contrast (some negative, one clearly winning)
        logit_values = [0.5, -1.0, 2.0, 0.2, -0.5, 1.2]
        vocab_baseline = Line(start=LEFT, end=RIGHT*4).next_to(linear_layer, RIGHT, buff=1).shift(DOWN * 0.5)
        logit_bars = VGroup()
        for i, val in enumerate(logit_values):
            h = abs(val) * 0.5  # Scale height for visual balance
            color = BLUE if val >= 0 else GREY
            bar = Rectangle(height=h, width=0.4, fill_opacity=0.8, fill_color=color, stroke_width=0)
            # Position relative to baseline (up for positive, down for negative)
            x_pos = vocab_baseline.get_start() + RIGHT * (i * 0.6 + 0.3)
            if val >= 0:
                bar.move_to([x_pos[0], vocab_baseline.get_y() + h/2, 0])
            else:
                bar.move_to([x_pos[0], vocab_baseline.get_y() - h/2, 0])
            logit_bars.add(bar)
        logits_label = Text("Logits", font_size=24).next_to(logit_bars, UP, buff=0.5)
        # 4. Setup: Probabilities (Softmax Output)
        # Logic: Normalize logits to sum to 1 (all positive)
        exps = [math.exp(v) for v in logit_values]
        sum_exps = sum(exps)
        probs = [e / sum_exps for e in exps]
        prob_bars = VGroup()
        for i, p in enumerate(probs):
            h = p * 5  # Scale up significantly so small probabilities are visible
            bar = Rectangle(height=h, width=0.4, fill_opacity=1, fill_color=GREEN, stroke_width=0)
            # Align bottom of bar to baseline
            x_pos = vocab_baseline.get_start() + RIGHT * (i * 0.6 + 0.3)
            bar.move_to([x_pos[0], vocab_baseline.get_y() + h/2, 0])
            prob_bars.add(bar)
        softmax_label = Text("Softmax", font_size=24).next_to(prob_bars, UP, buff=0.5)
        # 5. Setup: Final Selection
        max_idx = probs.index(max(probs))
        winner_bar = prob_bars[max_idx]
        output_label = Text("Final Output", font_size=24, color=YELLOW).next_to(winner_bar, UP)
        # --- Animation Sequence ---
        # Scene 1: Show Decoder Output and Linear Layer
        self.play(
            FadeIn(decoder_output),
            Write(dec_label),
            Create(linear_layer),
            Write(linear_label),
            run_time=1.5
        )
        # Scene 2: Projection (Decoder Output moves into Linear, Logits appear)
        # Visual metaphor: Vector enters matrix, expanded vocabulary vector exits
        self.play(
            decoder_output.animate.move_to(linear_layer.get_center()).scale(0.1).set_opacity(0),
            run_time=0.8
        )
        self.play(
            Create(vocab_baseline),
            LaggedStart(*[GrowFromCenter(bar) for bar in logit_bars], lag_ratio=0.1),
            Write(logits_label),
            run_time=1.2
        )
        self.wait(0.5)
        # Scene 3: Softmax (Logits transform to Probabilities)
        # Visual metaphor: Bars normalize (negative bars flip up/shrink, winner grows)
        self.play(
            ReplacementTransform(logit_bars, prob_bars),
            Transform(logits_label, softmax_label),
            run_time=1.5
        )
        # Scene 4: Selection
        # Highlight the token with the highest probability
        self.play(
            prob_bars[max_idx].animate.set_color(YELLOW),
            Write(output_label),
            run_time=1
        )
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
