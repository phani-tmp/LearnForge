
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
                # 1. Introduction - Equation (0s - 3s)
        # Narration: "Acids and bases mix to form salts."
        equation = MathTex(
            r"\text{Acid} + \text{Base} \rightarrow \text{Salt} + \text{Water}"
        ).scale(0.8).to_edge(UP)
        self.play(Write(equation), run_time=2, rate_func=linear)
        self.wait(1)
        # 2. Common Salt Setup (Left Side) (3s - 7s)
        # Narration: "The salt we eat is a salt."
        # Bowl Geometry
        bowl_body = Arc(start_angle=PI, angle=PI, radius=1, color=WHITE)
        bowl_top = Line(LEFT, RIGHT, color=WHITE).move_to(bowl_body.get_top())
        curry_fill = Arc(start_angle=PI, angle=PI, radius=0.95, color=ORANGE, fill_opacity=0.8)
        curry_fill.move_to(bowl_body.get_center() + DOWN*0.05)
        bowl_group = VGroup(bowl_body, bowl_top, curry_fill).scale(0.8).shift(LEFT * 4 + DOWN)
        salt_label = MathTex(r"\text{Common Salt}", r"(\text{NaCl})").scale(0.6)
        salt_label.next_to(bowl_group, UP)
        # Salt Particles
        salt_particles = VGroup(*[
            Dot(radius=0.05, color=WHITE) for _ in range(8)
        ])
        salt_particles.arrange(RIGHT, buff=0.1).next_to(salt_label, DOWN, buff=0.2)
        self.play(
            FadeIn(bowl_group),
            FadeIn(salt_label),
            run_time=1,
            rate_func=smooth
        )
        # Animate salt falling
        self.play(
            salt_particles.animate.shift(DOWN * 1.5).set_opacity(0),
            run_time=1.5,
            rate_func=linear
        )
        # 3. Baking Soda Setup (ORIGIN) (7s - 12s)
        # Narration: "Baking soda makes bhajjis soft."
        # Pan Geometry
        pan_body = Arc(start_angle=PI, angle=PI, radius=1, color=GREY)
        pan_handle = Line(pan_body.get_right(), pan_body.get_right() + RIGHT * 1.5, color=GREY, stroke_width=5)
        oil_fill = Arc(start_angle=PI, angle=PI, radius=0.9, color=YELLOW, fill_opacity=0.6).move_to(pan_body.get_center() + DOWN*0.1)
        pan_group = VGroup(pan_body, pan_handle, oil_fill).scale(0.8).shift(DOWN)
        baking_label = MathTex(r"\text{Baking Soda}", r"(\text{NaHCO}_3)").scale(0.6)
        baking_label.next_to(pan_group, UP)
        # Bhajjis (Dough -> Puffed)
        bhajji_1 = Circle(radius=0.15, color=GOLD_E, fill_opacity=1).move_to(pan_group.get_center() + LEFT*0.4 + DOWN*0.2)
        bhajji_2 = Circle(radius=0.15, color=GOLD_E, fill_opacity=1).move_to(pan_group.get_center() + RIGHT*0.4 + DOWN*0.2)
        bhajjis = VGroup(bhajji_1, bhajji_2)
        self.play(
            FadeIn(pan_group),
            FadeIn(bhajjis),
            FadeIn(baking_label),
            run_time=1,
            rate_func=smooth
        )
        # Puffing animation
        self.play(
            bhajjis.animate.scale(1.5).set_color(GOLD),
            run_time=2,
            rate_func=smooth
        )
        # 4. Washing Soda Setup (Right Side) (12s - 16s)
        # Narration: "Washing soda is used for clothes."
        # Bucket Geometry
        p1 = DL * 0.8 + LEFT * 0.2
        p2 = DR * 0.8 + RIGHT * 0.2
        p3 = UR * 1.0 + RIGHT * 0.3
        p4 = UL * 1.0 + LEFT * 0.3
        bucket_shape = Polygon(p1, p2, p3, p4, color=BLUE_E, stroke_width=4)
        water_level = Polygon(p1, p2, p3 + DOWN*0.3 + LEFT*0.05, p4 + DOWN*0.3 + RIGHT*0.05, color=BLUE, fill_opacity=0.5, stroke_width=0)
        bucket_group = VGroup(bucket_shape, water_level).scale(0.8).shift(RIGHT * 4 + DOWN * 0.5)
        washing_label = MathTex(r"\text{Washing Soda}", r"(\text{Na}_2\text{CO}_3)").scale(0.6)
        washing_label.next_to(bucket_group, UP)
        # Bubbles
        bubbles = VGroup(*[
            Circle(radius=0.05 + i*0.01, color=WHITE, stroke_width=1).move_to(bucket_group.get_center() + DOWN*0.5 + RIGHT*(i*0.2 - 0.3))
            for i in range(4)
        ])
        self.play(
            FadeIn(bucket_group),
            FadeIn(washing_label),
            run_time=1,
            rate_func=smooth
        )
        self.play(
            Create(bubbles),
            bubbles.animate.shift(UP * 1.2).set_opacity(0),
            run_time=2,
            rate_func=linear
        )
        # 5. Final Composite (16s - 17.012s)
        # Narration: "These are all salts."
        final_group = VGroup(
            bowl_group, salt_label,
            pan_group, bhajjis, baking_label,
            bucket_group, washing_label
        )
        # Subtle scale pulse to emphasize they are all in the same category
        self.play(
            final_group.animate.scale(1.05),
            run_time=1,
            rate_func=smooth
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.012
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
