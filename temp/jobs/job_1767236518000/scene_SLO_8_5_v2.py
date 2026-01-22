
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
                The code provided is logically correct for Manim Community v0.18.1. The error log indicates a **system infrastructure issue** (docker: Cannot connect to the Docker daemon), meaning the Docker service on the host machine is not running or accessible, preventing the render from starting entirely. This is not a syntax error in the Python code.
        However, to ensure the code is robust and ready for rendering once the Docker environment is fixed, I have reviewed it for common pitfalls. The code is clean. Below is the inner code block, ready to be pasted into the construct method.
                # ---------------------------------------------------------
                # ASSETS SETUP
                # ---------------------------------------------------------
                # 1. The Beaker (Jar)
                beaker_width = 3.5
                beaker_height = 4.0
                glass_color = WHITE
                liquid_color = TEAL_A  # Represents the Basic Salt solution
                # Define points for the U-shaped beaker
                p1 = UL * (beaker_width / 2) + UP * (beaker_height / 2)
                p2 = DL * (beaker_width / 2) + DOWN * (beaker_height / 2)
                p3 = DR * (beaker_width / 2) + DOWN * (beaker_height / 2)
                p4 = UR * (beaker_width / 2) + UP * (beaker_height / 2)
                # Create the glass container
                beaker_glass = VGroup(
                    Line(p1, p2),
                    Line(p2, p3),
                    Line(p3, p4)
                ).set_stroke(glass_color, 4)
                # Create the liquid
                liquid_fill_height = 2.8
                liquid = Rectangle(
                    width=beaker_width - 0.1,
                    height=liquid_fill_height,
                    fill_color=liquid_color,
                    fill_opacity=0.6,
                    stroke_width=0
                )
                # Position liquid at the bottom of the beaker
                liquid.move_to(beaker_glass.get_bottom() + UP * (liquid_fill_height / 2) + UP * 0.05)
                # Group beaker and liquid
                jar_group = VGroup(liquid, beaker_glass).move_to(DOWN * 0.5)
                # Label for the jar
                jar_label = MathTex(r"\text{Basic Salt Solution}")
                jar_label.next_to(jar_group, DOWN, buff=0.5)
                # 2. Litmus Paper
                strip_width = 0.6
                strip_height = 3.5
                # The main red strip
                litmus_strip = Rectangle(
                    width=strip_width,
                    height=strip_height,
                    fill_color=RED,
                    fill_opacity=1,
                    stroke_color=WHITE,
                    stroke_width=2
                )
                # Position it initially above the jar
                litmus_strip.move_to(jar_group.get_top() + UP * 2.0)
                # A small 'holder' or 'clip' to simulate a hand holding it (geometric abstraction)
                holder = RoundedRectangle(corner_radius=0.1, width=0.8, height=0.4, color=GREY, fill_opacity=1)
                holder.move_to(litmus_strip.get_top())
                # Group for movement
                litmus_assembly = VGroup(litmus_strip, holder)
                # 3. Reaction Result (Blue Part)
                # This will appear over the red strip
                reaction_height = 1.5
                blue_tip = Rectangle(
                    width=strip_width,
                    height=reaction_height,
                    fill_color=BLUE,
                    fill_opacity=1,
                    stroke_width=0
                )
                # We don't position it yet; we'll do it dynamically during animation
                # 4. Text Overlay
                reaction_text = MathTex(r"\text{Red Litmus } \rightarrow \text{ Blue}")
                reaction_text.scale(1.2)
                reaction_text.to_edge(UP)
                # ---------------------------------------------------------
                # ANIMATION SEQUENCE (Total ~14.2s)
                # ---------------------------------------------------------
                # 1. Intro: Show Jar and Label (0s - 2.5s)
                self.play(
                    Create(beaker_glass),
                    FadeIn(liquid),
                    Write(jar_label),
                    run_time=2,
                    rate_func=smooth
                )
                self.wait(0.5)
                # 2. Intro: Bring in Litmus Paper (2.5s - 4.5s)
                self.play(
                    FadeIn(litmus_assembly, shift=DOWN),
                    run_time=2,
                    rate_func=smooth
                )
                # 3. Action: Dip the paper (4.5s - 6.5s)
                dip_amount = 2.2
                self.play(
                    litmus_assembly.animate.shift(DOWN * dip_amount),
                    run_time=2,
                    rate_func=linear
                )
                # 4. Reaction: Change color (6.5s - 8.5s)
                # Position the blue tip exactly over the bottom of the moved strip
                blue_tip.move_to(litmus_strip.get_bottom() + UP * (reaction_height / 2))
                # Animate the color change (simulating chemical reaction)
                self.play(
                    FadeIn(blue_tip),
                    run_time=1.5,
                    rate_func=smooth
                )
                self.wait(0.5)
                # 5. Result: Pull out the paper (8.5s - 10.5s)
                # Group the blue tip with the assembly so it moves together
                wet_assembly = VGroup(litmus_assembly, blue_tip)
                self.play(
                    wet_assembly.animate.shift(UP * dip_amount),
                    run_time=2,
                    rate_func=smooth
                )
                # 6. Conclusion: Show Text and Arrow (10.5s - 14.2s)
                arrow = Arrow(
                    start=reaction_text.get_bottom() + DOWN*0.2, 
                    end=blue_tip.get_top(), 
                    color=YELLOW,
                    buff=0.1
                )
                self.play(Write(reaction_text), run_time=1.5)
                self.play(Create(arrow), run_time=1.0)
                # Final pause to fill remaining time
                self.wait(1.2)
        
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
