
from manim import *
import numpy as np
import random
import math

# Optional imports (will work if installed)
try:
    from manim_physics import *
except ImportError:
    pass
try:
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Create the initial vector data (Raw values)
        raw_values = [12, 5, -3, 8, 0]
        # Create the target vector data (Normalized values - illustrative)
        norm_values = [1.4, 0.2, -1.2, 0.8, -1.2]
        # 1. VISUAL SETUP: The Token Vector
        # Create a vertical column of squares representing features of one token
        vector_group = VGroup()
        for val in raw_values:
            # Outer box
            box = Square(side_length=1.2)
            box.set_fill(BLUE, opacity=0.5)
            box.set_stroke(WHITE, width=2)
            # Value text
            num = Text(str(val), font_size=36, color=WHITE)
            # Group box and number
            cell = VGroup(box, num)
            vector_group.add(cell)
        vector_group.arrange(DOWN, buff=0)
        vector_group.move_to(LEFT * 3)
        # Labels
        token_label = Text("Single Token Vector", font_size=32, color=BLUE_A)
        token_label.next_to(vector_group, UP, buff=0.5)
        feature_brace = Brace(vector_group, RIGHT)
        feature_text = Text("Features (d_model)", font_size=24, color=GREY_A)
        feature_text.next_to(feature_brace, RIGHT)
        # 2. ANIMATION: Intro
        # Narration: "Once added, the 'Norm' step applies Layer Normalization."
        self.play(
            FadeIn(vector_group, shift=UP),
            Write(token_label),
            run_time=2.0
        )
        self.play(
            Create(feature_brace),
            FadeIn(feature_text),
            run_time=1.5
        )
        # 3. VISUAL SETUP: Statistics Calculation
        # Narration: "Unlike Batch Normalization, this computes the mean and variance..."
        stats_box = Rectangle(width=5, height=3.5, color=WHITE)
        stats_box.set_fill(BLACK, opacity=0.8) # Background to pop
        stats_box.move_to(RIGHT * 3)
        stats_header = Text("Statistics", font_size=36, color=YELLOW)
        stats_header.next_to(stats_box.get_top(), DOWN, buff=0.3)
        mu_text = Text("Mean (μ)", font_size=32, color=WHITE)
        sigma_text = Text("Variance (σ²)", font_size=32, color=WHITE)
        stats_content = VGroup(mu_text, sigma_text).arrange(DOWN, buff=0.5)
        stats_content.move_to(stats_box.get_center())
        # Scanning Line
        scan_line = Line(
            start=vector_group.get_left(), 
            end=vector_group.get_right(), 
            color=YELLOW, 
            stroke_width=6
        )
        scan_line.move_to(vector_group.get_top())
        self.play(
            Create(stats_box),
            Write(stats_header),
            FadeIn(scan_line),
            run_time=1.0
        )
        # Scan animation
        self.play(
            scan_line.animate.move_to(vector_group.get_bottom()),
            Write(stats_content),
            run_time=2.5
        )
        self.play(FadeOut(scan_line), run_time=0.5)
        # 4. VISUAL SETUP: Normalization Transform
        # Narration: "...across the features of a single token vector..."
        # Create the target vector (Normalized)
        norm_vector_group = VGroup()
        for val in norm_values:
            box = Square(side_length=1.2)
            box.set_fill(TEAL, opacity=0.7) # Color change to indicate normalization
            box.set_stroke(WHITE, width=2)
            num = Text(str(val), font_size=36, color=WHITE)
            cell = VGroup(box, num)
            norm_vector_group.add(cell)
        norm_vector_group.arrange(DOWN, buff=0)
        norm_vector_group.move_to(vector_group.get_center())
        # Arrows indicating flow from stats to vector
        apply_arrow = Arrow(start=stats_box.get_left(), end=vector_group.get_right(), color=YELLOW)
        calc_label = Text("x - μ / σ", font_size=28, color=YELLOW).next_to(apply_arrow, UP, buff=0.1)
        self.play(
            GrowArrow(apply_arrow),
            FadeIn(calc_label),
            run_time=1.0
        )
        # Transform the vector values
        self.play(
            ReplacementTransform(vector_group, norm_vector_group),
            run_time=1.5
        )
        # 5. CONCLUSION
        # Narration: "...strictly independent of other examples in the batch."
        final_label = Text("Normalizing across features", font_size=32, color=YELLOW)
        final_label.to_edge(DOWN, buff=1.0)
        batch_indep_text = Text("(Independent of Batch)", font_size=28, color=RED_C)
        batch_indep_text.next_to(final_label, DOWN, buff=0.2)
        # Group for cleanup
        stats_group = VGroup(stats_box, stats_header, stats_content, apply_arrow, calc_label)
        self.play(
            FadeOut(stats_group),
            Write(final_label),
            run_time=1.5
        )
        self.play(
            FadeIn(batch_indep_text),
            norm_vector_group.animate.scale(1.1), # Pulse effect
            run_time=1.5
        )
        self.wait(0.676)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.676
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
