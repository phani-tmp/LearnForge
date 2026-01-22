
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
                The error log indicates a Docker connectivity issue (docker: Cannot connect to the Docker daemon), which suggests the rendering environment is unstable. However, regarding the Python code itself, there is a potential NameError because random is used but likely not imported in the implicit header.
        I will correct the code by adding import random and ensuring the structure is valid for execution within the construct method.
                # Scene 3: The Litmus Test: Classifying Acids, Bases, and Neutrals (Litmus Pariksha) - Part 5
                # 1. Beaker with soapy water (Teal/Blue-ish liquid with bubbles).
                # 2. Red Litmus paper held by a geometric hand.
                # 3. Dipping action.
                # 4. Color change (Red -> Blue) on the submerged part.
                # 5. Explanatory text using MathTex.
                # Time allocation: ~19.8 seconds total
                # 0-4s: Setup (Beaker, Liquid, Bubbles, Label)
                # 4-8s: Hand enters with Red Litmus and dips
                # 8-12s: Color change animation
                # 12-16s: Result Text
                # 16-19.8s: Conclusion Text
                # Define Beaker
                beaker_width = 3.0
                beaker_height = 3.5
                beaker_outline = VGroup(
                    Line(LEFT * (beaker_width/2) + UP * (beaker_height/2), LEFT * (beaker_width/2) + DOWN * (beaker_height/2)),
                    Line(LEFT * (beaker_width/2) + DOWN * (beaker_height/2), RIGHT * (beaker_width/2) + DOWN * (beaker_height/2)),
                    Line(RIGHT * (beaker_width/2) + DOWN * (beaker_height/2), RIGHT * (beaker_width/2) + UP * (beaker_height/2))
                ).set_stroke(WHITE, 4)
                # Define Liquid (Soap Water)
                liquid_height = 2.0
                liquid = Rectangle(width=beaker_width - 0.1, height=liquid_height)
                liquid.set_fill(TEAL, opacity=0.6)
                liquid.set_stroke(width=0)
                liquid.move_to(beaker_outline.get_bottom() + UP * (liquid_height/2) + UP * 0.05)
                # Define Bubbles (Circles)
                bubbles = VGroup()
                for _ in range(8):
                    r = 0.15
                    b = Circle(radius=r, color=WHITE, stroke_width=1).set_fill(WHITE, opacity=0.3)
                    # Random positions on top of liquid
                    x_pos = (random.random() - 0.5) * (beaker_width - 0.5)
                    y_pos = liquid.get_top()[1] + (random.random() * 0.2)
                    b.move_to([x_pos, y_pos, 0])
                    bubbles.add(b)
                beaker_group = VGroup(beaker_outline, liquid, bubbles).move_to(DOWN * 0.5 + LEFT * 2)
                # Label for Soap Water
                soap_label = MathTex(r"\text{Soap Water (Sabbu Neeru)}").scale(0.7)
                soap_label.next_to(beaker_group, DOWN)
                # Define Litmus Paper (Split into top and bottom for color change logic)
                strip_w = 0.4
                strip_h = 2.5
                litmus_top = Rectangle(width=strip_w, height=strip_h/2).set_fill(RED, 1).set_stroke(width=0)
                litmus_bottom = Rectangle(width=strip_w, height=strip_h/2).set_fill(RED, 1).set_stroke(width=0)
                litmus_bottom.next_to(litmus_top, DOWN, buff=0)
                # Define Geometric Hand (Simple shapes)
                hand_grip = RoundedRectangle(corner_radius=0.2, width=1.2, height=0.6).set_fill(GREY_B, 1)
                hand_grip.move_to(litmus_top.get_top())
                litmus_full = VGroup(litmus_top, litmus_bottom, hand_grip)
                # Initial Position of Litmus (Above beaker)
                litmus_full.move_to(beaker_group.get_top() + UP * 2)
                # Text definitions
                text_result = MathTex(r"\text{Red Litmus} \rightarrow \text{Blue}").scale(0.9)
                text_result.move_to(RIGHT * 3 + UP * 1)
                text_conclusion = MathTex(r"\text{Base (Ksharam)}").scale(1.2).set_color(BLUE)
                text_conclusion.next_to(text_result, DOWN, buff=0.5)
                # --- ANIMATION SEQUENCE ---
                # 1. Show Beaker and Soap Water
                self.play(
                    Create(beaker_outline),
                    FadeIn(liquid),
                    run_time=2,
                    rate_func=linear
                )
                self.play(
                    Create(bubbles),
                    Write(soap_label),
                    run_time=2,
                    rate_func=smooth
                )
                # 2. Bring in Litmus Paper
                self.play(
                    FadeIn(litmus_full),
                    run_time=1,
                    rate_func=smooth
                )
                # 3. Dip the Litmus Paper
                # Calculate target: bottom of strip should be well inside liquid
                dip_target = beaker_group.get_center() + UP * 0.5
                self.play(
                    litmus_full.animate.move_to(dip_target),
                    run_time=2,
                    rate_func=smooth
                )
                # 4. Color Change (Chemical Reaction)
                # Only the bottom part turns Blue
                self.play(
                    litmus_bottom.animate.set_fill(BLUE),
                    run_time=3,
                    rate_func=linear
                )
                # 5. Show Result Text
                self.play(
                    Write(text_result),
                    run_time=3,
                    rate_func=smooth
                )
                # 6. Show Conclusion
                self.play(
                    FadeIn(text_conclusion, shift=UP),
                    Indicate(text_conclusion, color=BLUE),
                    run_time=3,
                    rate_func=smooth
                )
                # 7. Hold final state
                self.wait(3.8)
        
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
