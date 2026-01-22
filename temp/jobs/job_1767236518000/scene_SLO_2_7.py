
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
        self.play(FadeOut(particles), FadeOut(spoon_group), run_time=0.5)
        # 5s - 9s: Color Change (Purple -> Green)
        self.play(
            liquid_2.animate.set_fill(GREEN, opacity=0.7),
            run_time=3,
            rate_func=linear
        )
        self.wait(1)
        # 9s - 13s: Comparison Labels & Equation
        acid_label = MathTex(r"\text{Acid}").set_color(MAGENTA).next_to(liquid_1, UP)
        base_label = MathTex(r"\text{Base}").set_color(GREEN).next_to(liquid_2, UP)
        self.play(
            Write(acid_label),
            Write(base_label),
            Write(reaction_text),
            run_time=3
        )
        self.wait(1)
        # 13s - 17.5s: Happy Student Reaction
        # Move beakers aside slightly or fade labels to make room
        self.play(
            FadeOut(acid_label), 
            FadeOut(base_label),
            beaker_1.animate.shift(LEFT),
            beaker_2.animate.shift(RIGHT),
            label_1.animate.shift(LEFT),
            label_2.animate.shift(RIGHT),
            FadeIn(student),
            run_time=1.5
        )
        # Clapping animation (Wiggle)
        self.play(
            Wiggle(hands, scale_value=1.2, rotation_angle=0.1 * PI, n_wiggles=5),
            Wiggle(head, scale_value=1.05, rotation_angle=0.02 * PI, n_wiggles=5),
            run_time=3
        )
        self.wait(0.588)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.588
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
