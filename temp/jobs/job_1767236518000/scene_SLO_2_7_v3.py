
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
                The error log indicates a Docker infrastructure issue, but the provided code snippet was also incomplete (cut off at the end). Below is the corrected and completed inner code for the construct method.
                # Helper function for beaker
                def create_beaker(liquid_color, position):
                    # Glass container
                    # Using relative directions UL, DL, DR, UR
                    p1 = UL * 0.1 + LEFT * 0.5
                    p2 = DL * 1.0 + LEFT * 0.5
                    p3 = DR * 1.0 + RIGHT * 0.5
                    p4 = UR * 0.1 + RIGHT * 0.5
                    glass_outline = VGroup(
                        Line(p1, p2),
                        Line(p2, p3),
                        Line(p3, p4)
                    ).set_stroke(WHITE, 4)
                    # Liquid
                    liquid = Rectangle(width=1.0, height=0.8)
                    liquid.set_fill(liquid_color, opacity=0.7)
                    liquid.set_stroke(width=0)
                    liquid.align_to(glass_outline.get_bottom(), DOWN) # align_to uses DOWN vector
                    beaker_group = VGroup(glass_outline, liquid).move_to(position)
                    return beaker_group, liquid
                # Scene 2: Experiments with Turmeric and Hibiscus Indicators - Part 7
                # Duration: ~17.5s
                # 1. Setup the scene
                # Glass 1 (Left): Already Acidic (Dark Pink/Magenta)
                # Glass 2 (Right): Neutral Hibiscus (Purple) initially
                glass_1_pos = LEFT * 3
                glass_2_pos = RIGHT * 3
                beaker_1, liquid_1 = create_beaker(MAGENTA, glass_1_pos)
                beaker_2, liquid_2 = create_beaker(PURPLE, glass_2_pos)
                # Labels
                label_1 = MathTex(r"\text{Glass 1}").next_to(beaker_1, DOWN)
                label_2 = MathTex(r"\text{Glass 2}").next_to(beaker_2, DOWN)
                # Spoon with baking soda (Base)
                spoon_handle = Line(UR, DL).set_stroke(GREY, 4).scale(0.5)
                spoon_bowl = Circle(radius=0.15).set_fill(WHITE, opacity=1).set_stroke(GREY, 2)
                spoon_bowl.move_to(spoon_handle.get_start())
                spoon_contents = Circle(radius=0.1).set_fill(WHITE, opacity=1).set_stroke(width=0).move_to(spoon_bowl.get_center())
                spoon_group = VGroup(spoon_handle, spoon_bowl, spoon_contents)
                spoon_group.move_to(UP * 3 + RIGHT * 3) # Start above Glass 2
                # Particles for pouring
                particles = VGroup(*[
                    Circle(radius=0.03).set_fill(WHITE, opacity=0.8).set_stroke(width=0)
                    for _ in range(5)
                ])
                particles.arrange(DOWN, buff=0.1)
                # Reaction Equation
                reaction_text = MathTex(r"\text{Hibiscus (Purple)} + \text{Base} \rightarrow \text{Green}")
                reaction_text.scale(0.8).to_edge(UP)
                # Happy Student (Abstract Geometric)
                head = Circle(radius=0.5).set_fill(YELLOW, opacity=1).set_stroke(GOLD, 2)
                eye_l = Circle(radius=0.05).set_fill(BLACK, opacity=1).move_to(head.get_center() + UL * 0.15)
                eye_r = Circle(radius=0.05).set_fill(BLACK, opacity=1).move_to(head.get_center() + UR * 0.15)
                smile = Arc(radius=0.25, start_angle=PI + PI/4, angle=PI/2).set_stroke(BLACK, 3).move_to(head.get_center() + DOWN * 0.1)
                hands = VGroup(
                    Circle(radius=0.15).set_fill(YELLOW, opacity=1).move_to(head.get_left() + DOWN * 0.2 + LEFT * 0.2),
                    Circle(radius=0.15).set_fill(YELLOW, opacity=1).move_to(head.get_right() + DOWN * 0.2 + RIGHT * 0.2)
                )
                student = VGroup(head, eye_l, eye_r, smile, hands).scale(0.8).move_to(ORIGIN)
                # Animation Sequence
                # 0s - 2s: Intro
                self.play(
                    FadeIn(beaker_1),
                    FadeIn(beaker_2),
                    Write(label_1),
                    Write(label_2),
                    run_time=2
                )
                # 2s - 5s: Add Base to Glass 2
                self.play(spoon_group.animate.move_to(beaker_2.get_top() + UP * 0.5), run_time=1.5, rate_func=smooth)
                particles.move_to(spoon_bowl.get_center())
                self.play(
                    Rotate(spoon_group, angle=-PI/4, about_point=spoon_bowl.get_center()),
                    MoveAlongPath(particles, Line(spoon_bowl.get_center(), liquid_2.get_top())),
                    run_time=1.0
                )
                # Color change and conclusion
                self.play(
                    liquid_2.animate.set_fill(GREEN, opacity=0.7),
                    FadeOut(particles),
                    FadeOut(spoon_group),
                    Write(reaction_text),
                    run_time=2
                )
                self.play(FadeIn(student), run_time=1)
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
