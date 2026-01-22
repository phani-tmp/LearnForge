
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

class MyScene(ThreeDScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # --- PREMIUM STYLE CONFIG ---
        self.camera.background_color = "#0f172a" # Dark Slate (SaaS Look)
        Text.set_default(font="Arial", color=WHITE) # Sans-Serif Default
        
        # Style Constants (Available to AI)
        PRIMARY = "#3b82f6"   # Vibrant Blue
        SECONDARY = "#10b981" # Emerald Green
        ACCENT = "#8b5cf6"    # Violet
        TEXT_COLOR = "#f8fafc" # Off-white

        
        # Main Content
                # --- SCENE CONFIGURATION ---
        # Duration budget: ~26 seconds
        # Style: Clean, geometric, 3b1b style
        # --- ASSETS SETUP ---
        # 1. The Giant Model (Left Side)
        # Area proportional to 671B
        r_total = 2.5
        big_circle = Circle(radius=r_total, color=BLUE_E, fill_opacity=0.3)
        big_circle.move_to(LEFT * 3.5)
        big_label_val = MathTex(r"671\text{B}", font_size=48).move_to(big_circle.get_center())
        big_label_desc = Text("Total Parameters", font_size=24, color=BLUE_A).next_to(big_label_val, DOWN)
        big_group = VGroup(big_circle, big_label_val, big_label_desc)
        # 2. The Active Slice (Right Side)
        # Area proportional to 37B
        # r_active = r_total * sqrt(37/671)
        r_active = r_total * np.sqrt(37/671) # approx 0.58
        # Create a "slice" representation inside the big circle first (Sector)
        # 37/671 is approx 5.5% of the circle. 
        # We make it a bit wider visually (e.g., 15 degrees) just so it's visible, 
        # but keep the final circle accurate to area.
        active_slice = Sector(
            outer_radius=r_total, 
            angle=15 * DEGREES, 
            start_angle=90 * DEGREES, 
            color=YELLOW, 
            fill_opacity=0.8
        ).move_to(big_circle.get_center())
        # The target small circle on the right
        small_circle = Circle(radius=r_active, color=YELLOW, fill_opacity=0.8)
        small_circle.move_to(RIGHT * 3.5 + UP * 1.5)
        # Glow effect for the small circle
        small_circle_glow = small_circle.copy().set_stroke(width=20, opacity=0.5, color=YELLOW_A)
        small_label_val = MathTex(r"37\text{B}", font_size=48).next_to(small_circle, UP)
        small_label_desc = Text("Active Parameters", font_size=24, color=YELLOW).next_to(small_label_val, UP)
        small_group = VGroup(small_circle, small_circle_glow, small_label_val, small_label_desc)
        # 3. The Speedometer (DOWN Right)
        gauge_arc = Arc(radius=1.5, start_angle=180*DEGREES, angle=-180*DEGREES, color=GREY)
        gauge_arc.move_to(RIGHT * 3.5 + DOWN * 1.5)
        # Color gradient for speed
        colors = [RED, ORANGE, YELLOW, GREEN]
        gauge_segments = VGroup(*[
            Arc(
                radius=1.5, 
                start_angle=(180 - i*45)*DEGREES, 
                angle=-45*DEGREES, 
                color=col, 
                stroke_width=10
            ).move_to(gauge_arc.get_arc_center())
            for i, col in enumerate(colors)
        ])
        needle = Line(start=gauge_arc.get_arc_center(), end=gauge_arc.get_arc_center() + LEFT*1.3, color=WHITE, stroke_width=4)
        pivot = Dot(gauge_arc.get_arc_center(), color=WHITE)
        speed_label = Text("Inference Speed", font_size=24).next_to(gauge_arc, DOWN)
        odometer_group = VGroup(gauge_segments, pivot, needle, speed_label)
        # 4. Connecting/Comparison Lines
        arrow = Arrow(start=LEFT*0.5, end=RIGHT*0.5, color=GREY)
        # --- ANIMATION SEQUENCE ---
        # 0s - 6s: Intro the Giant Model
        self.play(DrawBorderThenFill(big_circle), run_time=2, rate_func=smooth)
        self.play(Write(big_label_val), FadeIn(big_label_desc), run_time=1.5)
        self.wait(2.5) # "Total brain size is 671 billion..."
        # 6s - 12s: Extract the Active Slice
        # Show the slice appearing inside
        self.play(FadeIn(active_slice), run_time=1)
        # Transform slice from inside big circle to small circle on right
        self.play(
            ReplacementTransform(active_slice, small_circle),
            FadeIn(small_circle_glow),
            run_time=2,
            rate_func=smooth
        )
        self.play(Write(small_label_val), Write(small_label_desc), run_time=1.5)
        self.wait(1.5) # "Only 37 billion activated..."
        # 12s - 20s: The Efficiency/Speed Comparison
        # Create Odometer
        self.play(
            FadeIn(odometer_group), 
            run_time=1.5
        )
        # Rev the engine: Needle moves from Left (Slow) to Right (Fast)
        # Rotate around the pivot point
        self.play(
            Rotate(
                needle, 
                angle=-170*DEGREES, 
                about_point=gauge_arc.get_arc_center(), 
                rate_func=smooth
            ),
            # Pulse the small circle to indicate activity
            small_circle_glow.animate.set_stroke(width=40, opacity=0.2).set_rate_func(lambda t: np.sin(t*PI)),
            run_time=3.5
        )
        self.wait(3) # "Speed and cost-efficiency..."
        # 20s - 26s: Final Summary Visual (Sparse Network)
        # Show that computations are skipped. 
        # Add a "skipped" label over the empty space of the big circle or between them.
        skipped_text = MathTex(r"\text{Skipped Computations}", color=GREY).move_to(ORIGIN)
        skipped_cross = Cross(skipped_text, stroke_width=2, scale_factor=1.2, color=GREY)
        sparse_text = MathTex(r"\text{Sparse Activation}", color=TEAL).move_to(ORIGIN + UP*0.5)
        self.play(
            FadeIn(sparse_text),
            run_time=1.5
        )
        # Visual cue linking the two: The small model is the 'essence' of the big one
        connection_lines = VGroup(*[
            Line(
                start=big_circle.point_at_angle(angle * DEGREES),
                end=small_circle.get_center(),
                stroke_opacity=0.1,
                color=BLUE
            )
            for angle in range(0, 360, 20)
        ])
        self.play(
            Create(connection_lines), 
            run_time=2,
            rate_func=smooth
        )
        self.wait(2.5) # Finish scene
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.012
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
