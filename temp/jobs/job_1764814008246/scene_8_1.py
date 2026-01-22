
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
        # Create Vectors Q and K
        q_vec = Arrow(start=ORIGIN, end=2*RIGHT + 0.5*UP, buff=0, color=BLUE, stroke_width=6)
        k_vec = Arrow(start=ORIGIN, end=2*RIGHT + 0.5*DOWN, buff=0, color=GREEN, stroke_width=6)
        q_label = Text("Q", font_size=36, color=BLUE).next_to(q_vec.get_end(), UP)
        k_label = Text("K", font_size=36, color=GREEN).next_to(k_vec.get_end(), DOWN)
        vectors_group = VGroup(q_vec, k_vec, q_label, k_label)
        vectors_group.shift(UP * 1) # Move vectors up slightly to make room for stats
        # Create Text Elements
        dot_text = Text("Dot Product (Q . K)", font_size=32, color=WHITE).to_edge(UP)
        # Create Variable Trackers and Labels
        dk_tracker = ValueTracker(64)
        result_tracker = ValueTracker(150)
        dk_label = Text("d_k (dimension):", font_size=30, color=GREY).move_to(DL * 2 + RIGHT)
        dk_num = DecimalNumber(64, num_decimal_places=0, font_size=30).next_to(dk_label, RIGHT)
        dk_num.add_updater(lambda d: d.set_value(dk_tracker.get_value()))
        result_label = Text("Magnitude:", font_size=36).move_to(DR * 2 + LEFT)
        result_num = DecimalNumber(150, num_decimal_places=0, font_size=36).next_to(result_label, RIGHT)
        result_num.add_updater(lambda d: d.set_value(result_tracker.get_value()))
        # Grouping for clean transforms
        stats_group = VGroup(dk_label, dk_num, result_label, result_num)
        # --- Animation Sequence (Total ~15s) ---
        # Segment 1: Intro Vectors (0s - 4s)
        # "In the attention mechanism, we calculate the dot product..."
        self.play(
            GrowArrow(q_vec),
            GrowArrow(k_vec),
            Write(q_label),
            Write(k_label),
            run_time=2
        )
        self.play(
            Write(dot_text),
            run_time=1.5
        )
        self.wait(0.5)
        # Segment 2: Introduce Variables (4s - 8s)
        # "However, as the dimension size, d-k, increases..."
        self.play(
            FadeIn(stats_group),
            run_time=2
        )
        # Prepare for explosion
        # We will scale the result number and change its color based on value
        def result_updater(mob):
            val = result_tracker.get_value()
            # Interpolate color from White to Red as value goes 150 -> 5000
            alpha = min((val - 150) / 4850, 1) 
            mob.set_color(interpolate_color(WHITE, RED, alpha))
            # Scale is handled by the animation below, color handled here
        result_num.add_updater(result_updater)
        self.wait(2)
        # Segment 3: The Explosion (8s - 14.78s)
        # "...the magnitude of this dot product can explode, becoming incredibly large."
        self.play(
            # Increase dimension count
            dk_tracker.animate.set_value(1024),
            # Explode the result value
            result_tracker.animate.set_value(5000),
            # Scale up the result text visually to emphasize "Large"
            result_num.animate.scale(2.5).shift(UP * 0.5 + RIGHT * 0.5),
            # Stretch vectors to imply growth (visual metaphor)
            q_vec.animate.scale(1.5),
            k_vec.animate.scale(1.5),
            q_label.animate.shift(UR * 0.5),
            k_label.animate.shift(DR * 0.5),
            rate_func=exponential_decay, # Starts fast, slows down
            run_time=6.78
        )
        # Final cleanup
        result_num.remove_updater(result_updater)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.78
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
