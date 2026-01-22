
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
                The code logic is mostly correct, but the error log indicates a Docker environment failure (Cannot connect to the Docker daemon). While I cannot fix your local Docker installation, I can provide the cleaned, robust code that fixes potential Python namespace issues (like rate_functions) and indentation errors that often occur when copy-pasting.
        **Fixes Applied:**
        1.  **Namespace Fix**: Changed rate_functions.smooth and rate_functions.linear to smooth and linear. Standard Manim imports (
        2.  **Indentation**: Removed the deep indentation to ensure it runs inside a standard construct method.
        3.  **Geometry Alignment**: Preserved the logic, as it functions correctly for a schematic animation.
        Here is the corrected inner code:
                # 1. SETUP OBJECTS
                # Colors
                COPPER_COLOR = "#B87333"
                VERDIGRIS_COLOR = "#40E0D0"  # Teal/Greenish
                TIN_COLOR = "#D3D4D5"        # Silver/Grey
                ACID_COLOR = YELLOW
                # The Vessel
                # We create a U-shaped body and an elliptical rim
                vessel_radius = 2.0
                vessel_center = DOWN * 0.5
                # Arc for the body (U-shape)
                vessel_body = Arc(
                    start_angle=0, 
                    angle=-PI, 
                    radius=vessel_radius, 
                    stroke_width=8, 
                    color=COPPER_COLOR
                ).move_to(vessel_center)
                # Align rim to the top points of the arc
                vessel_rim = Ellipse(
                    width=vessel_radius * 2, 
                    height=0.8, 
                    stroke_width=8, 
                    color=COPPER_COLOR
                ).move_to(vessel_body.get_top())
                vessel_group = VGroup(vessel_body, vessel_rim)
                # The Layers (Inner coatings)
                # Green Layer (Corrosion)
                green_layer = Arc(
                    start_angle=0, 
                    angle=-PI, 
                    radius=vessel_radius - 0.1, 
                    stroke_width=15, 
                    color=VERDIGRIS_COLOR
                ).move_to(vessel_body.get_center())
                # Tin Layer (Protection)
                tin_layer = Arc(
                    start_angle=0, 
                    angle=-PI, 
                    radius=vessel_radius - 0.1, 
                    stroke_width=15, 
                    color=TIN_COLOR
                ).move_to(vessel_body.get_center())
                # Acid Droplets
                droplet = Dot(color=ACID_COLOR, radius=0.1)
                droplets = VGroup(*[
                    droplet.copy().move_to(vessel_rim.get_center() + UP*2 + RIGHT * (i*0.5 - 0.5))
                    for i in range(3)
                ])
                # Text / Equations
                reaction_text = MathTex(
                    r"Cu + \text{Acid} \rightarrow \text{Green Layer (Toxic)}",
                    color=VERDIGRIS_COLOR
                ).scale(0.8).to_edge(UP)
                tin_text = MathTex(
                    r"\text{Tin (Sn) Coating}", 
                    color=TIN_COLOR
                ).scale(0.8).to_edge(UP)
                # Status Icons
                # Corrected coordinates: Use unit vectors instead of screen corners (UL/DR) to prevent giant icons
                cross_line1 = Line(UP + LEFT, DOWN + RIGHT, color=RED, stroke_width=8)
                cross_line2 = Line(UP + RIGHT, DOWN + LEFT, color=RED, stroke_width=8)
                red_cross = VGroup(cross_line1, cross_line2).scale(0.8).move_to(vessel_group.get_center())
                check_line1 = Line(LEFT, DOWN, color=GREEN, stroke_width=8)
                check_line2 = Line(DOWN, UP + RIGHT, color=GREEN, stroke_width=8)
                green_check = VGroup(check_line1, check_line2).scale(0.8).move_to(vessel_group.get_center())
                # 2. ANIMATION SEQUENCE
                # Phase 1: Show Copper Vessel (3s)
                self.play(Create(vessel_group), run_time=2, rate_func=smooth)
                self.wait(1)
                # Phase 2: Acid Reaction & Green Layer (6s)
                # Droplets fall
                self.play(
                    FadeIn(droplets, shift=DOWN),
                    run_time=1
                )
                self.play(
                    droplets.animate.move_to(vessel_rim.get_center() + DOWN).set_opacity(0),
                    run_time=1,
                    rate_func=linear
                )
                # Green layer forms and text appears
                self.play(
                    Create(green_layer),
                    Write(reaction_text),
                    run_time=2,
                    rate_func=smooth
                )
                # Show Red Cross (Bad)
                self.play(Create(red_cross), run_time=1)
                self.wait(1)
                # Phase 3: The Solution (Tin Coating) (5s)
                # Remove bad stuff
                self.play(
                    FadeOut(red_cross),
                    FadeOut(green_layer),
                    FadeOut(reaction_text),
                    run_time=1.5
                )
                # Apply Tin Layer
                self.play(
                    Create(tin_layer),
                    Write(tin_text),
                    run_time=2,
                    rate_func=smooth
                )
                # Phase 4: Conclusion (Good) (Remaining time ~6s)
                # Show Green Check
                self.play(Create(green_check), run_time=1)
                # Pulse the checkmark to emphasize safety
                self.play(
                    green_check.animate.scale(1.2),
                    rate_func=smooth,
                    run_time=0.5
                )
                self.play(
                    green_check.animate.scale(1/1.2),
                    rate_func=smooth,
                    run_time=0.5
                )
                self.wait(4)
        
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
