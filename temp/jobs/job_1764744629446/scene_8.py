
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 8: The Softmax Step and We", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # SLO 8: The Softmax Step and Weighted Sums in Attention
        # Duration: ~13 seconds
        # Style: 3Blue1Brown (Clean, Geometric, No Text)
        # 1. Setup Objects
        # Raw scores (Simulating Q dot K results)
        raw_text_vals = ["2.0", "8.0", "1.0"]
        raw_scores = VGroup(*[Text(t, font_size=36) for t in raw_text_vals])
        raw_scores.arrange(DOWN, buff=1.5)
        raw_scores.move_to(LEFT * 5)
        score_label = Text("Raw Scores", font_size=24, color=BLUE).next_to(raw_scores, UP)
        # Softmax probabilities (Normalized)
        # 8.0 is dominant, so it gets high probability
        prob_text_vals = ["0.05", "0.90", "0.05"]
        probs = VGroup(*[Text(t, font_size=36, color=YELLOW) for t in prob_text_vals])
        for i, p in enumerate(probs):
            p.move_to(raw_scores[i].get_center())
        # Visual bars for probabilities (The "Weights")
        # The middle bar is full width, others are tiny
        bar_widths = [0.5, 4.0, 0.5]
        bars = VGroup()
        for i, w in enumerate(bar_widths):
            # Create a rectangle representing the weight magnitude
            bar = Rectangle(height=0.6, width=0.1, fill_color=TEAL, fill_opacity=0.8, stroke_width=0)
            # Target shape for animation
            target_bar = Rectangle(height=0.6, width=w, fill_color=TEAL, fill_opacity=0.8, stroke_width=0)
            target_bar.move_to(raw_scores[i].get_center() + RIGHT * 1.5)
            # Align left edge for growth animation
            target_bar.align_to(raw_scores[i].get_center() + RIGHT * 0.5, LEFT)
            # Initial state (invisible/small)
            bar.replace(target_bar, stretch=True)
            bar.stretch_to_fit_width(0.01)
            bar.align_to(target_bar, LEFT)
            bars.add(bar)
        softmax_label = Text("Softmax", font_size=24, color=YELLOW).next_to(bars, UP)
        # Value Vectors (Represented as Squares)
        # We use distinct colors to show mixing
        val_colors = [RED, GREEN, BLUE]
        values = VGroup()
        for i, color in enumerate(val_colors):
            # A square representing a vector
            sq = Square(side_length=0.8, fill_color=color, fill_opacity=0.5, stroke_color=color, stroke_width=2)
            sq.next_to(bars[1], RIGHT, buff=3) # Align all to the right column initially
            sq.shift(UP * (1 - i) * 2.5) # Spread them out vertically matching rows
            values.add(sq)
        val_label = Text("Values", font_size=24, color=WHITE).next_to(values, UP)
        # Weighted Values (Scaled by Softmax)
        weighted_values = VGroup()
        for i, sq in enumerate(values):
            # Copy original
            w_sq = sq.copy()
            # Scale based on probability (approximate visual scaling)
            scale_factor = 0.2 if i != 1 else 1.0 
            w_sq.scale(scale_factor)
            # Adjust opacity to represent weight
            w_sq.set_fill(opacity=scale_factor * 0.8)
            weighted_values.add(w_sq)
        # Final Output (Weighted Sum)
        # It should look like the middle vector (Green) but slightly mixed
        final_sum = Square(side_length=0.8, fill_color=GREEN, fill_opacity=0.9, stroke_color=WHITE, stroke_width=2)
        final_sum.move_to(RIGHT * 5)
        output_label = Text("Context Vector", font_size=24).next_to(final_sum, UP)
        plus_signs = VGroup(
            Text("+", font_size=36).move_to((weighted_values[0].get_center() + weighted_values[1].get_center())/2),
            Text("+", font_size=36).move_to((weighted_values[1].get_center() + weighted_values[2].get_center())/2)
        )
        # 2. Animation Sequence
        # Scene Start: Show Raw Scores
        self.play(
            Write(raw_scores),
            FadeIn(score_label),
            run_time=1.5
        )
        # Step 1: Softmax (Transform Scores to Probabilities and Grow Bars)
        # We animate the text changing and the bars growing simultaneously
        target_bars = bars.copy()
        for i, w in enumerate(bar_widths):
            target_bars[i].stretch_to_fit_width(w, about_edge=LEFT)
        self.play(
            Transform(raw_scores, probs),
            Transform(score_label, softmax_label),
            Transform(bars, target_bars),
            run_time=2.5
        )
        self.wait(0.5)
        # Step 2: Introduce Values
        self.play(
            FadeIn(values),
            FadeIn(val_label),
            run_time=1.5
        )
        # Step 3: Weighting (Scale the Values)
        # The bars "pushed" the influence onto the values
        self.play(
            Transform(values, weighted_values),
            FadeOut(bars), # Bars fade as their info is transferred
            FadeOut(raw_scores), # Numbers fade
            run_time=2.0
        )
        # Step 4: Summation
        # Move the weighted values together to merge
        self.play(
            values[0].animate.move_to(final_sum.get_center()),
            values[1].animate.move_to(final_sum.get_center()),
            values[2].animate.move_to(final_sum.get_center()),
            FadeIn(output_label),
            run_time=2.0
        )
        # Final Merge Flash
        self.play(
            ReplacementTransform(values, final_sum),
            run_time=1.0
        )
        self.wait(2.0)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(13.144)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
