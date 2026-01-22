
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
                # Scene 1: Introduction to Tastes and Natural Indicators - Part 4
        # Duration: ~21.62 seconds
        # 1. SETUP OBJECTS
        # -----------------------------------------
        # Define the Paper
        paper_width = 6
        paper_height = 4
        white_paper = Rectangle(width=paper_width, height=paper_height, color=GREY, fill_color=WHITE, fill_opacity=1)
        white_paper.move_to(ORIGIN)
        # Define the Turmeric Paste Layer (Initially invisible/width 0)
        # We use YELLOW_E for "wet" paste, then transform to YELLOW for "dry"
        wet_turmeric_layer = Rectangle(width=0.1, height=paper_height, color=YELLOW_E, fill_color=YELLOW_E, fill_opacity=0.9, stroke_width=0)
        wet_turmeric_layer.align_to(white_paper, LEFT)
        # Define the Brush
        brush_handle = Line(UP * 1.5, DOWN * 0.5, color=GREY, stroke_width=8)
        brush_bristles = Rectangle(width=0.8, height=0.6, color=GOLD, fill_color=GOLD, fill_opacity=1)
        brush_bristles.next_to(brush_handle, DOWN, buff=0)
        brush = VGroup(brush_handle, brush_bristles)
        # Position brush ready to paint
        brush.next_to(white_paper, LEFT)
        # Define Turmeric Bowl (Visual context)
        turmeric_bowl_shape = Arc(radius=0.8, start_angle=PI, angle=PI, color=WHITE)
        turmeric_bowl_top = Line(turmeric_bowl_shape.get_left(), turmeric_bowl_shape.get_right(), color=WHITE)
        turmeric_contents = Arc(radius=0.7, start_angle=PI, angle=PI, color=YELLOW_E, fill_color=YELLOW_E, fill_opacity=1)
        turmeric_bowl = VGroup(turmeric_bowl_shape, turmeric_bowl_top, turmeric_contents)
        turmeric_bowl.to_corner(UL)
        # Define Soapy Water Bowl (For the end)
        soap_bowl_shape = Arc(radius=0.8, start_angle=PI, angle=PI, color=WHITE)
        soap_bowl_top = Line(soap_bowl_shape.get_left(), soap_bowl_shape.get_right(), color=WHITE)
        soap_contents = Arc(radius=0.7, start_angle=PI, angle=PI, color=TEAL, fill_color=TEAL, fill_opacity=0.6)
        soap_bowl = VGroup(soap_bowl_shape, soap_bowl_top, soap_contents)
        soap_bowl.to_corner(UR)
        soap_label = MathTex(r"\text{Soapy Water}", font_size=24).next_to(soap_bowl, DOWN)
        # Labels
        label_turmeric_paper = MathTex(r"\text{Turmeric Paper (Natural Indicator)}", color=BLACK, font_size=36)
        label_turmeric_paper.move_to(white_paper.get_center())
        # 2. ANIMATION SEQUENCE
        # -----------------------------------------
        # Section 1: Intro (Make paste, apply to paper)
        # Narration: "Mundu ga, pasupu podi lo konchem water kalipi paste la cheyandi..."
        self.play(
            FadeIn(white_paper),
            FadeIn(turmeric_bowl),
            FadeIn(brush),
            run_time=2
        )
        # Move brush to bowl to "dip"
        self.play(
            brush.animate.next_to(turmeric_bowl, RIGHT).rotate(-PI/4),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            brush.animate.move_to(white_paper.get_left() + RIGHT * 0.5).rotate(PI/4),
            run_time=1.5,
            rate_func=smooth
        )
        # Section 2: Painting the Paper
        # Narration: "Ee paste ni white paper mida motham rayandi..."
        # Animate the brush moving right and the yellow layer growing
        final_turmeric_layer = Rectangle(width=paper_width, height=paper_height, color=YELLOW_E, fill_color=YELLOW_E, fill_opacity=0.9, stroke_width=0)
        final_turmeric_layer.move_to(white_paper.get_center())
        self.add(wet_turmeric_layer) # Add the sliver to start the transform
        self.play(
            brush.animate.move_to(white_paper.get_right() + RIGHT * 0.5),
            Transform(wet_turmeric_layer, final_turmeric_layer),
            run_time=5,
            rate_func=linear
        )
        # Remove brush temporarily
        self.play(FadeOut(brush), run_time=0.5)
        # Section 3: Drying
        # Narration: "Danni konchem sepu aaraniyyandi..."
        # Change color to bright yellow to simulate drying
        dried_layer = final_turmeric_layer.copy().set_color(YELLOW).set_fill(YELLOW)
        self.play(
            Transform(wet_turmeric_layer, dried_layer),
            run_time=2.5,
            rate_func=smooth
        )
        # Section 4: Labeling
        # Narration: "Ippudu mee daggara 'Turmeric Paper' ready ga undi..."
        self.play(
            Write(label_turmeric_paper),
            run_time=2
        )
        self.wait(1)
        # Section 5: Soapy Water Setup
        # Narration: "Ippudu asalu magic chuddam."
        # Bring back brush (cleaned), show soapy water
        brush.move_to(white_paper.get_right() + RIGHT * 2)
        brush_bristles.set_color(WHITE) # Clean brush
        self.play(
            FadeIn(soap_bowl),
            Write(soap_label),
            FadeIn(brush),
            run_time=2
        )
        # Dip brush in soapy water
        self.play(
            brush.animate.next_to(soap_bowl, UP).shift(DOWN*0.5),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            brush.animate.shift(UP * 0.5),
            brush_bristles.animate.set_color(TEAL), # Brush picks up soap
            run_time=1.5,
            rate_func=smooth
        )
        # Final wait to hit ~21.6s
        self.wait(0.6)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.62
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
