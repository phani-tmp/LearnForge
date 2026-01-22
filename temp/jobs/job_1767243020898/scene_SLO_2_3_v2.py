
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
                The error ValueError: latex error converting to dvi typically occurs when using LaTeX commands that are invalid or fragile within the specific environment Manim uses for MathTex. In this case, using \color and \text nested inside MathTex for a full sentence is causing the issue.
        **Fixes applied:**
        1.  Changed MathTex to Tex for text-based labels (label_soap and result_text). Tex is designed for text and handles spaces/fonts correctly without needing \text{...} wrappers.
        2.  Replaced the fragile \color{red}{...} syntax with the more robust \textcolor{red}{...} command.
        3.  Ensured 
        Here is the corrected code:
                # 1. SETUP OBJECTS
                # Beaker Construction
                beaker_width = 3
                beaker_height = 3.5
                beaker_color = WHITE
                beaker_glass = VGroup(
                    Line(UL * beaker_width/2 + UP * 0.5, DL * beaker_width/2 + DOWN * 1.5), # Left wall
                    Line(DL * beaker_width/2 + DOWN * 1.5, DR * beaker_width/2 + DOWN * 1.5), # Bottom
                    Line(DR * beaker_width/2 + DOWN * 1.5, UR * beaker_width/2 + UP * 0.5)  # Right wall
                ).set_stroke(beaker_color, 4)
                # Soap Solution (Teal/White for soapy look)
                liquid_level = 2.5
                liquid = Rectangle(
                    width=beaker_width - 0.2, 
                    height=liquid_level
                )
                liquid.move_to(beaker_glass.get_bottom() + UP * (liquid_level/2 + 0.1))
                liquid.set_fill(TEAL_A, opacity=0.6)
                liquid.set_stroke(width=0)
                # Bubbles for soapy effect
                bubbles = VGroup()
                for _ in range(15):
                    r = random.uniform(0.05, 0.15)
                    bubble = Circle(radius=r, color=WHITE, fill_opacity=0.3, stroke_width=1)
                    # Random position within liquid bounds
                    x_pos = random.uniform(-beaker_width/2 + 0.3, beaker_width/2 - 0.3)
                    y_pos = random.uniform(liquid.get_bottom()[1] + 0.2, liquid.get_top()[1] - 0.2)
                    bubble.move_to([x_pos, y_pos, 0])
                    bubbles.add(bubble)
                # FIXED: Use Tex instead of MathTex for text labels
                label_soap = Tex(r"Soap Solution (Base)")
                label_soap.next_to(beaker_glass, DOWN)
                beaker_group = VGroup(liquid, bubbles, beaker_glass, label_soap)
                # Litmus Strip Construction
                # Split into top (dry) and bottom (wet) to animate color change easily
                strip_width = 0.4
                strip_height = 2.5
                strip_top = Rectangle(width=strip_width, height=strip_height/2)
                strip_top.set_fill(RED, opacity=1).set_stroke(width=0)
                strip_bottom = Rectangle(width=strip_width, height=strip_height/2)
                strip_bottom.set_fill(RED, opacity=1).set_stroke(width=0)
                strip_bottom.next_to(strip_top, DOWN, buff=0)
                # Hand representation (Simple geometric gripper)
                hand_grip = RoundedRectangle(corner_radius=0.1, width=1.0, height=0.6)
                hand_grip.set_fill(GREY_B, opacity=1).set_stroke(WHITE, 1)
                hand_grip.move_to(strip_top.get_top())
                litmus_group = VGroup(strip_top, strip_bottom, hand_grip)
                litmus_group.move_to(UP * 3 + RIGHT * 2) # Start position (top right)
                # Result Text
                # FIXED: Use Tex and \textcolor for robust rendering
                result_text = Tex(r"Base turns ", r"\textcolor{red}{Red Litmus}", r"\textcolor{blue}{ Blue}")
                result_text.to_edge(UP)
                # 2. ANIMATION SEQUENCE (Total approx 12.7s)
                # Intro: Fade in Beaker (2s)
                self.play(
                    FadeIn(beaker_group, shift=UP),
                    run_time=2,
                    rate_func=smooth
                )
                # Move Hand/Strip to center above beaker (2s)
                target_pos_above = beaker_glass.get_top() + UP * 1.5
                self.play(
                    litmus_group.animate.move_to(target_pos_above),
                    run_time=2,
                    rate_func=smooth
                )
                # Dip the strip (2s)
        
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
