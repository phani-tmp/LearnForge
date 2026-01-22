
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
                The error log indicates that the rendering service attempted to use Docker because it detected **LaTeX** (MathTex) in the scene, but the Docker daemon was not running or accessible.
        To fix this **without** needing to fix the local Docker installation, we replace the MathTex object with a standard Text object. This removes the LaTeX dependency, allowing Manim to render using the local Python environment (Pango) instead of requiring a Docker container.
        Here is the corrected inner code:
                # --- SCENE SETUP: The Magic Lemon ---
                # 1. Create the Lemon (Geometric Abstraction)
                lemon_body = Ellipse(width=3.0, height=2.2, color=YELLOW, fill_opacity=1.0, stroke_color=GOLD, stroke_width=4)
                lemon_highlight = Arc(radius=1.0, start_angle=135*DEGREES, angle=45*DEGREES, color=WHITE, stroke_opacity=0.3)
                lemon_highlight.move_to(lemon_body.get_center()).shift(UP*0.4 + LEFT*0.4)
                lemon = VGroup(lemon_body, lemon_highlight)
                # 2. Create the Knife
                knife_handle = Rectangle(width=0.4, height=1.2, color=BLACK, fill_opacity=1.0, stroke_color=GREY)
                knife_blade = Polygon(
                    [-0.2, 0, 0], [0.2, 0, 0], [0, -1.8, 0], 
                    color=GREY, fill_opacity=0.8, stroke_color=WHITE, stroke_width=1
                )
                knife_blade.next_to(knife_handle, DOWN, buff=0)
                knife = VGroup(knife_handle, knife_blade)
                knife.move_to(UP * 3.5)
                # 3. Create "Blood" Drops
                drops = VGroup()
                for i in range(4):
                    drop = Circle(radius=0.12 - (i*0.02), color=RED, fill_opacity=0.9, stroke_width=0)
                    drop.move_to(lemon_body.get_center() + DOWN * (0.8 + i*0.5))
                    drops.add(drop)
                # 4. Create Shocked Faces
                def create_shocked_face():
                    head = Circle(radius=0.7, color=WHITE, stroke_width=2)
                    eye_l = Dot(point=head.get_center() + UL*0.25, color=WHITE)
                    eye_r = Dot(point=head.get_center() + UR*0.25, color=WHITE)
                    mouth = Ellipse(width=0.2, height=0.4, color=WHITE, stroke_width=2).move_to(head.get_center() + DOWN*0.25)
                    return VGroup(head, eye_l, eye_r, mouth)
                face_left = create_shocked_face().to_corner(DL).shift(UP*0.5 + RIGHT*1)
                face_right = create_shocked_face().to_corner(DR).shift(UP*0.5 + LEFT*1)
                # 5. Text Overlay
                main_text = Text("Lemon Magic Trick?", font_size=48, color=YELLOW).to_edge(UP, buff=1.0)
                sub_text = Text("(Science Experiment)", font_size=32, color=GREY_B).next_to(main_text, DOWN)
                # CHANGED: Use Text instead of MathTex to avoid Docker/LaTeX dependency failure
                science_label = Text("Science != Magic", font_size=48, color=BLUE).move_to(DOWN*2.5)
                # --- ANIMATION SEQUENCE ---
                # 1. Introduce the Lemon
                self.play(
                    FadeIn(lemon, scale=0.8),
                    run_time=1.5,
                    rate_func=rate_functions.smooth
                )
                # 2. Knife appears and slices
                self.play(
                    FadeIn(knife, shift=DOWN),
                    run_time=0.8
                )
                self.play(
                    knife.animate.shift(DOWN * 2.8),
                    run_time=1.0,
                    rate_func=rate_functions.linear
                )
                # 3. The "Bleeding" Effect
                lemon_red_overlay = lemon_body.copy().set_color(RED).set_opacity(0.4)
                self.play(
                    FadeIn(lemon_red_overlay),
                    LaggedStart(
                        *[FadeIn(d, shift=DOWN*0.5) for d in drops],
                        lag_ratio=0.3
                    ),
                    run_time=2.5,
                    rate_func=rate_functions.smooth
                )
                # 4. Shocked Reaction
                self.play(
                    FadeIn(face_left, shift=RIGHT),
                    FadeIn(face_right, shift=LEFT),
                    run_time=1.5,
                    rate_func=rate_functions.smooth
                )
                # 5. Text Reveal
                self.play(
                    Write(main_text),
                    FadeIn(sub_text),
                    run_time=2.0
                )
                # 6. Conclusion
                self.play(
                    Write(science_label),
                    run_time=1.0
                )
                self.wait(1.0)
        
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
