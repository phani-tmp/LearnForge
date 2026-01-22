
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
                # ---------------------------------------------------------
        # SCENE SETUP & ASSETS
        # ---------------------------------------------------------
        # 1. LEMON JUICE & SUGAR SETUP
        # Glass U-shape
        glass_left = Line(UP + LEFT, DOWN + LEFT)
        glass_bottom = Line(DOWN + LEFT, DOWN + RIGHT)
        glass_right = Line(DOWN + RIGHT, UP + RIGHT)
        glass = VGroup(glass_left, glass_bottom, glass_right).set_color(WHITE).set_stroke(width=4)
        glass.scale(0.8).shift(LEFT * 3)
        # Liquid (Lemon Juice)
        liquid = Rectangle(width=1.6, height=1.5, color=YELLOW, fill_opacity=0.7)
        liquid.move_to(glass.get_bottom() + UP * 0.75)
        # Spoon
        spoon_handle = Line(UP*2, DOWN*0.2, color=GREY).set_stroke(width=3)
        spoon_bowl = Ellipse(width=0.4, height=0.2, color=GREY, fill_opacity=0.5).move_to(spoon_handle.get_end())
        spoon = VGroup(spoon_handle, spoon_bowl).move_to(glass.get_top() + UP)
        # Sugar Particles
        sugar_particles = VGroup(*[
            Dot(radius=0.03, color=WHITE).move_to(spoon_bowl.get_center() + np.array([np.random.uniform(-0.1, 0.1), np.random.uniform(0, 0.1), 0]))
            for _ in range(15)
        ])
        # Group for Lemon Scene
        lemon_scene_group = VGroup(glass, liquid, spoon, sugar_particles)
        # 2. BOILING POT SETUP
        pot_body = Rectangle(width=2.5, height=1.5, color=GREY, fill_opacity=1).set_stroke(color=WHITE)
        pot_handle_l = Line(pot_body.get_left(), pot_body.get_left() + LEFT*0.3).set_stroke(width=4)
        pot_handle_r = Line(pot_body.get_right(), pot_body.get_right() + RIGHT*0.3).set_stroke(width=4)
        pot = VGroup(pot_body, pot_handle_l, pot_handle_r).shift(RIGHT * 3 + DOWN * 0.5)
        # Fire
        fire_tris = VGroup(*[
            Triangle().scale(0.2).set_style(fill_opacity=0.8, fill_color=RED, stroke_width=0).next_to(pot_body, DOWN, buff=0).shift(LEFT * 0.5 + RIGHT * i * 0.5)
            for i in range(3)
        ])
        # Steam
        steam_lines = VGroup(*[
            Line(ORIGIN, UP * 0.8).set_stroke(width=2, color=WHITE).move_to(pot.get_top() + UP * 0.2 + RIGHT * (i - 1) * 0.5)
            for i in range(3)
        ])
        cooking_group = VGroup(pot, fire_tris, steam_lines)
        # 3. STUDENT & TEXT SETUP
        head = Circle(radius=0.3, color=WHITE)
        body = Line(head.get_bottom(), head.get_bottom() + DOWN * 1.5)
        arms = Line(body.get_top() + DOWN * 0.4 + LEFT * 0.5, body.get_top() + DOWN * 0.4 + RIGHT * 0.5)
        legs = VGroup(
            Line(body.get_bottom(), body.get_bottom() + DOWN * 0.5 + LEFT * 0.3),
            Line(body.get_bottom(), body.get_bottom() + DOWN * 0.5 + RIGHT * 0.3)
        )
        student = VGroup(head, body, arms, legs).set_color(TEAL).scale(0.8).to_edge(DL)
        # Labels/Equations
        reaction_text = MathTex(r"\text{Lemon} + \text{Sugar} \rightarrow \text{Taste Change}").scale(0.7).to_edge(UP)
        observation_text = MathTex(r"\text{Observation} = \text{Nature of Substance}").scale(0.7).next_to(reaction_text, DOWN)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total ~14s)
        # ---------------------------------------------------------
        # Phase 1: Lemon Juice Mixing (0s - 5s)
        self.play(
            Create(glass),
            FadeIn(liquid),
            run_time=1.5
        )
        # Spoon enters and sugar falls
        self.play(
            spoon.animate.shift(DOWN * 1.2),
            sugar_particles.animate.shift(DOWN * 1.2),
            run_time=1
        )
        # Sugar falls into liquid
        self.play(
            sugar_particles.animate.shift(DOWN * 0.8).set_opacity(0), # Dissolving
            run_time=1
        )
        # Stirring motion (Wiggle/Rotation)
        self.play(
            Rotate(spoon, angle=PI/6, about_point=spoon.get_top(), rate_func=linear),
            run_time=0.5
        )
        self.play(
            Rotate(spoon, angle=-PI/3, about_point=spoon.get_top(), rate_func=linear),
            run_time=0.5
        )
        self.play(
            Rotate(spoon, angle=PI/6, about_point=spoon.get_top(), rate_func=linear),
            FadeOut(spoon),
            run_time=0.5
        )
        # Phase 2: Cooking/Boiling (5s - 9s)
        self.play(
            FadeIn(cooking_group),
            Write(reaction_text),
            run_time=1.5
        )
        # Animate boiling (Fire flickering and Steam rising)
        self.play(
            Wiggle(fire_tris, scale_value=1.2, rotation_angle=0.1 * PI),
            steam_lines.animate.shift(UP * 0.5).set_opacity(0),
            run_time=2.5,
            rate_func=linear
        )
        # Reset steam for visual loop implication (optional, but keeping it clean for transition)
        # Phase 3: Observation (9s - 14s)
        # Shift items to make space for student logic
        self.play(
            lemon_scene_group.animate.scale(0.7).shift(LEFT),
            cooking_group.animate.scale(0.7).shift(RIGHT),
            Create(student),
            run_time=1.5
        )
        # Student thinks/observes
        thought_lines = VGroup(
            DashedLine(student.get_top(), glass.get_bottom(), color=TEAL),
            DashedLine(student.get_top(), pot.get_bottom(), color=TEAL)
        )
        self.play(
            Create(thought_lines),
            Write(observation_text),
            run_time=2
        )
        # Final pause for narration sync
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.012
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
