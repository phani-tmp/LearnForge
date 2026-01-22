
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
                The error log indicates a **Docker infrastructure failure** (Cannot connect to the Docker daemon). This means the Manim rendering service itself is failing to start the rendering container, which is an environment issue rather than a syntax error in your Python code.
        However, looking at the code, there is a **logical animation conflict** that often causes rendering glitches or warnings: you are using FadeIn(..., shift=UP) simultaneously with bubbles.animate.shift(...). Both try to control the position of the bubbles at the same time.
        Below is the **corrected code** with the animation conflict resolved (removed shift=UP from FadeIn so the explicit animate controls the rise) and indentation normalized.
                # --- SCENE SETUP ---
                # Duration plan: ~18 seconds total
                # --- ASSETS ---
                # 1. Test Tube Mouth (Close up)
                # Fixed geometry: Defined lines relative to the rim to ensure they are vertical
                tube_rim = Ellipse(width=1.0, height=0.2, color=WHITE, stroke_width=4).move_to(UP)
                tube_left = Line(tube_rim.get_left() + DOWN*2, tube_rim.get_left(), color=WHITE, stroke_width=4)
                tube_right = Line(tube_rim.get_right() + DOWN*2, tube_rim.get_right(), color=WHITE, stroke_width=4)
                # Masking the bottom to look like a cut-off view
                tube_group = VGroup(tube_left, tube_right, tube_rim).move_to(DOWN * 1.5)
                # 2. Hydrogen Gas Particles (H2)
                # Create a few small bubbles rising
                bubbles = VGroup()
                for i in range(5):
                    b = Circle(radius=0.08, color=BLUE_A, fill_opacity=0.5, fill_color=BLUE)
                    # Position bubbles relative to the rim's new position (after group move)
                    b.move_to(tube_rim.get_center() + DOWN*0.5 + RIGHT * (i*0.2 - 0.4))
                    bubbles.add(b)
                # 3. Matchstick
                stick = Line(ORIGIN, DOWN*1.5, color=GOLD, stroke_width=8).rotate(PI/4)
                flame_core = Ellipse(width=0.3, height=0.6, color=YELLOW, fill_opacity=1).move_to(stick.get_start())
                flame_outer = Ellipse(width=0.5, height=0.9, color=RED, fill_opacity=0.6).move_to(stick.get_start())
                matchstick = VGroup(stick, flame_outer, flame_core).move_to(UR * 2)
                # 4. Explosion Graphic
                # A jagged star shape
                explosion_shape = Star(n=12, outer_radius=2, inner_radius=1, color=YELLOW, fill_opacity=0.8, fill_color=ORANGE)
                pop_text = MathTex(r"\text{TUP!}", color=RED).scale(2)
                pop_group = VGroup(explosion_shape, pop_text).move_to(tube_rim.get_center() + UP*0.5)
                # 5. Henry Cavendish & Balloon
                # Portrait Frame (Placeholder for image)
                portrait_frame = Rectangle(height=4, width=3, color=GOLD)
                portrait_label = MathTex(r"\text{Henry Cavendish}", font_size=36).next_to(portrait_frame, DOWN)
                # Simple silhouette head
                head = Circle(radius=0.8, color=WHITE)
                body = Arc(radius=1.2, start_angle=PI, angle=-PI, color=WHITE).next_to(head, DOWN, buff=0)
                silhouette = VGroup(head, body).move_to(portrait_frame.get_center()).scale(0.8)
                # Mask silhouette to frame
                portrait_content = VGroup(portrait_frame, silhouette, portrait_label).to_edge(LEFT, buff=1)
                # Hydrogen Balloon
                balloon_body = Circle(radius=1.5, color=BLUE, fill_opacity=0.3)
                balloon_string = Line(balloon_body.get_bottom(), balloon_body.get_bottom() + DOWN*2, color=WHITE)
                h2_text = MathTex(r"H_2").scale(2).move_to(balloon_body.get_center())
                balloon_group = VGroup(balloon_body, balloon_string, h2_text).to_edge(RIGHT, buff=2)
                # --- ANIMATION SEQUENCE ---
                # Part 1: Bring the matchstick (0s - 5s)
                self.play(Create(tube_group), run_time=1.5, rate_func=smooth)
                # Animate bubbles rising slightly
                # Fixed: Removed 'shift=UP' from FadeIn to allow 'bubbles.animate.shift' to work cleanly
                self.play(
                    FadeIn(bubbles),
                    bubbles.animate.shift(UP * 1.5),
                    run_time=2,
                    rate_func=linear
                )
                self.play(
                    matchstick.animate.move_to(tube_rim.get_center() + UP*0.8 + RIGHT*0.5),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Part 2: The POP! (5s - 8s)
                # Flash explosion
                self.play(
                    FadeOut(matchstick),
                    FadeOut(bubbles),
                    FadeIn(pop_group),
                    run_time=0.2
                )
                self.play(
                    pop_group.animate.scale(1.2),
                    run_time=0.3,
                    rate_func=linear
                )
                self.play(
                    FadeOut(pop_group),
                    FadeOut(tube_group),
                    run_time=
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
