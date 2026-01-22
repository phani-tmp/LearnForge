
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
                The error RuntimeError: latex failed but did not produce a log file indicates that the LaTeX compiler (used by MathTex) is failing to execute properly in your environment. This is a common issue when rendering text labels if the LaTeX installation is incomplete or misconfigured.
        **Fix:** Replace MathTex(r"\text{...}") with Text("..."). The Text class uses system fonts and does not require LaTeX compilation, making it much more robust for standard text labels.
        Here is the corrected code:
                # Scene 7: Acid Rain in Visakhapatnam
                # Duration: ~12 seconds
                # 1. SETUP VISUALS
                # -----------------------------------------
                # Abstract Map Representation
                # Since we cannot load external SVG files, we create a geometric abstraction.
                india_outline = Polygon(
                    [-2, 3, 0], [2, 3, 0], [3, 0, 0], [0, -3.5, 0], [-3, 0, 0],
                    color=WHITE, stroke_width=2, fill_color=BLACK, fill_opacity=0.5
                )
                india_label = Text("India").scale(0.8).move_to(india_outline.get_center() + UP)
                # Andhra Pradesh (AP) Region (Abstract polygon inside India)
                ap_region = Polygon(
                    [0.5, -1, 0], [1.5, -0.5, 0], [1.8, -1.5, 0], [0.8, -2, 0],
                    color=BLUE, fill_color=BLUE, fill_opacity=0.5
                )
                ap_label = Text("Andhra Pradesh").scale(0.6).next_to(ap_region, LEFT)
                # Visakhapatnam Dot
                vizag_coord = [1.7, -1.0, 0]
                vizag_dot = Dot(point=vizag_coord, color=RED)
                vizag_label = Text("Visakhapatnam").scale(0.5).next_to(vizag_dot, RIGHT)
                map_group = VGroup(india_outline, india_label, ap_region, ap_label, vizag_dot, vizag_label)
                # Industrial Skyline (For the second part of the scene)
                ground = Line(start=LEFT*4, end=RIGHT*4, color=GREY)
                factory_1 = Rectangle(width=1, height=1.5, color=GREY_A, fill_opacity=1).move_to(LEFT*2 + DOWN*0.25)
                chimney_1 = Rectangle(width=0.3, height=1, color=GREY_B, fill_opacity=1).next_to(factory_1, UP, buff=0)
                factory_2 = Rectangle(width=1.5, height=1, color=GREY_C, fill_opacity=1).move_to(RIGHT*0.5 + DOWN*0.5)
                chimney_2 = Rectangle(width=0.2, height=1.2, color=GREY_B, fill_opacity=1).move_to(RIGHT*0.5 + UP*0.6)
                factories = VGroup(ground, factory_1, chimney_1, factory_2, chimney_2)
                # Pollution / Smoke
                smoke_1 = Circle(radius=0.2, color=GREY, fill_opacity=0.6).move_to(chimney_1.get_top() + UP*0.3)
                smoke_2 = Circle(radius=0.3, color=GREY, fill_opacity=0.6).move_to(chimney_2.get_top() + UP*0.3)
                cloud_mass = VGroup(
                    Ellipse(width=4, height=1.5, color=GREY, fill_opacity=0.8),
                    Ellipse(width=3, height=1.2, color=GREY_D, fill_opacity=0.7).shift(RIGHT*0.5),
                    Ellipse(width=3, height=1.2, color=GREY_D, fill_opacity=0.7).shift(LEFT*0.5)
                ).move_to(UP*2.5)
                # Acid Rain Drops (Yellow/Green lines)
                rain_drops = VGroup()
                for i in range(15):
                    x_pos = np.random.uniform(-3, 3)
                    y_pos = np.random.uniform(1.5, 2.5)
                    drop = Line(start=[x_pos, y_pos, 0], end=[x_pos, y_pos - 0.4, 0], color=YELLOW)
                    rain_drops.add(drop)
                # Caution Symbol
                triangle = Triangle(color=YELLOW, fill_opacity=0.2).scale(0.8)
                exclamation = Text("!", color=RED).scale(1.5).move_to(triangle.get_center())
                caution_sign = VGroup(triangle, exclamation).move_to(RIGHT*3 + UP*2)
                caution_text = Text("Acid Rain").scale(0.6).next_to(caution_sign, DOWN)
                caution_group = VGroup(caution_sign, caution_text)
                # 2. ANIMATION SEQUENCE
                # -----------------------------------------
                # Phase 1: The Map (3 Seconds)
                self.play(Create(india_outline), Write(india_label), run_time=1.5, rate_func=smooth)
                self.play(FadeIn(ap_region), Write(ap_label), run_time=1)
                self.play(Create(vizag_dot), Write(vizag_label), run_time=1)
                self.wait(0.5)
                # Phase 2: Zoom and Transition to Industry (3 Seconds)
                # We zoom in by scaling the map up and fading it out, replacing with factories
                self.play(
                    map_group.animate.scale(3).move_to(LEFT*6 + UP*2).set_opacity(0),
                    FadeIn(factories),
                    run_time=2,
                    rate_func=smooth
                )
                # Text for context
                industry_text = Text("Industrial Pollution").to_edge(UP)
                self.play(Write(industry_text), run_time=1)
                # Phase 3: Pollution Rising (3 Seconds)
                self.play(
                    Create(smoke_1), 
                    Create(smoke_2),
                    run_time=1
                )
                self.play(
                    ReplacementTransform(VGroup(smoke_1, smoke_2), cloud_mass),
                    run_time=2,
                    rate_func=linear
                )
                # Phase 4: Acid Rain & Caution (3.2 Seconds)
                # Animate rain falling
                self.play(FadeIn(rain_drops), run_time=0.5)
                self.play(
                    rain_drops.animate.shift(DOWN * 3.5),
                    FadeIn(caution_group),
                    run_time=2.5,
                    rate_func=linear
                )
                self.wait(0.2)
        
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
