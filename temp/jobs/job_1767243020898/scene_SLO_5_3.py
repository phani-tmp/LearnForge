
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
                # 1. SETUP OBJECTS
        # Test Tube Representation
        # Creating a U-shape for the test tube using Lines and an Arc
        tube_left = Line(UP * 1.5, DOWN * 1.5, color=WHITE)
        tube_right = Line(UP * 1.5 + RIGHT, DOWN * 1.5 + RIGHT, color=WHITE)
        tube_bottom = Arc(radius=0.5, start_angle=PI, angle=PI, color=WHITE).next_to(tube_left.get_end(), RIGHT, buff=0, aligned_edge=UP)
        # Adjust right line to match arc
        tube_right.next_to(tube_bottom, UP, buff=0, aligned_edge=RIGHT)
        test_tube = VGroup(tube_left, tube_right, tube_bottom).move_to(LEFT * 2)
        # Acid liquid inside
        acid = Rectangle(width=1.0, height=2.0, color=BLUE, fill_opacity=0.4, stroke_width=0)
        acid.move_to(test_tube.get_bottom() + UP * 1.0)
        # Hydrogen Bubbles (Static representation for simplicity)
        bubbles = VGroup()
        for _ in range(6):
            b = Circle(radius=0.08, color=WHITE, fill_opacity=0.5, stroke_width=1)
            b.move_to(acid.get_center() + np.array([np.random.uniform(-0.3, 0.3), np.random.uniform(-0.8, 0.8), 0]))
            bubbles.add(b)
        tube_group = VGroup(test_tube, acid, bubbles)
        # Matchstick
        stick = Line(ORIGIN, DOWN * 1.5, color=MAROON, stroke_width=6)
        flame_outer = Ellipse(width=0.4, height=0.6, color=YELLOW, fill_opacity=0.8)
        flame_inner = Ellipse(width=0.2, height=0.3, color=RED, fill_opacity=0.8)
        flame = VGroup(flame_outer, flame_inner).move_to(stick.get_start())
        matchstick = VGroup(stick, flame).rotate(-PI / 4)
        matchstick.move_to(RIGHT * 3 + UP * 1)
        # Pop Effect
        pop_flash = Star(n=8, outer_radius=0.8, inner_radius=0.4, color=YELLOW, fill_opacity=1)
        pop_flash.move_to(test_tube.get_top() + UP * 0.2 + RIGHT * 0.5)
        pop_text = MathTex(r"\text{POP!}", color=RED).scale(1.5)
        pop_text.next_to(pop_flash, UP)
        # Final Text
        info_text = MathTex(r"\text{Hydrogen Gas } (H_2)", color=BLUE)
        info_text.to_edge(UP)
        conclusion = MathTex(r"\text{Burning Matchstick} + H_2 \rightarrow \text{POP Sound}", color=TEAL)
        conclusion.to_edge(DOWN)
        # 2. ANIMATION SEQUENCE (Total approx 10.1s)
        # 0s - 2s: Introduce scene
        self.play(FadeIn(tube_group), run_time=1.5, rate_func=linear)
        self.wait(0.5)
        # 2s - 5s: Bring in the matchstick
        self.play(FadeIn(matchstick), run_time=1, rate_func=linear)
        self.play(
            matchstick.animate.move_to(test_tube.get_top() + UP * 0.5 + RIGHT * 0.5),
            run_time=2,
            rate_func=smooth
        )
        # 5s - 6s: The POP reaction
        # Flash visual
        self.play(
            FadeIn(pop_flash, run_time=0.1),
            ReplacementTransform(matchstick, pop_flash), # Consume the matchstick
            run_time=0.2,
            rate_func=linear
        )
        self.play(
            Write(pop_text),
            pop_flash.animate.scale(1.2).set_opacity(0), # Explosion dissipates
            run_time=0.5,
            rate_func=linear
        )
        self.remove(pop_flash) # Cleanup
        # 6s - 10.1s: Explanation and Text
        self.play(
            FadeOut(pop_text),
            Write(info_text),
            run_time=1.5,
            rate_func=linear
        )
        self.play(
            Write(conclusion),
            run_time=2.0,
            rate_func=linear
        )
        self.wait(0.6) # Fill remaining time
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.1
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
