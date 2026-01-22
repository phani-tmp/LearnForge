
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
                # --- SCENE SETUP ---
        # Timeline: ~20.42 seconds total
        # --- PART 1: MIXING THE PASTE (0s - 6s) ---
        # Create Bowl
        bowl_arc = Arc(radius=1.2, start_angle=PI, angle=PI, color=WHITE, stroke_width=4)
        bowl_top = Line(bowl_arc.get_left(), bowl_arc.get_right(), color=WHITE, stroke_width=4)
        bowl = VGroup(bowl_arc, bowl_top).set_fill(GREY_E, opacity=0.5).shift(DOWN * 1.5)
        # Create Turmeric Powder (Random dots)
        powder_particles = VGroup(*[
            Dot(radius=0.05, color=GOLD_E)
            .move_to(bowl.get_center() + np.array([np.random.uniform(-0.8, 0.8), np.random.uniform(-0.5, 0), 0]))
            for _ in range(40)
        ])
        # Create Water Drops
        water_label = MathTex(r"H_2O", color=BLUE).scale(0.8).next_to(bowl, UP, buff=2)
        water_drops = VGroup(*[
            Circle(radius=0.1, color=BLUE, fill_opacity=0.8).move_to(water_label.get_bottom())
            for _ in range(3)
        ])
        # Animation: Appear Bowl & Powder
        self.play(
            Create(bowl),
            FadeIn(powder_particles, shift=DOWN),
            run_time=1.5,
            rate_func=smooth
        )
        # Animation: Add Water
        self.play(Write(water_label), run_time=0.5)
        for i, drop in enumerate(water_drops):
            self.play(
                drop.animate(rate_func=linear).move_to(bowl.get_center() + np.array([0, -0.2, 0])),
                run_time=0.5
            )
            self.remove(drop) # Absorb into mixture
        self.play(FadeOut(water_label), run_time=0.5)
        # Animation: Mixing to Paste
        # Transform particles into a solid yellow blob
        paste_blob = Ellipse(width=2.2, height=1.0, color=YELLOW, fill_opacity=0.9).move_to(bowl.get_center() + DOWN*0.2)
        # Stirring Stick
        stick = Line(UP, DOWN, color=GREY_B, stroke_width=6).move_to(bowl.get_top())
        self.play(FadeIn(stick), run_time=0.5)
        self.play(
            Rotate(stick, angle=PI/4, about_point=stick.get_top(), rate_func=smooth),
            ReplacementTransform(powder_particles, paste_blob),
            run_time=1.5
        )
        self.play(FadeOut(stick), FadeOut(bowl), FadeOut(paste_blob), run_time=1)
        # --- PART 2: SPREADING ON PAPER (6s - 14s) ---
        # Create Paper
        paper = Rectangle(width=4, height=5, color=GREY_A, fill_color=WHITE, fill_opacity=1)
        paper.move_to(ORIGIN)
        self.play(DrawBorderThenFill(paper), run_time=1.5)
        # Create Brush
        brush_handle = Rectangle(width=0.4, height=1.5, color="#8B4513", fill_opacity=1).set_fill(color="#8B4513")
        brush_bristles = Rectangle(width=0.6, height=0.4, color=YELLOW_E, fill_opacity=1).next_to(brush_handle, DOWN, buff=0)
        brush = VGroup(brush_handle, brush_bristles).rotate(PI/4).move_to(paper.get_corner(UL))
        # Create Turmeric Layer (Initially invisible, revealed by strokes)
        turmeric_layer = Rectangle(width=4, height=5, color=YELLOW, fill_color=YELLOW, fill_opacity=0.8).move_to(paper)
        # Generate Brush Strokes (Lines)
        strokes = VGroup()
        num_strokes = 8
        start_y = paper.get_top()[1] - 0.3
        end_y = paper.get_bottom()[1] + 0.3
        y_positions = np.linspace(start_y, end_y, num_strokes)
        self.play(FadeIn(brush), run_time=0.5)
        # Animate painting
        for i, y in enumerate(y_positions):
            # Direction alternates
            if i % 2 == 0:
                start = np.array([paper.get_left()[0] + 0.2, y, 0])
                end = np.array([paper.get_right()[0] - 0.2, y, 0])
            else:
                start = np.array([paper.get_right()[0] - 0.2, y, 0])
                end = np.array([paper.get_left()[0] + 0.2, y, 0])
            stroke = Line(start, end, stroke_width=40, color=YELLOW).set_opacity(0.8)
            strokes.add(stroke)
            # Move brush and create stroke
            self.play(
                brush.animate.move_to(end + UP*0.5 + RIGHT*0.5), # Offset for visual handle
                Create(stroke),
                run_time=0.5,
                rate_func=linear
            )
        self.play(FadeOut(brush), run_time=0.5)
        # Consolidate strokes into one solid sheet for the next step
        final_yellow_paper = Rectangle(width=4, height=5, color=YELLOW_D, fill_color=YELLOW, fill_opacity=0.9)
        self.play(ReplacementTransform(VGroup(paper, strokes), final_yellow_paper), run_time=1)
        # --- PART 3: DRYING (14s - 17s) ---
        # Sun
        sun = VGroup(
            Circle(radius=0.6, color=YELLOW, fill_opacity=1),
            *[
                Line(ORIGIN, UP * 0.3, color=YELLOW).shift(UP * 0.7).rotate(angle, about_point=ORIGIN)
                for angle in np.linspace(0, TAU, 12, endpoint=False)
            ]
        ).move_to(UR * 3)
        self.play(FadeIn(sun, shift=DOWN), run_time=1)
        # Drying Effect (Pulse color)
        self.play(
            final_yellow_paper.animate.set_fill(color=GOLD), # Darkens as it dries
            Wiggle(sun, scale_value=1.1, rotation_angle=0.05 * TAU),
            run_time=2,
            rate_func=smooth
        )
        # --- PART 4: TEXT OVERLAY (17s - 20.42s) ---
        # Text: "Making Turmeric Paper" in Telugu
        # Note: Standard Manim uses Pango for Text. Ensure system supports Telugu or fallback font.
        label_telugu = Text("పసుపు కాగితం తయారీ", font_size=48, color=WHITE).next_to(final_yellow_paper, DOWN)
        label_english = Text("(Making Turmeric Paper)", font_size=24, color=GREY_B).next_to(label_telugu, DOWN)
        label_group = VGroup(label_telugu, label_english)
        self.play(Write(label_group), run_time=2)
        # Final hold to match 20.42s
        self.wait(1.42)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 20.42
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
