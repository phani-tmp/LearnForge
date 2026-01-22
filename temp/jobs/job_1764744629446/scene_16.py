
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 16: Final Output Generatio", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Set seed for reproducibility
        random.seed(42)
        # Data Generation
        vocab_size = 12
        # Generate random logit values, making one distinctly larger to be the "winner"
        logit_values = [random.uniform(-1.5, 1.5) for _ in range(vocab_size)]
        logit_values[7] = 3.0  # The winner
        # Calculate Softmax probabilities manually
        exps = [math.exp(v) for v in logit_values]
        sum_exps = sum(exps)
        prob_values = [e / sum_exps for e in exps]
        # 1. Setup Decoder Output Vector
        # Represented as a stack of squares
        vec_height = 4
        decoder_squares = VGroup(*[
            Square(side_length=0.6, fill_opacity=1, color=BLUE, stroke_color=WHITE, stroke_width=2)
            for _ in range(vec_height)
        ]).arrange(DOWN, buff=0).move_to(LEFT * 4)
        decoder_label = Text("Decoder Output", font_size=24, color=BLUE).next_to(decoder_squares, UP)
        # 2. Setup Linear Projection (Logits)
        # Represented as bars centered on an axis (values can be negative)
        logit_axis = Line(start=LEFT*2, end=RIGHT*5, color=GREY).shift(DOWN * 0.5)
        logit_bars = VGroup()
        for i, val in enumerate(logit_values):
            # Bar height scaled for visibility
            bar_height = abs(val) * 0.6
            bar = Rectangle(
                width=0.4, 
                height=bar_height, 
                fill_opacity=1, 
                color=YELLOW
            )
            # Position based on sign
            if val >= 0:
                bar.move_to(logit_axis.point_from_proportion((i + 0.5)/vocab_size), aligned_edge=DOWN)
            else:
                bar.move_to(logit_axis.point_from_proportion((i + 0.5)/vocab_size), aligned_edge=UP)
            logit_bars.add(bar)
        linear_label = Text("Linear Projection", font_size=30, color=YELLOW).next_to(logit_axis, UP, buff=2)
        logits_text = Text("Logits", font_size=24, color=YELLOW).next_to(logit_bars, DOWN, buff=1.5)
        # 3. Setup Softmax (Probabilities)
        # Represented as bars on a bottom axis (0 to 1)
        prob_axis = Line(start=LEFT*2, end=RIGHT*5, color=GREY).shift(DOWN * 2)
        prob_bars = VGroup()
        for i, val in enumerate(prob_values):
            # Scale height: max prob usually < 1, so we scale up for visibility
            # Let's make the max bar height around 3 units for visual clarity
            display_height = val * 5 
            bar = Rectangle(
                width=0.4, 
                height=display_height, 
                fill_opacity=1, 
                color=GREEN
            )
            # Align to bottom axis (prob_axis position needs adjustment to match)
            # Actually, let's just arrange them and place them
            prob_bars.add(bar)
        # Position prob bars exactly where logit bars were horizontally, but aligned to a common baseline
        for i, bar in enumerate(prob_bars):
            x_pos = logit_axis.point_from_proportion((i + 0.5)/vocab_size)[0]
            bar.move_to([x_pos, -1.5, 0], aligned_edge=DOWN)
        softmax_label = Text("Softmax", font_size=30, color=GREEN).next_to(prob_bars, UP, buff=2)
        probs_text = Text("Probabilities", font_size=24, color=GREEN).next_to(prob_bars, DOWN, buff=0.5)
        # 4. Final Output
        winner_index = 7
        winner_bar = prob_bars[winner_index]
        # Create a highlight box or arrow
        highlight = SurroundingRectangle(winner_bar, color=TEAL, buff=0.1)
        output_word = Text("Translation", font_size=36, color=TEAL).next_to(highlight, UP, buff=0.5)
        # ANIMATION SEQUENCE
        # Step 1: Introduce Decoder Output (2s)
        self.play(
            FadeIn(decoder_squares, shift=RIGHT), 
            Write(decoder_label),
            run_time=1.5
        )
        self.wait(0.5)
        # Step 2: Linear Projection (Decoder Vec -> Logits) (4s)
        # Move vector to center and transform into bars
        self.play(
            ReplacementTransform(decoder_squares, logit_bars),
            FadeOut(decoder_label),
            FadeIn(logit_axis),
            Write(linear_label),
            Write(logits_text),
            run_time=3.0
        )
        self.wait(1.0)
        # Step 3: Softmax (Logits -> Probabilities) (4s)
        # Transform yellow bars (logits) to green bars (probs)
        # Change label
        self.play(
            ReplacementTransform(logit_bars, prob_bars),
            ReplacementTransform(linear_label, softmax_label),
            ReplacementTransform(logits_text, probs_text),
            FadeOut(logit_axis), # Remove the centered axis
            run_time=3.0
        )
        self.wait(1.0)
        # Step 4: Selection (3.36s)
        # Highlight the winner
        self.play(
            Create(highlight),
            Write(output_word),
            run_time=1.5
        )
        self.wait(1.86)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(13.36)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
