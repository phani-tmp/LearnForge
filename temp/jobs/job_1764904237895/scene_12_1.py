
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
        # Create patient silhouettes (Inner logic)
        # Red Patient (Complications)
        head_r = Circle(radius=0.5, color=RED_E, fill_opacity=0.6, stroke_color=RED)
        body_r = RoundedRectangle(corner_radius=0.2, height=1.5, width=1.0, color=RED_E, fill_opacity=0.6, stroke_color=RED)
        body_r.next_to(head_r, DOWN, buff=0.05)
        patient_red = VGroup(head_r, body_r).move_to(LEFT * 3.5)
        # Green Patient (Safe Recovery)
        head_g = Circle(radius=0.5, color=GREEN_E, fill_opacity=0.6, stroke_color=GREEN)
        body_g = RoundedRectangle(corner_radius=0.2, height=1.5, width=1.0, color=GREEN_E, fill_opacity=0.6, stroke_color=GREEN)
        body_g.next_to(head_g, DOWN, buff=0.05)
        patient_green = VGroup(head_g, body_g).move_to(RIGHT * 3.5)
        # Labels
        label_red = Text("Complications", font_size=32, color=RED).next_to(patient_red, DOWN, buff=0.5)
        label_green = Text("Safe Recovery", font_size=32, color=GREEN).next_to(patient_green, DOWN, buff=0.5)
        # Title
        title = Text("Distinguishing Classes", font_size=48, weight=BOLD).to_edge(UP, buff=1.0)
        title_underline = Line(start=title.get_left() + DOWN * 0.1, end=title.get_right() + DOWN * 0.1, color=YELLOW)
        title_group = VGroup(title, title_underline)
        # Magnifying Glass construction
        lens = Circle(radius=1.3, stroke_color=BLUE_C, stroke_width=8, fill_color=BLUE_E, fill_opacity=0.2)
        # Handle positioned at -45 degrees (DR direction roughly)
        handle_start = lens.get_center() + (RIGHT + DOWN) * (1.3 / 1.414) # Approx rim point
        handle_end = handle_start + (RIGHT + DOWN) * 1.5
        handle = Line(start=handle_start, end=handle_end, stroke_width=12, color=GREY_B)
        glass = VGroup(lens, handle).move_to(UP * 4) # Start off screen or high up
        # Glow effects for highlighting
        glow_red = VGroup(
            head_r.copy().set_stroke(color=RED, width=20, opacity=0.5).set_fill(opacity=0),
            body_r.copy().set_stroke(color=RED, width=20, opacity=0.5).set_fill(opacity=0)
        )
        glow_green = VGroup(
            head_g.copy().set_stroke(color=GREEN, width=20, opacity=0.5).set_fill(opacity=0),
            body_g.copy().set_stroke(color=GREEN, width=20, opacity=0.5).set_fill(opacity=0)
        )
        # Animation Sequence (Target ~16.77s)
        # 1. Setup Scene (3s)
        self.play(
            FadeIn(patient_red, shift=RIGHT),
            FadeIn(patient_green, shift=LEFT),
            run_time=1.5
        )
        self.play(
            Write(label_red),
            Write(label_green),
            Create(title_group),
            run_time=1.5
        )
        # 2. Introduce Magnifying Glass (1.5s)
        glass.move_to(patient_red.get_center() + UL * 2)
        self.play(FadeIn(glass, shift=DOWN), run_time=1.5)
        # 3. Scan Red Patient (3s)
        # Move glass over red patient
        self.play(glass.animate.move_to(patient_red.get_center()), run_time=1.5)
        # Highlight red
        self.play(
            FadeIn(glow_red),
            patient_red.animate.set_fill(opacity=1.0),
            glass.animate.scale(1.1),
            run_time=1.0
        )
        self.play(glass.animate.scale(1/1.1), run_time=0.5)
        # 4. Scan Green Patient (3s)
        # Move glass to green patient
        self.play(
            FadeOut(glow_red),
            patient_red.animate.set_fill(opacity=0.6),
            glass.animate.move_to(patient_green.get_center()),
            run_time=1.5
        )
        # Highlight green
        self.play(
            FadeIn(glow_green),
            patient_green.animate.set_fill(opacity=1.0),
            glass.animate.scale(1.1),
            run_time=1.0
        )
        self.play(glass.animate.scale(1/1.1), run_time=0.5)
        # 5. Review / Conclusion (Remaining time ~6.2s)
        # Move glass to center and fade out glow
        self.play(
            FadeOut(glow_green),
            patient_green.animate.set_fill(opacity=0.6),
            glass.animate.move_to(ORIGIN),
            run_time=1.5
        )
        # Show checkmarks/crosses to symbolize classification
        cross = Text("✕", color=RED, font_size=80).move_to(patient_red.get_center())
        check = Text("✓", color=GREEN, font_size=80).move_to(patient_green.get_center())
        self.play(
            FadeIn(cross, scale=0.5),
            FadeIn(check, scale=0.5),
            FadeOut(glass),
            run_time=1.5
        )
        # Hold for narration
        self.wait(3.272)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.772
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
