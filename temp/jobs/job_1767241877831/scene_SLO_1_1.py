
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
                Here is the Manim Python code for **Scene 1: Acids, Bases & The Magic Lemon Trick**.
                # --- SCENE SETUP: The Magic Lemon ---
                # 1. Create the Lemon (Geometric Abstraction)
                # Using an Ellipse for the body and a small arc for highlight
                lemon_body = Ellipse(width=3.0, height=2.2, color=YELLOW, fill_opacity=1.0, stroke_color=GOLD, stroke_width=4)
                lemon_highlight = Arc(radius=1.0, start_angle=135*DEGREES, angle=45*DEGREES, color=WHITE, stroke_opacity=0.3)
                lemon_highlight.move_to(lemon_body.get_center()).shift(UP*0.4 + LEFT*0.4)
                # Group lemon parts
                lemon = VGroup(lemon_body, lemon_highlight)
                # 2. Create the Knife
                # Geometric construction: Handle (Rectangle) + Blade (Triangle/Polygon)
                knife_handle = Rectangle(width=0.4, height=1.2, color=BLACK, fill_opacity=1.0, stroke_color=GREY)
                knife_blade = Polygon(
                    [-0.2, 0, 0], [0.2, 0, 0], [0, -1.8, 0], # Triangle pointing down
                    color=GREY, fill_opacity=0.8, stroke_color=WHITE, stroke_width=1
                )
                # Position blade below handle
                knife_blade.next_to(knife_handle, DOWN, buff=0)
                # Group and position knife above the scene initially
                knife = VGroup(knife_handle, knife_blade)
                knife.move_to(UP * 3.5) # Start off-screen/high up
                # 3. Create "Blood" Drops (The Magic Trick)
                # A collection of red circles to simulate dripping liquid
                drops = VGroup()
                for i in range(4):
                    drop = Circle(radius=0.12 - (i*0.02), color=RED, fill_opacity=0.9, stroke_width=0)
                    # Position them vertically below the lemon center
                    drop.move_to(lemon_body.get_center() + DOWN * (0.8 + i*0.5))
                    drops.add(drop)
                # 4. Create Shocked Faces (Students)
                # Function to generate a simple geometric face
                def create_shocked_face():
                    head = Circle(radius=0.7, color=WHITE, stroke_width=2)
                    eye_l = Dot(point=head.get_center() + UL*0.25, color=WHITE)
                    eye_r = Dot(point=head.get_center() + UR*0.25, color=WHITE)
                    # Ellipse mouth for "O" shape shock
                    mouth = Ellipse(width=0.2, height=0.4, color=WHITE, stroke_width=2).move_to(head.get_center() + DOWN*0.25)
                    return VGroup(head, eye_l, eye_r, mouth)
                face_left = create_shocked_face().to_corner(DL).shift(UP*0.5 + RIGHT*1)
                face_right = create_shocked_face().to_corner(DR).shift(UP*0.5 + LEFT*1)
                faces = VGroup(face_left, face_right)
                # 5. Text Overlay (Telugu + English)
                # Note: Ensure a font supporting Telugu is available, otherwise this may render boxes.
                # We use standard Text class for multi-language support.
                telugu_text = Text("నిమ్మకాయ మ్యాజిక్?", font_size=48, color=YELLOW).to_edge(UP, buff=1.0)
                english_text = Text("(Lemon Magic?)", font_size=32, color=GREY_B).next_to(telugu_text, DOWN)
                # Science Label using MathTex as required
                science_label = MathTex(r"\text{Science} \neq \text{Magic}", color=BLUE).move_to(DOWN*2.5)
                # --- ANIMATION SEQUENCE (Total ~11.3s) ---
                # 1. Introduce the Lemon (1.5s)
                self.play(
                    FadeIn(lemon, scale=0.8),
                    run_time=1.5,
                    rate_func=smooth
                )
                # 2. Knife appears and slices (1.8s)
                self.play(
                    FadeIn(knife, shift=DOWN),
                    run_time=0.8
                )
                # Slice down action
                self.play(
                    knife.animate.shift(DOWN * 2.8),
                    run_time=1.0,
                    rate_func=linear # Linear makes the cut look mechanical and sharp
                )
                # 3. The "Bleeding" Effect (2.5s)
                # Turn the inside of the lemon slightly red to imply the reaction
                lemon_red_overlay = lemon_body.copy().set_color(RED).set_opacity(0.4)
                self.play(
                    FadeIn(lemon_red_overlay),
                    # Animate drops falling with a lag
                    LaggedStart(
                        *[FadeIn(d, shift=DOWN*0.5) for d in drops],
                        lag_ratio=0.3
                    ),
                    run_time=2.5,
                    rate_func=smooth
                )
                # 4. Shocked Reaction (1.5s)
                self.play(
                    FadeIn(face_left, shift=RIGHT),
                    FadeIn(face_right, shift=LEFT),
                    run_time=1.5,
                    rate_func=smooth
                )
                # 5. Text Reveal (2.0s)
                self.play(
                    Write(telugu_text),
                    FadeIn(english_text),
                    run_time=2.0
                )
                # 6. Conclusion/Transition (2.0s)
                # Show that it is Science, not Magic
                self.play(
                    Write(science_label),
                    run_time=1.0
                )
                self.wait(1.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.324
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
