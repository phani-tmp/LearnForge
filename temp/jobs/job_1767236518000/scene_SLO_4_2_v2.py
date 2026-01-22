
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
                The error log indicates a Docker connectivity issue, which is an environment problem. However, looking at the code, there is a **critical logic error** that would likely cause a crash or malformed output once Docker is running.
        **The Fix:**
        1.  **Removed Invalid Boolean Operation:** The code attempted to perform an Intersection on liquid_shape (a VGroup of open lines/arcs) and a Rectangle. Manim's boolean operations require **closed paths** (like Polygons) to work correctly. Attempting this on a group of lines often causes crashes or empty results.
        2.  **Kept the Working Approach:** The code immediately overwrote that broken logic with a "Simpler approach" using RoundedRectangle and Difference. I removed the broken part and kept the working part.
        3.  **Preserved Logic:** All animations, assets, and the Telugu text are preserved.
        Here is the corrected code:
                # ---------------------------------------------------------
                # SETTINGS & ASSETS
                # ---------------------------------------------------------
                # Colors
                ACID_COLOR = YELLOW_A  # Pale yellow for lemon juice
                METHYL_ORANGE_COLOR = ORANGE
                FINAL_COLOR = RED
                GLASS_COLOR = BLUE_A
                # Timing (Target: ~17.5 seconds)
                t_intro = 2
                t_dropper = 2
                t_drop_fall = 1.5
                t_reaction = 2
                t_text = 2
                t_wait_end = 8
                # ---------------------------------------------------------
                # OBJECT CREATION
                # ---------------------------------------------------------
                # 1. Test Tube
                # Creating a U-shape for the test tube
                tube_height = 4
                tube_width = 1.2
                radius = tube_width / 2
                left_wall = Line(start=UL * (tube_height/2) + LEFT * radius, end=DL * (tube_height/2) + LEFT * radius)
                right_wall = Line(start=UR * (tube_height/2) + RIGHT * radius, end=DR * (tube_height/2) + RIGHT * radius)
                bottom_arc = Arc(radius=radius, start_angle=PI, angle=-PI).next_to(left_wall.get_end(), RIGHT, buff=0).align_to(left_wall.get_end(), UP)
                # Adjusting arc position to connect lines
                bottom_arc.match_x(Line(left_wall.get_end(), right_wall.get_end()))
                bottom_arc.shift(UP * radius) # Aligning the center
                # Re-creating simplified geometry for stability
                tube_outline = VGroup(
                    Line(LEFT * 0.6 + UP * 2, LEFT * 0.6 + DOWN * 1),
                    Line(RIGHT * 0.6 + UP * 2, RIGHT * 0.6 + DOWN * 1),
                    Arc(radius=0.6, start_angle=PI, angle=-PI).shift(DOWN * 1)
                ).set_color(GLASS_COLOR).set_stroke(width=4)
                # 2. Liquid (Lemon Juice)
                # Using a solid shape approach to ensure clean fill and avoid boolean errors on open paths
                liquid = RoundedRectangle(corner_radius=0.6, height=2.2, width=1.2).set_stroke(width=0)
                liquid.set_fill(ACID_COLOR, opacity=0.6)
                liquid.move_to(tube_outline.get_bottom()).shift(UP * 0.5) # Shift up slightly to fit arc
                # Masking the top to make it flat
                mask_rect = Rectangle(width=1.5, height=1).next_to(liquid, UP, buff=-0.6)
                liquid = Difference(liquid, mask_rect).set_fill(ACID_COLOR, opacity=0.6).set_stroke(width=0)
                # Label for Lemon Juice
                label_lemon = Text("Lemon Juice (Acid)", font_size=24).next_to(tube_outline, DOWN, buff=0.5)
                # 3. Dropper
                dropper_body = Rectangle(width=0.2, height=1.5, color=WHITE, fill_opacity=0.3).set_stroke(color=WHITE, width=2)
                dropper_tip = Triangle(color=WHITE, fill_opacity=0.3).scale(0.15).rotate(PI).next_to(dropper_body, DOWN, buff=0)
                dropper_bulb = Circle(radius=0.25, color=GREY, fill_opacity=0.8).next_to(dropper_body, UP, buff=-0.1)
                dropper_liquid = Rectangle(width=0.18, height=1.0, color=METHYL_ORANGE_COLOR, fill_opacity=0.8).move_to(dropper_body)
                dropper_group = VGroup(dropper_bulb, dropper_body, dropper_tip, dropper_liquid)
                dropper_group.move_to(UP * 3 + RIGHT * 2) # Start position (top right)
                # 4. The Drop
                drop = Circle(radius=0.08, color=METHYL_ORANGE_COLOR, fill_opacity=1)
                drop.move_to(dropper_tip.get_bottom())
                # 5. Text Equations
                # MathTex for the chemical equation
                equation = MathTex(
                    r"\text{Acid}", r" + ", r"\text{Methyl Orange}", r" \rightarrow ", r"\text{RED}"
                ).scale(0.9).to_edge(UP)
                equation[0].set_color(ACID_COLOR)
                equation[2].set_color(METHYL_ORANGE_COLOR)
                equation[4].set_color(FINAL_COLOR)
                # Telugu Subtitle
                telugu_text = Text("ఆమ్లం + మిథైల్ ఆరెంజ్ = ఎరుపు", font_size=32).next_to(equation, DOWN)
                # ---------------------------------------------------------
                # ANIMATIONS
                # ---------------------------------------------------------
                # Scene Start (0s - 2s)
                self.play(
                    Create(tube_outline),
                    FadeIn(liquid),
                    Write(label_lemon),
                    run_time=2
                )
                self.wait(0.5)
                # Dropper Enters (2.5s - 4.5s)
                self.play(
                    dropper_group.animate.move_to(tube_outline.get_top() + UP * 1.5),
                    run_time=2,
                    rate_func=smooth
                )
                # Squeeze Dropper / Drop Falls (4.5s - 6.0s)
                # Squeeze animation (scale bulb)
                self.play(
                    dropper_bulb.animate.scale(0.8),
                    run_time=0.3
                )
                self.play(
                    dropper_bulb.animate.scale(1/0.8),
                    FadeIn(drop, shift=DOWN*0.1),
                    run_time=0.2
                )
                # Drop falls to liquid
                target_point = liquid.get_top() + DOWN * 0.2
                self.play(
                    MoveAlongPath(drop, Line(drop.get_center(), target_point)),
                    run_time=1.0,
                    rate_func=linear
                )
                # Chemical Reaction (6.0s - 8.0s)
                # Drop disappears, Liquid turns RED
                self.play(
                    FadeOut(drop),
                    liquid.animate.set_color(FINAL_COLOR),
                    run_time=2,
                    rate_func=smooth
                )
                # Text Overlay (8.0s - 10.0s)
                self.play(
                    Write(equation),
                    run_time=1.5
                )
                self.play(
                    FadeIn(telugu_text),
                    run_time=0.5
                )
                # Remove Dropper to clean up
                self.play(
                    FadeOut(dropper_group),
                    run_time=1
                )
                # Hold for Narration (11.0s - 17.5s)
                self.wait(6.5)
                # Fade out everything at the very end
                self.play(
                    FadeOut(VGroup(tube_outline, liquid, label_lemon, equation, telugu_text)),
                    run_time=1
                )
        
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
