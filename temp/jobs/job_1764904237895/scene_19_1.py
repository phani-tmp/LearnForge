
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # --- ASSETS SETUP ---
        # 1. Central Server Icon (DiabCompSepsAI)
        server_rect = RoundedRectangle(height=2.2, width=1.6, corner_radius=0.1, color=BLUE_E, fill_opacity=1)
        server_border = RoundedRectangle(height=2.2, width=1.6, corner_radius=0.1, color=BLUE_B, stroke_width=4)
        # Server details (lights and grill)
        lights = VGroup(*[
            Circle(radius=0.06, color=RED if i == 0 else GREEN, fill_opacity=1) 
            for i in range(3)
        ]).arrange(RIGHT, buff=0.15).shift(UP * 0.7)
        grill_lines = VGroup(*[
            Line(start=LEFT*0.5, end=RIGHT*0.5, color=BLUE_A, stroke_width=2) 
            for _ in range(6)
        ]).arrange(DOWN, buff=0.15).shift(DOWN * 0.2)
        server_icon = VGroup(server_rect, server_border, lights, grill_lines).move_to(ORIGIN)
        server_label = Text("DiabCompSepsAI", font_size=24, color=BLUE_A).next_to(server_icon, UP)
        server_group = VGroup(server_icon, server_label)
        # 2. External Site Icons
        def create_hospital_icon(label_text):
            # Building body
            body = Rectangle(height=1.2, width=1.2, color=GREY, fill_opacity=0.5)
            # Roof
            roof = Triangle(color=GREY, fill_opacity=0.5).match_width(body).stretch_to_fit_height(0.5)
            roof.next_to(body, UP, buff=0)
            # Medical Cross
            cross_v = Rectangle(height=0.6, width=0.15, color=WHITE, fill_opacity=0.9)
            cross_h = Rectangle(height=0.15, width=0.6, color=WHITE, fill_opacity=0.9)
            cross = VGroup(cross_v, cross_h).move_to(body.get_center())
            # Label
            lbl = Text(label_text, font_size=20, color=WHITE).next_to(body, DOWN)
            return VGroup(body, roof, cross, lbl)
        site_a = create_hospital_icon("External Site A").move_to(LEFT * 4.5 + UP * 1)
        site_b = create_hospital_icon("External Site B").move_to(RIGHT * 4.5 + UP * 1)
        site_c = create_hospital_icon("External Site C").move_to(DOWN * 2.5)
        sites_group = VGroup(site_a, site_b, site_c)
        # 3. Arrows connecting Server to Sites
        arrow_a = Arrow(start=server_icon.get_left(), end=site_a.get_right(), color=YELLOW, buff=0.2, stroke_width=3)
        arrow_b = Arrow(start=server_icon.get_right(), end=site_b.get_left(), color=YELLOW, buff=0.2, stroke_width=3)
        arrow_c = Arrow(start=server_icon.get_bottom(), end=site_c.get_top(), color=YELLOW, buff=0.2, stroke_width=3)
        arrows_group = VGroup(arrow_a, arrow_b, arrow_c)
        # 4. Shield Icon (Robustness)
        shield_circle = Circle(radius=1.4, color=GREEN, stroke_width=8)
        # Checkmark construction
        check_p1 = shield_circle.get_center() + LEFT * 0.5 + UP * 0.1
        check_p2 = shield_circle.get_center() + DOWN * 0.5
        check_p3 = shield_circle.get_center() + RIGHT * 0.6 + UP * 0.7
        checkmark = VGroup(
            Line(check_p1, check_p2, color=GREEN, stroke_width=10),
            Line(check_p2, check_p3, color=GREEN, stroke_width=10)
        )
        shield_label = Text("VALIDATED", font_size=32, color=GREEN, weight=BOLD).next_to(shield_circle, DOWN)
        shield_group = VGroup(shield_circle, checkmark, shield_label).move_to(server_icon.get_center())
        # Title
        title = Text("Future Directions: External Validation", font_size=36, color=TEAL).to_edge(UP)
        # --- ANIMATIONS ---
        # 0s - 4s: Intro Server and Title
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(server_group, shift=UP), run_time=1.5)
        self.wait(1)
        # 4s - 8s: Arrows branching out to External Sites
        self.play(
            GrowArrow(arrow_a),
            GrowArrow(arrow_b),
            GrowArrow(arrow_c),
            run_time=1.5
        )
        self.play(
            FadeIn(site_a, shift=LEFT),
            FadeIn(site_b, shift=RIGHT),
            FadeIn(site_c, shift=DOWN),
            run_time=1.5
        )
        # 8s - 12s: Data Flow (Validation Process)
        # Create small dots traveling from server to sites
        dot_a = Dot(color=BLUE_A).move_to(arrow_a.get_start())
        dot_b = Dot(color=BLUE_A).move_to(arrow_b.get_start())
        dot_c = Dot(color=BLUE_A).move_to(arrow_c.get_start())
        self.play(
            MoveAlongPath(dot_a, Line(arrow_a.get_start(), arrow_a.get_end())),
            MoveAlongPath(dot_b, Line(arrow_b.get_start(), arrow_b.get_end())),
            MoveAlongPath(dot_c, Line(arrow_c.get_start(), arrow_c.get_end())),
            run_time=2,
            rate_func=linear
        )
        # Flash sites to indicate processing
        self.play(
            site_a[0].animate.set_color(GREEN_E),
            site_b[0].animate.set_color(GREEN_E),
            site_c[0].animate.set_color(GREEN_E),
            FadeOut(dot_a), FadeOut(dot_b), FadeOut(dot_c),
            run_time=1
        )
        # 12s - 16.7s: Shield appears over model (Robustness)
        # Fade out arrows slightly to focus on center
        self.play(
            arrows_group.animate.set_opacity(0.3),
            Create(shield_circle),
            run_time=1.5
        )
        self.play(Create(checkmark), Write(shield_label), run_time=1.5)
        # Final hold to sync with narration end
        self.wait(1.7)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.7
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
