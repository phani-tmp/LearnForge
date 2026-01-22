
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Scene 1: The AI Architect: From Quant Analyst to Founder - Part 3
        # 1. EXPLOSION: FOUNDER
        # We start with the text appearing explosively to signify the new title.
        founder_txt = Text("FOUNDER", font_size=96, weight="BOLD", color=YELLOW)
        self.play(FadeIn(founder_txt, scale=0.2), run_time=0.8)
        self.play(founder_txt.animate.scale(1.1).set_color(GOLD), run_time=0.4)
        self.wait(0.5)
        # 2. UI MOCKUP & LOGO
        # Transition to the CareerBuildAI platform visualization.
        logo = Text("CareerBuildAI", font_size=40, color=BLUE).to_edge(UP)
        # Create the UI Container
        ui_bg = RoundedRectangle(width=9, height=5, corner_radius=0.2, color=GREY_C, stroke_width=2)
        ui_bg.set_fill(BLACK, opacity=0.8)
        # Resume Icon (Left side of UI)
        resume_page = Rectangle(width=1.2, height=1.6, color=WHITE, stroke_width=2)
        resume_lines = VGroup(*[
            Line(start=LEFT*0.4, end=RIGHT*0.4, color=GREY_A, stroke_width=2).shift(UP*(0.5 - i*0.25))
            for i in range(4)
        ])
        resume_icon = VGroup(resume_page, resume_lines).move_to(ui_bg.get_left() + RIGHT*1.5)
        resume_label = Text("Resume", font_size=16, color=WHITE).next_to(resume_icon, DOWN, buff=0.1)
        # Learning Path Nodes (Right side of UI)
        path_nodes = VGroup()
        # Define positions for the path nodes relative to the resume
        path_points = [
            resume_icon.get_right() + RIGHT*1.5 + UP*0.8,
            resume_icon.get_right() + RIGHT*3.0 + DOWN*0.5,
            resume_icon.get_right() + RIGHT*4.5 + UP*0.5
        ]
        for p in path_points:
            node = Circle(radius=0.15, color=GREEN, fill_opacity=1).move_to(p)
            path_nodes.add(node)
        # Connecting Lines for the Path
        path_lines = VGroup()
        prev_point = resume_icon.get_right()
        for node in path_nodes:
            # Connect previous point to current node
            line = Line(prev_point, node.get_center(), color=TEAL, stroke_width=3)
            path_lines.add(line)
            prev_point = node.get_center()
        path_label = Text("Personalized Learning Path", font_size=24, color=TEAL).next_to(path_nodes, UP, buff=0.5)
        # Group UI elements for animation
        ui_group = VGroup(ui_bg, resume_icon, resume_label)
        # ANIMATION: Transform Founder text to Logo and reveal UI
        self.play(
            ReplacementTransform(founder_txt, logo),
            FadeIn(ui_group, shift=UP),
            run_time=1.5
        )
        # ANIMATION: Build the intelligent path (Lines then Nodes)
        self.play(
            LaggedStart(
                *[Create(line) for line in path_lines],
                lag_ratio=0.3
            ),
            LaggedStart(
                *[FadeIn(node, scale=0.5) for node in path_nodes],
                lag_ratio=0.3
            ),
            run_time=2.0
        )
        self.play(Write(path_label), run_time=1.0)
        # 3. TERP STARTUP ACCELERATOR BADGE
        # Create a gold badge style graphic
        badge_body = Circle(radius=1.2, color=YELLOW, fill_opacity=0.9)
        badge_border = Circle(radius=1.3, color=ORANGE, stroke_width=4)
        badge_txt = Text("Terp\nAccelerator", font_size=28, color=BLACK, weight="BOLD", line_spacing=1.2)
        badge = VGroup(badge_border, badge_body, badge_txt).to_corner(DR).shift(LEFT*0.5 + UP*0.5)
        # Pop the badge in
        self.play(
            FadeIn(badge, scale=0.1), 
            run_time=1.0
        )
        # Flash effect to emphasize achievement
        self.play(
            badge_body.animate.set_color(GOLD),
            run_time=0.5
        )
        self.wait(1.0)
        # 4. FINAL SHOT: LINKEDIN PROFILE
        # Group current scene objects to fade them out
        scene_objects = VGroup(logo, ui_group, path_lines, path_nodes, path_label, badge)
        # Create Profile Graphic
        profile_circle = Circle(radius=1.5, color=WHITE, stroke_width=4)
        profile_fill = Circle(radius=1.45, color=GREY_E, fill_opacity=1)
        profile_name = Text("Phanindra", font_size=24, color=WHITE).move_to(profile_circle)
        profile_pic = VGroup(profile_circle, profile_fill, profile_name).move_to(ORIGIN)
        architect_label = Text("AI Architect", font_size=48, color=BLUE, weight="BOLD").next_to(profile_pic, DOWN, buff=0.5)
        final_group = VGroup(profile_pic, architect_label)
        # Transition to final shot
        self.play(
            FadeOut(scene_objects, shift=DOWN),
            FadeIn(final_group, shift=UP),
            run_time=2.0
        )
        # Hold final frame
        self.wait(2.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.196
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
