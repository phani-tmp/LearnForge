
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
                # Create the Beaker
        beaker_width = 3
        beaker_height = 4
        beaker_bottom = DOWN * 2
        beaker_outline = VGroup(
            Line(UL, DL),
            Line(DL, DR),
            Line(DR, UR)
        ).set_points_as_corners([
            LEFT * beaker_width / 2 + UP * 0.5,
            LEFT * beaker_width / 2 + beaker_bottom,
            RIGHT * beaker_width / 2 + beaker_bottom,
            RIGHT * beaker_width / 2 + UP * 0.5
        ]).set_stroke(WHITE, 4)
        # Create the Liquid (Starts Pink)
        liquid = Rectangle(
            width=beaker_width - 0.1,
            height=2.5
        ).set_fill(PINK, opacity=0.6).set_stroke(width=0)
        liquid.move_to(beaker_bottom + UP * 1.25)
        # Create the Dropper
        dropper_tube = Rectangle(width=0.4, height=2).set_fill(GREY_A, 0.5).set_stroke(WHITE, 1)
        dropper_bulb = Circle(radius=0.4).set_fill(RED_E, 1).next_to(dropper_tube, UP, buff=0)
        dropper_tip = Triangle().scale(0.2).rotate(PI).set_fill(GREY_A, 0.5).set_stroke(WHITE, 1).next_to(dropper_tube, DOWN, buff=0)
        dropper_label = MathTex(r"\text{Dilute HCl}").scale(0.6).next_to(dropper_tube, RIGHT)
        dropper_group = VGroup(dropper_tube, dropper_bulb, dropper_tip, dropper_label)
        dropper_group.move_to(UP * 2.5)
        # Create Text Overlay
        result_text = MathTex(r"\text{Acid added } \rightarrow \text{ Pink disappears}")
        result_text.to_edge(UP)
        # Group for initial scene
        scene_objects = VGroup(beaker_outline, liquid)
        # ANIMATION SEQUENCE
        # 1. Setup Scene (1s)
        self.play(FadeIn(scene_objects), run_time=1)
        # 2. Bring in Dropper (1.5s)
        self.play(FadeIn(dropper_group, shift=DOWN), run_time=1.5)
        # 3. Drop Sequence (Drops 1 and 2 - no change)
        for i in range(2):
            # Create a drop
            drop = Circle(radius=0.1).set_fill(WHITE, 0.8).set_stroke(width=0)
            drop.move_to(dropper_tip.get_bottom())
            # Animate drop falling and fading
            self.play(
                drop.animate.move_to(liquid.get_top() + DOWN * 0.5),
                rate_func=linear,
                run_time=0.8
            )
            self.play(FadeOut(drop), run_time=0.2)
            self.wait(0.2)
        # 4. Final Drop + Color Change (3.5s)
        # Create final drop
        final_drop = Circle(radius=0.1).set_fill(WHITE, 0.8).set_stroke(width=0)
        final_drop.move_to(dropper_tip.get_bottom())
        # Animate drop falling
        self.play(
            final_drop.animate.move_to(liquid.get_top() + DOWN * 0.5),
            rate_func=linear,
            run_time=0.8
        )
        # Splash/Mix effect: Transform liquid color from PINK to Clear (Pale Blue/White)
        # We use BLUE_A with low opacity to simulate water/colorless liquid
        self.play(
            FadeOut(final_drop),
            liquid.animate.set_fill(BLUE_A, opacity=0.3), # Becomes colorless/water-like
            run_time=2.0,
            rate_func=smooth
        )
        # 5. Show Explanation Text (2s)
        self.play(Write(result_text), run_time=2)
        # 6. Hold for Narration (4s)
        # "అంటే ఇక్కడ ఆసిడ్, బేస్ యొక్క ప్రభావాన్ని తగ్గించేసింది."
        self.wait(4)
        # Cleanup (Optional, but good practice for transitions)
        self.play(FadeOut(VGroup(beaker_outline, liquid, dropper_group, result_text)), run_time=1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.1
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
