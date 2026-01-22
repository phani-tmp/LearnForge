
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
                The provided code was incomplete (cut off at the end) and contained a syntax error in the Polygon definition. Additionally, the previous Docker error suggests an environment issue, but the code itself must be valid for any rendering to occur.
        Here is the fixed and completed inner code.
                # 1. Setup - Title
                # Narration: "Bases possess a slippery nature."
                title = Text("Properties of Bases", font_size=36).to_edge(UP)
                self.play(Write(title), run_time=1)
                # ---------------------------------------------------------
                # PART 1: SOAP (Slippery Nature & NaOH)
                # Narration: "Soap used for bathing contains 'Sodium Hydroxide'."
                # ---------------------------------------------------------
                # Create abstract hand (a curved line) and soap
                hand_curve = Arc(radius=3, start_angle=160*DEGREES, angle=-40*DEGREES, color=GREY_C)
                hand_curve.shift(LEFT * 2 + DOWN * 0.5)
                soap = RoundedRectangle(corner_radius=0.3, height=0.8, width=1.5, color=PINK, fill_opacity=0.8)
                soap.move_to(hand_curve.get_start())
                soap.rotate(-20*DEGREES)
                soap_label = Text("Soap", font_size=24, color=WHITE).next_to(soap, UP, buff=0.1)
                soap_group = VGroup(soap, soap_label)
                # Chemical Formula
                chem_soap_text = Text("Sodium Hydroxide", font_size=24, color=YELLOW).to_corner(UL).shift(DOWN*1.5)
                chem_soap_formula = MathTex(r"NaOH").next_to(chem_soap_text, DOWN)
                # Animate
                self.play(Create(hand_curve), FadeIn(soap_group), run_time=1.5)
                # Slipping animation (Soap slides down the arc)
                self.play(
                    MoveAlongPath(soap_group, hand_curve, rate_func=linear),
                    Write(chem_soap_text),
                    Write(chem_soap_formula),
                    run_time=3
                )
                # Indicate slippery nature
                slippery_text = Text("Slippery to touch", font_size=20, color=PINK).next_to(hand_curve, DOWN)
                self.play(FadeIn(slippery_text), run_time=1)
                self.wait(0.5)
                # Cleanup Part 1
                part1_group = VGroup(hand_curve, soap_group, slippery_text, chem_soap_text, chem_soap_formula)
                # FIX: Use generate_target for multiple transformations instead of chaining .animate
                part1_group.generate_target()
                part1_group.target.scale(0.6).to_edge(LEFT).shift(DOWN)
                self.play(
                    MoveToTarget(part1_group),
                    run_time=1.5
                )
                # ---------------------------------------------------------
                # PART 2: GLASS CLEANER (NH4OH)
                # Narration: "Glass cleaner liquid contains 'Ammonium Hydroxide'. These remove dirt easily."
                # ---------------------------------------------------------
                # Create Window
                window_frame = Rectangle(height=3, width=3, color=WHITE, stroke_width=4)
                window_glass = Rectangle(height=3, width=3, color=BLUE, fill_opacity=0.2, stroke_width=0)
                window_pane_h = Line(window_frame.get_left(), window_frame.get_right(), color=WHITE)
                window_pane_v = Line(window_frame.get_top(), window_frame.get_bottom(), color=WHITE)
                window = VGroup(window_glass, window_frame, window_pane_h, window_pane_v).to_edge(RIGHT, buff=1)
                # Create Dirt (Random dots)
                dirt_particles = VGroup(*[
                    Dot(point=window.get_center() + np.array([
                        np.random.uniform(-1.2, 1.2),
                        np.random.uniform(-1.2, 1.2),
                        0
                    ]), color=GREY_BROWN, radius=0.08)
                    for _ in range(30)
                ])
                # Create Spray Bottle (Geometric construction)
                bottle_body = RoundedRectangle(corner_radius=0.1, height=1.5, width=0.8, color=TEAL, fill_opacity=0.8)
                bottle_neck = Rectangle(height=0.4, width=0.2, color=TEAL, fill_opacity=1).next_to(bottle_body, UP, buff=0)
                # Fixed the cut-off Polygon code here
                bottle_head = Polygon(
                    [-0.2, 0, 0], [0.3, 0, 0], [0.1, 0.3, 0], [-0.2, 0.3, 0],
                    color=WHITE, fill_opacity=1
                ).next_to(bottle_neck, UP, buff=0)
                bottle_group = VGroup(bottle_body, bottle_neck, bottle_head)
                bottle_group.next_to(window, LEFT, buff=0.5)
                # Chemical Formula for Cleaner
                chem_cleaner_text = Text("Ammonium Hydroxide", font_size=24, color=YELLOW).next_to(title, DOWN, buff=0.5).to_edge(LEFT, buff=1)
                chem_cleaner_formula = MathTex(r"NH_4OH").next_to(chem_cleaner_text, DOWN)
                # Animate Appearance
                self.play(
                    FadeIn(window),
                    Create(dirt_particles),
                    FadeIn(bottle_group),
                    run_time=2
                )
                self.play(
                    Write(chem_cleaner_text),
                    Write(chem_cleaner_formula),
                    run_time=2
                )
                # Animate Cleaning (Spray removes dirt)
                spray_mist = Sector(outer_radius=2, angle=30*DEGREES, start_angle=0, color=WHITE, fill_opacity=0.3)
                spray_mist.next_to(bottle_head, RIGHT, buff=0)
                self.play(
                    FadeIn(spray_mist, run_time=0.2),
                    FadeOut(dirt_particles, run_time=1.5),
                    FadeOut(spray_mist, run_time=0.5)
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
