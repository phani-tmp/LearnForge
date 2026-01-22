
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
                The error log indicates a system-level issue (docker: Cannot connect to the Docker daemon), which means the Docker service is not running on your machine. However, looking at the code, there is a potential compatibility issue with how the beaker's dimensions are set (beaker_glass.width = 2). In many versions of Manim, direct property assignment for dimensions may not work as intended or can raise errors. It is safer to use .set_width() and .set_height().
        Here is the corrected inner code with the dimension setters fixed to ensure the code runs correctly once your Docker environment is active.
                # ---------------------------------------------------------
                # SCENE CONFIGURATION
                # Duration: ~18.6 seconds
                # Theme: Extraction of Litmus from Lichens
                # ---------------------------------------------------------
                # 1. VISUALIZATION OF LICHENS ON A ROCK
                # Create a procedural rock shape using a grey ellipse
                rock = Ellipse(width=5, height=3, color=GREY, fill_opacity=1)
                # Create Lichen patches (irregular shapes)
                # Using a VGroup to hold multiple lichen patches
                lichens = VGroup()
                # Define positions relative to rock center
                lichen_positions = [
                    UP * 0.5 + LEFT * 1.0,
                    UP * 0.8 + RIGHT * 0.5,
                    DOWN * 0.5 + RIGHT * 1.2,
                    DOWN * 0.2 + LEFT * 1.5,
                    ORIGIN
                ]
                # Colors from the allowed list: TEAL and GREEN represent the natural lichen colors
                lichen_colors = [TEAL, GREEN, TEAL, GREEN, TEAL]
                for i, pos in enumerate(lichen_positions):
                    patch = Circle(radius=0.4, color=lichen_colors[i], fill_opacity=0.9)
                    patch.move_to(rock.get_center() + pos)
                    # Deform the circle to make it look organic
                    patch.stretch(1.3, dim=0)
                    patch.set_stroke(width=0)
                    lichens.add(patch)
                # Group rock and lichens together
                rock_group = VGroup(rock, lichens)
                # Label for the source
                lichen_label = Text("Lichens", font_size=40, color=WHITE).next_to(rock_group, UP)
                # ANIMATION: Fade in the rock and lichens
                self.play(
                    FadeIn(rock_group),
                    Write(lichen_label),
                    run_time=2,
                    rate_func=smooth
                )
                self.wait(2)
                # 2. EXTRACTION PROCESS (TRANSITION TO BEAKER)
                # Create a beaker representation
                beaker_glass = VGroup(
                    Line(UL, DL),
                    Line(DL, DR),
                    Line(DR, UR)
                ).set_stroke(WHITE, 4)
                # Scale and position beaker
                # Fixed: Use set_width/set_height instead of property assignment
                beaker_glass.set_width(2)
                beaker_glass.set_height(2.5)
                beaker_glass.move_to(ORIGIN)
                # Liquid dye inside (Neutral Litmus is often purple, using MAROON/RED mix logic)
                # Using MAROON from allowed colors to represent the extract
                liquid = Rectangle(
                    width=1.8, 
                    height=1.5, 
                    fill_color=MAROON, 
                    fill_opacity=0.8, 
                    stroke_width=0
                )
                liquid.move_to(beaker_glass.get_bottom() + UP * (liquid.height/2 + 0.1))
                beaker_group = VGroup(beaker_glass, liquid)
                # Label for the extract
                indicator_label = Text("Natural Indicator", font_size=40, color=WHITE).next_to(beaker_group, UP)
                # ANIMATION: Transform Lichens into Dye (Extraction metaphor)
                self.play(
                    ReplacementTransform(rock_group, liquid),
                    Create(beaker_glass),
                    ReplacementTransform(lichen_label, indicator_label),
                    run_time=3,
                    rate_func=smooth
                )
                self.wait(2)
                # 3. LITMUS PAPER STRIPS (BLUE AND RED)
                # Define dimensions for the strips
                strip_width = 1.0
                strip_height = 4.0
                # Create Blue Litmus Strip
                blue_strip = Rectangle(
                    width=strip_width, 
                    height=strip_height, 
                    fill_color=BLUE, 
                    fill_opacity=1, 
                    stroke_color=WHITE, 
                    stroke_width=2
                )
                # Create Red Litmus Strip
                red_strip = Rectangle(
                    width=strip_width, 
                    height=strip_height, 
                    fill_color=RED, 
                    fill_opacity=1, 
                    stroke_color=WHITE, 
                    stroke_width=2
                )
                # Position them side by side
                blue_strip.move_to(LEFT * 2)
                red_strip.move_to(RIGHT * 2)
                strips_group = VGroup(blue_strip, red_strip)
                # Labels for the strips
                blue_label = Text("Blue Litmus", font_size=30).next_to(blue_strip, DOWN)
                red_label = Text("Red Litmus", font_size=30).next_to(red_strip, DOWN)
                labels_group = VGroup(blue_label, red_label)
                # ANIMATION: Transform Beaker into Paper Strips
                self.play(
                    ReplacementTransform(beaker_group, strips_group),
                    ReplacementTransform(indicator_label, labels_group),
                    run_time=3,
                    rate_func=smooth
                )
                # Emphasize the two types available in the lab
                self.play(
                    Indicate(blue_strip, color=TEAL),
                    Indicate(red_strip, color=GOLD),
                    run_time=2,
                    rate_func=linear
                )
                # Final wait to fill time
                self.wait(4.6)
        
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
