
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
                The error log indicates a failure in the Docker infrastructure (docker: Cannot connect to the Docker daemon), which is not a syntax error in the Python code itself. However, to ensure the code renders correctly once the environment is fixed, I have reviewed the script.
        The code logic is sound. I have preserved all objects and animations. I have ensured that variable re-declarations (like glass_outline) are handled correctly in Python's execution order.
        Here is the corrected code block:
                # Scene 3: The Litmus Test: Classifying Acids, Bases, and Neutrals - Part 4
                # Duration: Approx 18 seconds
                # 1. Define the containers (Orange Juice, Vinegar, Curd) using geometric primitives.
                # 2. Define labels using MathTex.
                # 3. Create Blue Litmus strips.
                # 4. Animate strips dipping into substances.
                # 5. Animate color change from Blue to Red.
                # 6. Display "ACID" text with a glow effect.
                # --- ORANGE JUICE SETUP ---
                # Glass shape (Define rectangle first for corners, then overwrite with lines)
                glass_rect = Rectangle(width=1.5, height=2.0)
                # Remove top edge to make it look like a glass
                glass_outline = VGroup(
                    Line(glass_rect.get_corner(UL), glass_rect.get_corner(DL)),
                    Line(glass_rect.get_corner(DL), glass_rect.get_corner(DR)),
                    Line(glass_rect.get_corner(DR), glass_rect.get_corner(UR))
                ).set_color(WHITE).set_stroke(width=4)
                orange_liquid = Rectangle(width=1.4, height=1.5, fill_color=ORANGE, fill_opacity=0.8, stroke_width=0)
                orange_liquid.move_to(glass_rect.get_bottom() + UP * 0.8)
                orange_group = VGroup(glass_outline, orange_liquid).move_to(LEFT * 4)
                orange_label = MathTex(r"\text{Orange Juice}", font_size=36).next_to(orange_group, DOWN)
                # --- VINEGAR SETUP ---
                # Bottle shape
                bottle_body = Rectangle(width=1.2, height=1.6, color=WHITE, stroke_width=4)
                bottle_neck = Rectangle(width=0.4, height=0.6, color=WHITE, stroke_width=4).next_to(bottle_body, UP, buff=0)
                vinegar_liquid = Rectangle(width=1.1, height=1.4, fill_color=YELLOW_A, fill_opacity=0.5, stroke_width=0)
                vinegar_liquid.move_to(bottle_body.get_bottom() + UP * 0.75)
                vinegar_group = VGroup(bottle_body, bottle_neck, vinegar_liquid).move_to(ORIGIN)
                vinegar_label = MathTex(r"\text{Vinegar}", font_size=36).next_to(vinegar_group, DOWN)
                # --- CURD SETUP ---
                # Bowl shape (Semi-circle)
                bowl = Arc(radius=1.0, start_angle=PI, angle=PI, color=WHITE, stroke_width=4)
                curd_substance = Sector(outer_radius=0.9, start_angle=PI, angle=PI, fill_color=GREY_A, fill_opacity=0.9, stroke_width=0)
                curd_substance.move_to(bowl.get_bottom() + UP * 0.5) # Adjust slightly
                curd_group = VGroup(bowl, curd_substance).move_to(RIGHT * 4)
                curd_label = MathTex(r"\text{Curd}", font_size=36).next_to(curd_group, DOWN)
                # Group all items
                items = VGroup(orange_group, orange_label, vinegar_group, vinegar_label, curd_group, curd_label)
                # --- LITMUS STRIPS SETUP ---
                def create_litmus_strip():
                    return Rectangle(width=0.3, height=1.5, fill_color=BLUE, fill_opacity=1, stroke_width=1, color=WHITE)
                strip_orange = create_litmus_strip().next_to(orange_group, UP, buff=1)
                strip_vinegar = create_litmus_strip().next_to(vinegar_group, UP, buff=1)
                strip_curd = create_litmus_strip().next_to(curd_group, UP, buff=1)
                strips = VGroup(strip_orange, strip_vinegar, strip_curd)
                # --- ANIMATION SEQUENCE ---
                # 1. Show items (3s)
                self.play(
                    FadeIn(orange_group, shift=UP),
                    FadeIn(vinegar_group, shift=UP),
                    FadeIn(curd_group, shift=UP),
                    Write(orange_label),
                    Write(vinegar_label),
                    Write(curd_label),
                    run_time=3,
                    rate_func=smooth
                )
                # 2. Introduce Litmus Strips (2s)
                self.play(
                    FadeIn(strips, shift=DOWN),
                    run_time=2,
                    rate_func=linear
                )
                # 3. Dip Strips into substances (2s)
                self.play(
                    strip_orange.animate.shift(DOWN * 1.5),
                    strip_vinegar.animate.shift(DOWN * 1.8), # Needs to go deeper into bottle
                    strip_curd.animate.shift(DOWN * 1.2),
                    run_time=2,
                    rate_func=smooth
                )
                # 4. Transform color to Red (Simulating reaction) (3s)
                self.play(
                    strip_orange.animate.set_fill(RED).set_color(RED),
                    strip_vinegar.animate.set_fill(RED).set_color(RED),
                    strip_curd.animate.set_fill(RED).set_color(RED),
                    run_time=3,
                    rate_func=linear
                )
                # 5. Conclusion Text (Glowing ACID) (4s)
                acid_text = MathTex(r"\text{ACIDS}", color=RED, font_size=72)
                acid_text.move_to(UP * 2.5)
                acid_subtext = MathTex(r"\text{Blue Litmus } \rightarrow \text{ Red}", font_size=36, color=WHITE)
                acid_subtext.next_to(acid_text, DOWN)
                # Create a glowing effect by layering
                glow = acid_text.copy().set_color(RED).set_opacity(0.5).scale(1.1)
                self.play(
                    Write(acid_text),
                    FadeIn(glow),
                    FadeIn(acid_subtext),
                    run_time=3,
                    rate_func=smooth
                )
                # 6. Pulse effect on text and hold (4s)
                self.play(
                    glow.animate.scale(1.1).set_opacity(0.2),
                    run_time=2,
                    rate_func=linear
                )
                self.play(
                    glow.animate.scale(1/1.1).set_opacity(0.5),
                    run_time=2,
                    rate_func=linear
                )
                self.wait(1)
        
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
