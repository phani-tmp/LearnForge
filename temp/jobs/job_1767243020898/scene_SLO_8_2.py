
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
                # Scene 8: The Process of Neutralization: Mixing Acids and Bases - Part 2
        # Duration: ~16.292 seconds
        # 1. Setup Objects
        # Test Tube Geometry
        tube_width = 1.0
        tube_height = 3.5
        tube_radius = tube_width / 2
        # Glass Tube
        left_wall = Line(start=UP * (tube_height/2), end=DOWN * (tube_height/2) + UP * tube_radius)
        left_wall.shift(LEFT * tube_radius)
        right_wall = Line(start=UP * (tube_height/2), end=DOWN * (tube_height/2) + UP * tube_radius)
        right_wall.shift(RIGHT * tube_radius)
        bottom_arc = Arc(radius=tube_radius, start_angle=PI, angle=-PI)
        bottom_arc.move_to(DOWN * (tube_height/2) + UP * tube_radius)
        test_tube_glass = VGroup(left_wall, right_wall, bottom_arc)
        test_tube_glass.set_stroke(GREY_B, 4)
        # Liquid (Dilute HCl) - Initially clear/water-like
        liquid_h = 1.5
        liquid_rect = Rectangle(height=liquid_h, width=tube_width - 0.1)
        liquid_rect.move_to(bottom_arc.get_center() + UP * (liquid_h/2 - tube_radius))
        liquid_base = Arc(radius=tube_radius - 0.05, start_angle=PI, angle=-PI)
        liquid_base.move_to(bottom_arc.get_center())
        liquid = VGroup(liquid_rect, liquid_base)
        liquid.set_stroke(width=0)
        liquid.set_fill(BLUE_A, opacity=0.3) # Clear liquid representation
        # Group Tube and Liquid
        test_tube_group = VGroup(liquid, test_tube_glass)
        test_tube_group.move_to(DOWN * 0.5)
        # Labels
        label_hcl = MathTex(r"\text{Dilute HCl}", font_size=36)
        label_hcl.next_to(test_tube_group, LEFT, buff=0.5)
        arrow_hcl = Arrow(start=label_hcl.get_right(), end=liquid.get_center(), color=WHITE, buff=0.1)
        # Dropper Geometry
        dropper_tube = Rectangle(height=1.5, width=0.2, fill_color=GREY_A, fill_opacity=0.5, stroke_color=WHITE)
        dropper_tip = Triangle(fill_color=GREY_A, fill_opacity=0.5, stroke_color=WHITE)
        dropper_tip.scale(0.2).rotate(PI)
        dropper_tip.next_to(dropper_tube, DOWN, buff=0)
        dropper_bulb = Ellipse(width=0.5, height=0.7, fill_color=BLACK, stroke_color=WHITE)
        dropper_bulb.next_to(dropper_tube, UP, buff=-0.1)
        dropper = VGroup(dropper_bulb, dropper_tube, dropper_tip)
        dropper.move_to(UP * 2.5 + RIGHT * 0.5)
        # Label Indicator
        label_pheno = MathTex(r"\text{Phenolphthalein}", font_size=30)
        label_pheno.next_to(dropper, RIGHT, buff=0.5)
        # Drops
        drop1 = Circle(radius=0.08, fill_color=WHITE, fill_opacity=0.6, stroke_width=0)
        drop1.move_to(dropper_tip.get_bottom())
        drop2 = drop1.copy()
        # Result Text
        result_text = MathTex(r"\text{Acid} + \text{Indicator} = \text{No Color Change}", color=YELLOW)
        result_text.to_edge(UP)
        # 2. Animation Sequence
        # Phase 1: Show Test Tube and HCl (0s - 4s)
        self.play(
            Create(test_tube_glass),
            FadeIn(liquid),
            run_time=2,
            rate_func=linear
        )
        self.play(
            Write(label_hcl),
            Create(arrow_hcl),
            run_time=1.5
        )
        self.wait(0.5)
        # Phase 2: Add Indicator (4s - 9s)
        self.play(
            FadeIn(dropper),
            Write(label_pheno),
            run_time=1.5
        )
        # Drop 1
        self.play(
            drop1.animate.move_to(liquid.get_top() + DOWN*0.2),
            run_time=1,
            rate_func=linear
        )
        self.play(FadeOut(drop1, run_time=0.2))
        # Drop 2
        self.play(
            drop2.animate.move_to(liquid.get_top() + DOWN*0.2),
            run_time=1,
            rate_func=linear
        )
        self.play(FadeOut(drop2, run_time=0.2))
        self.wait(0.5)
        # Phase 3: Shake and Observe (9s - 13s)
        # Remove labels for cleaner shaking
        self.play(
            FadeOut(label_hcl),
            FadeOut(arrow_hcl),
            FadeOut(dropper),
            FadeOut(label_pheno),
            run_time=1
        )
        # Shake Animation (Rotation back and forth)
        self.play(
            Rotate(test_tube_group, angle=PI/12, about_point=test_tube_group.get_top(), rate_func=smooth),
            run_time=0.5
        )
        self.play(
            Rotate(test_tube_group, angle=-PI/6, about_point=test_tube_group.get_top(), rate_func=smooth),
            run_time=0.5
        )
        self.play(
            Rotate(test_tube_group, angle=PI/12, about_point=test_tube_group.get_top(), rate_func=smooth),
            run_time=0.5
        )
        # Ensure it returns to center perfectly
        self.play(
            test_tube_group.animate.move_to(DOWN * 0.5).rotate(0),
            run_time=0.5
        )
        # Phase 4: Conclusion (13s - 16.292s)
        self.play(Write(result_text), run_time=1.5)
        # Highlight that liquid is still clear (Flash or subtle scale)
        self.play(
            liquid.animate.set_fill(BLUE_A, opacity=0.3), # Re-asserting color is unchanged
            Flash(test_tube_group, color=WHITE, line_length=0.2),
            run_time=1.5
        )
        self.wait(0.292)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.292
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
