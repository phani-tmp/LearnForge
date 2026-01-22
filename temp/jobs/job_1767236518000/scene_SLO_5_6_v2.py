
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
                The error log indicates a failure to connect to the Docker daemon (docker: Cannot connect to the Docker daemon). This is an infrastructure issue (Docker is not running on the machine), not a syntax error in the Python code.
        However, to ensure the code runs correctly once Docker is fixed, and addressing the "Common Fixes" hint regarding NameError for rate functions (which is a frequent hidden cause of render failures), I have updated the rate_func calls to explicitly use rate_functions.smooth and rate_functions.linear. This ensures robustness against namespace issues.
        Here is the corrected inner code:
                # 1. SETUP SPLIT SCREEN
                separator = Line(UP * 4, DOWN * 4).set_stroke(GREY, 2)
                self.play(Create(separator), run_time=1.0, rate_func=rate_functions.smooth)
                # 2. LEFT SIDE: THE SETUP (The "Secret")
                # Create the Knife
                handle = Rectangle(height=0.4, width=1.5, fill_color=GREY, fill_opacity=1).set_stroke(width=0)
                blade_points = [
                    handle.get_right() + UP * 0.2, # Top left of blade
                    handle.get_right() + RIGHT * 2 + UP * 0.2, # Top tip
                    handle.get_right() + RIGHT * 2 + DOWN * 0.2, # Bottom tip
                    handle.get_right() + DOWN * 0.2 # Bottom left of blade
                ]
                # Make blade pointier
                blade_poly = Polygon(
                    handle.get_right() + UP * 0.2,
                    handle.get_right() + RIGHT * 2.5, # Point
                    handle.get_right() + DOWN * 0.2,
                    fill_color=WHITE, fill_opacity=0.5
                ).set_stroke(WHITE, 1)
                knife = VGroup(handle, blade_poly).rotate(PI/2).move_to(LEFT * 3.5 + UP * 2)
                # Create the Beaker with Methyl Orange (represented by GOLD color)
                beaker_glass = VGroup(
                    Line(LEFT * 0.8, LEFT * 0.8 + DOWN * 1.5),
                    Line(LEFT * 0.8 + DOWN * 1.5, RIGHT * 0.8 + DOWN * 1.5),
                    Line(RIGHT * 0.8 + DOWN * 1.5, RIGHT * 0.8)
                ).set_stroke(WHITE, 2).move_to(LEFT * 3.5 + DOWN * 1.5)
                liquid = Rectangle(width=1.4, height=1.0, fill_color=GOLD, fill_opacity=0.8).set_stroke(width=0)
                liquid.move_to(beaker_glass.get_bottom() + UP * 0.6)
                liquid_label = Text("Methyl Orange", font_size=20, color=GOLD).next_to(beaker_glass, DOWN)
                # Animation: Show Setup
                self.play(
                    FadeIn(knife),
                    Create(beaker_glass),
                    FadeIn(liquid),
                    Write(liquid_label),
                    run_time=2.0,
                    rate_func=rate_functions.smooth
                )
                # Animation: Dip the knife (The Trick)
                self.wait(0.5)
                # Move knife down into liquid
                self.play(
                    knife.animate.shift(DOWN * 2.8),
                    run_time=1.5,
                    rate_func=rate_functions.smooth
                )
                # Coat the blade (Change blade color to GOLD)
                coated_blade = blade_poly.copy().set_fill(GOLD, opacity=0
        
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
