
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # 1. Background Data Cloud
        # Create a scatter of small dots to represent the complex dataset analysis
        data_points = VGroup()
        for _ in range(80):
            x = random.uniform(-7, 7)
            y = random.uniform(-3.5, 0.5)
            # Changed GREY to WHITE per color rules
            dot = Dot(point=[x, y, 0], radius=0.05, color=WHITE)
            dot.set_opacity(random.uniform(0.3, 0.7))
            data_points.add(dot)
        # 2. Construct Icons (Hidden Initially)
        # --- Stopwatch Icon (Operation Time) ---
        sw_center = ORIGIN
        sw_body = Circle(radius=1.2, color=BLUE, stroke_width=6)
        # Changed GREY_B to WHITE per color rules
        sw_rim = Circle(radius=1.35, color=WHITE, stroke_width=2)
        # Create ticks
        sw_ticks = VGroup()
        for i in range(12):
            angle = i * (TAU / 12)
            start = np.array([np.sin(angle), np.cos(angle), 0]) * 1.0
            end = np.array([np.sin(angle), np.cos(angle), 0]) * 0.85
            sw_ticks.add(Line(start, end, color=WHITE, stroke_width=2))
        # Hand pointing to ~10 o'clock
        sw_hand = Line(ORIGIN, UP * 0.8, color=RED, stroke_width=4)
        sw_hand.rotate(TAU / 6, about_point=ORIGIN)
        # Changed GREY to WHITE per color rules
        sw_button = Rectangle(width=0.4, height=0.25, color=WHITE).next_to(sw_rim, UP, buff=0)
        sw_ring = Arc(radius=0.25, start_angle=0, angle=PI, color=WHITE, stroke_width=3).next_to(sw_button, UP, buff=-0.05)
        stopwatch_icon = VGroup(sw_body, sw_rim, sw_ticks, sw_hand, sw_button, sw_ring)
        stopwatch_icon.move_to(LEFT * 3.5 + UP * 0.5)
        # Changed BLUE_A to BLUE per color rules
        time_label = Text("Operation Time", font_size=32, color=BLUE).next_to(stopwatch_icon, DOWN, buff=0.5)
        stopwatch_group = VGroup(stopwatch_icon, time_label)
        # --- Weight Scale Icon (Patient Weight) ---
        sc_center = ORIGIN
        # Changed TEAL to GREEN per color rules
        sc_base = RoundedRectangle(corner_radius=0.2, width=2.4, height=2.4, color=GREEN, stroke_width=6)
        sc_dial = Circle(radius=0.9, color=WHITE, stroke_width=3).shift(UP * 0.2)
        # Needle pointing to ~2 o'clock
        sc_needle_start = UP * 0.2
        sc_needle = Arrow(start=sc_needle_start, end=sc_needle_start + UR * 0.65, color=RED, buff=0, stroke_width=4).scale(0.8)
        # Changed TEAL_E to GREEN per color rules
        sc_window = Rectangle(width=1.2, height=0.5, color=GREEN, fill_opacity=1).move_to(DOWN * 0.6)
        scale_icon = VGroup(sc_base, sc_dial, sc_needle, sc_window)
        scale_icon.move_to(RIGHT * 3.5 + UP * 0.5)
        # Changed TEAL_A to GREEN per color rules
        weight_label = Text("Patient Weight", font_size=32, color=GREEN).next_to(scale_icon, DOWN, buff=0.5)
        scale_group = VGroup(scale_icon, weight_label)
        # Prepare initial positions (below screen to rise up)
        stopwatch_group.shift(DOWN * 5)
        scale_group.shift(DOWN * 5)
        # 3. Animation Sequence
        # Phase 1: Establish Context (1.0s)
        self.play(FadeIn(data_points, lag_ratio=0.1), run_time=1.0)
        # Define custom rate function to fix NameError: 'ease_out_cubic' is not defined
        def ease_out_cubic_custom(t):
            return 1 - (1 - t) ** 3
        # Phase 2: The "Rise" (Factors emerge) (2.5s)
        # Data points fade down/out as the main factors rise up
        self.play(
            FadeOut(data_points, shift=DOWN * 0.5),
            stopwatch_group.animate.shift(UP * 5),
            scale_group.animate.shift(UP * 5),
            run_time=2.5,
            rate_func=ease_out_cubic_custom
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 9.62
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
