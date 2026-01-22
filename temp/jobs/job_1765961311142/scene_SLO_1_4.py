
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
        # Create the Dashboard UI Frame
        dashboard_frame = RoundedRectangle(corner_radius=0.2, width=12, height=7, color=BLUE_E, fill_opacity=0.9)
        header_bar = RoundedRectangle(corner_radius=0.2, width=12, height=1, color=BLUE_D, fill_opacity=1)
        header_bar.align_to(dashboard_frame, UP)
        ui_group = VGroup(dashboard_frame, header_bar)
        # UI Elements: Ingestion (YouTube style icon + Data)
        yt_box = RoundedRectangle(corner_radius=0.1, width=1.0, height=0.7, color=RED, fill_opacity=1)
        play_tri = Triangle(color=WHITE, fill_opacity=1).rotate(-90 * DEGREES).scale(0.15).move_to(yt_box)
        yt_icon = VGroup(yt_box, play_tri).move_to(DL * 2 + LEFT * 3)
        ingest_text = Text("Ingesting Transcripts", font_size=24, color=WHITE).next_to(yt_icon, UP)
        # Data Particles
        particles = VGroup(*[Square(side_length=0.15, color=YELLOW, fill_opacity=0.8) for _ in range(5)])
        particles.arrange(RIGHT, buff=0.2).next_to(yt_icon, RIGHT)
        # UI Elements: Quiz Generation
        quiz_paper = Rectangle(width=1.2, height=1.6, color=WHITE, fill_opacity=1)
        lines = VGroup(*[Line(start=LEFT*0.4, end=RIGHT*0.4, color=GREY) for _ in range(3)])
        lines.arrange(DOWN, buff=0.2).move_to(quiz_paper)
        q_mark = Text("?", color=BLUE, font_size=36).move_to(quiz_paper).shift(UP * 0.4)
        quiz_icon = VGroup(quiz_paper, lines, q_mark).move_to(ORIGIN)
        quiz_label = Text("Generating Quiz", font_size=24, color=WHITE).next_to(quiz_icon, UP)
        # UI Elements: User Mastery
        user_head = Circle(radius=0.25, color=WHITE)
        user_body = Arc(radius=0.4, start_angle=PI, angle=-PI, color=WHITE)
        user_base = VGroup(user_head, user_body).arrange(DOWN, buff=0)
        check_circle = Circle(radius=0.2, color=GREEN, fill_opacity=1).move_to(user_base.get_corner(DR))
        check_mark = Text("✓", color=WHITE, font_size=20).move_to(check_circle)
        mastery_icon = VGroup(user_base, check_circle, check_mark).move_to(DR * 2 + RIGHT * 3)
        mastery_text = Text("Mastery Tracked", font_size=24, color=GREEN).next_to(mastery_icon, UP)
        # Final Scene Elements
        bg_grid = NumberPlane(
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            background_line_style={"stroke_color": BLUE_E, "stroke_width": 1, "stroke_opacity": 0.3}
        )
        logo_hex = RegularPolygon(n=6, color=TEAL, fill_opacity=0.2).scale(1.5)
        logo_text_obj = Text("CareerBuildAI", font_size=48, weight="BOLD", color=WHITE)
        logo_group = VGroup(logo_hex, logo_text_obj).move_to(ORIGIN)
        slogan = Text("From Script to Scale", font_size=32, color=YELLOW).next_to(logo_group, DOWN, buff=0.5)
        # --- Animation Sequence ---
        # 1. Setup Dashboard (0s - 1.5s)
        self.play(
            FadeIn(ui_group),
            Create(yt_icon),
            Write(ingest_text),
            run_time=1.5
        )
        # 2. Data Ingestion Animation (1.5s - 3.5s)
        # Move particles from YT icon to center
        self.play(
            FadeIn(particles, shift=RIGHT),
            run_time=0.5
        )
        self.play(
            particles.animate.move_to(ORIGIN),
            run_time=1.5
        )
        # 3. Transform Data to Quiz (3.5s - 5.5s)
        self.play(
            ReplacementTransform(particles, quiz_icon),
            FadeIn(quiz_label, shift=UP),
            run_time=1.0
        )
        self.wait(0.5)
        # 4. User Mastery & Learning Path (5.5s - 7.5s)
        # Draw arrow from Quiz to User
        path_arrow = Arrow(start=quiz_icon.get_right(), end=mastery_icon.get_left(), color=YELLOW)
        self.play(
            Create(path_arrow),
            FadeIn(mastery_icon, shift=LEFT),
            Write(mastery_text),
            run_time=1.5
        )
        # 5. Transition to Final Logo (7.5s - 10s)
        # Clear UI, bring in high-tech background
        self.play(
            FadeOut(VGroup(ui_group, yt_icon, ingest_text, quiz_icon, quiz_label, path_arrow, mastery_icon, mastery_text)),
            FadeIn(bg_grid),
            run_time=1.0
        )
        self.play(
            DrawBorderThenFill(logo_hex),
            Write(logo_text_obj),
            run_time=1.5
        )
        # 6. Pulse and Slogan (10s - 12s)
        self.play(
            Write(slogan),
            logo_group.animate.scale(1.1),
            run_time=1.0
        )
        self.play(
            logo_group.animate.scale(1/1.1),
            run_time=1.0
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.996
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
