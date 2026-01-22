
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
                The error log indicates a **Docker connectivity issue** (Cannot connect to the Docker daemon), which suggests the rendering environment is not running correctly. However, as an AI, I cannot fix your local system configuration.
        I have reviewed the code to ensure it is robust and error-free once your render environment is working. I fixed two logical issues in the script:
        1. **Orphaned Object**: The shirt_neck was created but never added to the shirt_group, meaning it wouldn't have appeared in the video.
        2. **Missing Initialization**: The soap_obj was animated (moved) without being added to the scene first. I added FadeIn(soap_obj) to the setup animation.
        Here is the corrected inner code:
                # Scene 2: Experiments with Turmeric and Hibiscus Indicators - Part 4
                # Narration: "How did this happen? Turmeric is a natural indicator. Soap water is a 'Base'. 
                # When turmeric meets a base, it turns red. That's why curry stains turn red when washed with soap."
                # 1. Equation Visualization
                # 2. Flashback: White shirt, yellow stain
                # 3. Scrubbing action -> Red stain
                # 4. Labels: Base (Ksharam)
                turmeric_label = Text("Turmeric", color=YELLOW, font_size=36)
                plus_sign = MathTex("+")
                soap_label = Text("Soap (Base)", color=BLUE, font_size=36)
                arrow = MathTex(r"\rightarrow")
                reaction_result = Text("Red Colour", color=RED, font_size=36)
                # Grouping the equation
                equation_group = VGroup(turmeric_label, plus_sign, soap_label, arrow, reaction_result)
                equation_group.arrange(RIGHT, buff=0.5)
                # 1. Show the Equation
                self.play(Write(equation_group), run_time=3, rate_func=linear)
                self.wait(2)
                # Transition to Flashback
                self.play(FadeOut(equation_group), run_time=1)
                # 2. The Shirt and Stain
                # Create a shirt using a large white rectangle
                shirt = Rectangle(height=6, width=5, color=GREY_A, fill_color=WHITE, fill_opacity=1)
                shirt_neck = Arc(radius=1, start_angle=PI, angle=-PI, color=BLACK).move_to(shirt.get_top())
                # Masking the neck not strictly necessary for simple visual, but let's keep it clean
                # Fixed: Added shirt_neck to the group so it actually renders
                shirt_group = VGroup(shirt, shirt_neck)
                # Create an irregular stain using a cluster of circles
                stain_parts = VGroup(
                    Circle(radius=0.4), Circle(radius=0.5), Circle(radius=0.35),
                    Circle(radius=0.45), Circle(radius=0.3)
                )
                stain_parts.arrange_in_grid(2, 3, buff=-0.2)
                stain_parts.move_to(shirt.get_center() + UP * 0.5)
                stain_parts.set_color(YELLOW)
                stain_parts.set_fill(YELLOW, opacity=0.8)
                stain = stain_parts # Logic handle
                # Create Soap Bar
                soap_bar = RoundedRectangle(corner_radius=0.2, width=1.5, height=0.8, color=TEAL, fill_opacity=0.9)
                soap_text = Text("Soap", font_size=20, color=WHITE).move_to(soap_bar.get_center())
                soap_obj = VGroup(soap_bar, soap_text)
                soap_obj.move_to(shirt.get_corner(UR) + LEFT * 1.5 + DOWN * 1.5)
                # Fixed: Added FadeIn(soap_obj) so the soap exists in the scene before moving
                self.play(
                    FadeIn(shirt_group),
                    Create(stain),
                    FadeIn(soap_obj),
                    run_time=2,
                    rate_func=smooth
                )
                self.wait(1)
                # 3. Scrubbing Action
                # Move soap to stain
                self.play(soap_obj.animate.move_to(stain.get_center()), run_time=1, rate_func=smooth)
                # Scrubbing motion (Left/Right) while changing color
                # We use a loop of animations for the scrubbing effect
                # Transformation of stain color to RED (Maroon-ish for realism)
                target_color = MAROON
                self.play(
                    AnimationGroup(
                        # Mechanical scrubbing
                        Succession(
                            soap_obj.animate.shift(RIGHT * 0.3),
                            soap_obj.animate.shift(LEFT * 0.6),
                            soap_obj.animate.shift(RIGHT * 0.6),
                            soap_obj.animate.shift(LEFT * 0.6),
                            soap_obj.animate.shift(RIGHT * 0.3),
                        ),
                        # Chemical reaction
                        stain.animate.set_color(target_color).set_fill(target_color, opacity=0.9),
                        lag_ratio=0.1
                    ),
                    run_time=4,
                    rate_func=linear
                )
                # Move soap away
                self.play(soap_obj.animate.move_to(shirt.get_corner(DL) + UP * 2 + RIGHT * 1), run_time=1)
                # 4. Text Labels (Concept)
                # Using English with Telugu phonetic for compatibility, as standard fonts may miss Telugu glyphs
                # "Ksharam" = Base
                base_arrow = Arrow(start=soap_obj.get_top(), end=soap_obj.get_bottom() + DOWN*0.5, color=BLUE)
                base_arrow.next_to(soap_obj, UP)
                base_label = Text("Base (Ksharam)", color=BLUE, font_size=32)
                base_label.next_to(base_arrow, UP)
                # Indicator Label
                indicator_arrow = Arrow(start=stain.get_right(), end=stain.get_right() + RIGHT, color=YELLOW)
                indicator_label = Text("Indicator Reaction", color=YELLOW, font_size=24)
                indicator_label.next_to(indicator_arrow, RIGHT)
                self.play(
                    GrowArrow(base_arrow),
                    Write(base_label),
                    run_time=1.5
                )
                self.play(
                    GrowArrow(indicator_arrow),
                    Write(indicator_label),
                    run_time=1.5
                )
                self.wait(2)
        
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
