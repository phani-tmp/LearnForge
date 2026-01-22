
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
                # 1. Setup - Visual Elements
        # ---------------------------
        # Test Tube Geometry
        tube_width = 1.5
        tube_height = 3.0
        tube_bottom_radius = tube_width / 2
        # Define tube contour
        left_wall = Line(start=UL * 0.75 + UP * 0.5, end=DL * 0.75 + DOWN * 0.5)
        right_wall = Line(start=UR * 0.75 + UP * 0.5, end=DR * 0.75 + DOWN * 0.5)
        bottom_arc = Arc(radius=tube_bottom_radius, start_angle=PI, angle=-PI, arc_center=DOWN * 0.5)
        test_tube_outline = VGroup(left_wall, right_wall, bottom_arc)
        test_tube_outline.set_stroke(WHITE, 4)
        # Liquid (Starts Clear/White with low opacity)
        # We create a shape that fills the bottom of the tube
        liquid_height = 1.5
        liquid_rect = Rectangle(width=tube_width, height=liquid_height)
        liquid_rect.move_to(bottom_arc.get_center() + UP * (liquid_height / 2))
        # Combine rect and arc for liquid shape, but for simplicity in Manim 
        # without complex boolean ops, we'll just stack them and align
        liquid_fill = VGroup(
            Arc(radius=tube_bottom_radius, start_angle=PI, angle=-PI, arc_center=DOWN * 0.5).set_fill(WHITE, opacity=0.3).set_stroke(width=0),
            Rectangle(width=tube_width, height=liquid_height - tube_bottom_radius).next_to(bottom_arc, UP, buff=0).shift(DOWN*tube_bottom_radius).set_fill(WHITE, opacity=0.3).set_stroke(width=0)
        )
        # Group tube and liquid
        test_tube_group = VGroup(liquid_fill, test_tube_outline).move_to(DOWN * 1)
        # Dropper Geometry
        dropper_body = Rectangle(width=0.2, height=1.5, color=GREY).set_fill(GREY, 0.5)
        dropper_bulb = Circle(radius=0.3, color=GREY).set_fill(GREY, 0.8).next_to(dropper_body, UP, buff=-0.1)
        dropper_tip = Triangle(color=GREY).scale(0.15).rotate(PI).set_fill(GREY, 0.8).next_to(dropper_body, DOWN, buff=0)
        dropper = VGroup(dropper_body, dropper_bulb, dropper_tip).move_to(UP * 2.5)
        # Labels
        label_soda = MathTex(r"\text{Caustic Soda (NaOH)}").scale(0.7).next_to(dropper, RIGHT)
        # Final Text
        result_text = MathTex(r"\text{Base added } \rightarrow \text{ Turns Pink}").scale(0.9).to_edge(UP)
        result_text.set_color_by_tex("Pink", "#FF69B4") # HotPink hex
        # 2. Animation Sequence (Total ~14s)
        # ----------------------------------
        # Init Scene (2s)
        self.play(
            Create(test_tube_outline),
            FadeIn(liquid_fill),
            rate_func=smooth,
            run_time=1.5
        )
        self.play(
            FadeIn(dropper),
            Write(label_soda),
            run_time=0.5
        )
        # Dropping Process (Simulating mixing)
        # We will drop 3 drops. The liquid gets pinker each time.
        pink_color = "#FF69B4" # Phenolphthalein Pink
        # Drop 1 (3s)
        drop1 = Circle(radius=0.08, color=WHITE).set_fill(WHITE, 0.8).move_to(dropper_tip.get_bottom())
        self.play(MoveToTarget(drop1, target=liquid_fill.get_top() + DOWN*0.2), run_time=1, rate_func=linear)
        self.play(
            FadeOut(drop1),
            liquid_fill.animate.set_color(color=pink_color).set_opacity(0.1), # Slight tint
            run_time=0.5
        )
        self.wait(1.5) # Narration: "Add drop by drop..."
        # Drop 2 (3s)
        drop2 = Circle(radius=0.08, color=WHITE).set_fill(WHITE, 0.8).move_to(dropper_tip.get_bottom())
        self.play(FadeIn(drop2, run_time=0.1), drop2.animate.move_to(liquid_fill.get_top() + DOWN*0.2), run_time=1, rate_func=linear)
        self.play(
            FadeOut(drop2),
            liquid_fill.animate.set_opacity(0.4), # More visible pink
            run_time=0.5
        )
        self.wait(1.4) # Narration: "Keep mixing..."
        # Drop 3 (Final Change) (3s)
        drop3 = Circle(radius=0.08, color=WHITE).set_fill(WHITE, 0.8).move_to(dropper_tip.get_bottom())
        self.play(FadeIn(drop3, run_time=0.1), drop3.animate.move_to(liquid_fill.get_top() + DOWN*0.2), run_time=1, rate_func=linear)
        # Flash pink and settle
        self.play(
            FadeOut(drop3),
            liquid_fill.animate.set_opacity(0.8).set_color(pink_color), # Fully Pink
            run_time=1
        )
        # Conclusion (3s)
        self.play(
            Write(result_text),
            run_time=1.5
        )
        self.wait(1.728) # Fill remaining time to hit ~14.228s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.228
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
