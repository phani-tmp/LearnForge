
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
        # Scene 2: The Peek-a-Boo Surprise - Part 1
                # Duration: ~13s
                # 1. SETUP OBJECTS
                # -----------------
                # --- The Room ---
                floor = Line(start=LEFT * 7, end=RIGHT * 7, color=GREY).shift(DOWN * 2.5)
                # Chair (Geometric construction)
                chair_seat = Rectangle(width=1.2, height=0.1, color=BLUE_E, fill_opacity=1).shift(LEFT * 4 + DOWN * 1.5)
                chair_back = Rectangle(width=0.1, height=1.5, color=BLUE_E, fill_opacity=1).align_to(chair_seat, DL).shift(UP*0.7)
                chair_leg1 = Line(chair_seat.get_corner(DL), chair_seat.get_corner(DL) + DOWN, color=BLUE_E)
                chair_leg2 = Line(chair_seat.get_corner(DR), chair_seat.get_corner(DR) + DOWN, color=BLUE_E)
                chair = VGroup(chair_seat, chair_back, chair_leg1, chair_leg2)
                # Table
                # FIX: 'BROWN' is not defined in standard Manim colors sometimes. Using hex code.
                brown_color = "#8B4513"
                table_top = Rectangle(width=3.5, height=0.2, color=brown_color, fill_opacity=1, fill_color=brown_color).shift(DOWN * 0.5)
                table_leg_l = Rectangle(width=0.2, height=2.0, color=brown_color, fill_opacity=1).align_to(table_top.get_corner(DL), UL)
                table_leg_r = Rectangle(width=0.2, height=2.0, color=brown_color, fill_opacity=1).align_to(table_top.get_corner(DR), UR)
                table = VGroup(table_top, table_leg_l, table_leg_r)
                # Bookshelf
                shelf_frame = Rectangle(width=2, height=3.5, color=GREY_B).shift(RIGHT * 4 + UP * 0.5)
                shelf_lines = VGroup(*[
                    Line(shelf_frame.get_left() + UP * i, shelf_frame.get_right() + UP * i, color=GREY_B)
                    for i in [-1, 0, 1]
                ])
                bookshelf = VGroup(shelf_frame, shelf_lines)
                room_group = VGroup(floor, chair, table, bookshelf)
                # --- The Kid ---
                kid_head = Circle(radius=0.5, color=WHITE, fill_opacity=0).shift(LEFT * 6 + UP * 0.5)
                kid_body = Line(kid_head.get_bottom(), kid_head.get_bottom() + DOWN * 1.5, color=WHITE)
                kid_arms = VGroup(
                    Line(kid_body.get_center() + UP*0.5, kid_body.get_center() + UP*0.5 + RIGHT*0.5 + UP*0.5), # Arms up
                    Line(kid_body.get_center() + UP*0.5, kid_body.get_center() + UP*0.5 + LEFT*0.5 + UP*0.5)
                )
                hands_covering = VGroup(
                    Circle(radius=0.15, color=WHITE, fill_opacity=1).move_to(kid_head.get_center() + LEFT*0.15),
                    Circle(radius=0.15, color=WHITE, fill_opacity=1).move_to(kid_head.get_center() + RIGHT*0.15)
                ).set_opacity(0) # Initially invisible
                kid = VGroup(kid_head, kid_body, kid_arms, hands_covering)
                # --- The Ghost Kittens ---
                def create_ghost_kitten():
                    # Simple geometric cat
                    head = Circle(radius=0.35, color=TEAL, fill_opacity=0.3, stroke_width=2)
                    ears = VGroup(
                        Triangle(color=TEAL, fill_opacity=0.3).scale(0.3).rotate(PI).move_to(head.get_top() + LEFT*0.2 + DOWN*0.1),
                        Triangle(color=TEAL, fill_opacity=0.3).scale(0.3).rotate(PI).move_to(head.get_top() + RIGHT*0.2 + DOWN*0.1)
                    )
                    whiskers = VGroup(
                        Line(head.get_left(), head.get_left() + LEFT*0.2),
                        Line(head.get_right(), head.get_right() + RIGHT*0.2)
                    ).set_stroke(width=1, opacity=0.5)
                    return VGroup(head, ears, whiskers)
                kitten_chair = create_ghost_kitten().move_to(chair_seat.get_top() + UP*0.4)
                kitten_table = create_ghost_kitten().move_to(table_top.get_bottom() + DOWN*0.8) # Under table
                kitten_shelf = create_ghost_kitten().move_to(shelf_frame.get_top() + UP*0.4)
                kittens = VGroup(kitten_chair, kitten_table, kitten_shelf)
                # --- Superposition Particles ---
                # Create lines connecting the three positions to animate particles along them
                lines = VGroup(
                    Line(kitten_chair.get_center(), kitten_table.get_center()),
                    Line(kitten_table.get_center(), kitten_shelf.get_center()),
                    Line(kitten_shelf.get_center(), kitten_chair.get_center())
                ).set_opacity(0)
                # 2. ANIMATION SEQUENCE
                # ---------------------
                # A. Setup Room (0s - 3s)
                self.play(
                    Create(floor),
                    FadeIn(room_group, shift=UP),
                    FadeIn(kid, shift=RIGHT),
                    run_time=2.5
                )
                # B. Kid Covers Eyes (3s - 5s)
                # "When you cover your eyes..."
                hands_visible = hands_covering.copy().set_opacity(1)
                self.play(
                    Transform(hands_covering, hands_visible),
                    kid_arms.animate.become(VGroup(
                        Line(kid_body.get_center() + UP*0.5, kid_head.get_center()),
                        Line(kid_body.get_center() + UP*0.5, kid_head.get_center())
                    )),
                    run_time=1.5
                )
                # C. Kittens Appear Everywhere (5s - 9s)
                # "The kitten isn't just sitting in one spot..."
                # "It is actually hiding everywhere..."
                self.play(
                    FadeIn(kittens, scale=0.5),
                    run_time=2.0
                )
                # Pulse the kittens to show they are "ghostly"
                self.play(
                    kittens.animate.set_opacity(0.6),
                    run_time=1.0,
                    rate_func=there_and_back
                )
                # D. Quantum Connection / Particles (9s - 13s)
                # "...exact same time."
                # Create particles flowing between positions to represent the probability wave
                particles = VGroup(*[
                    Dot(radius=0.08, color=YELLOW).move_to(line.get_start()) 
                    for line in lines
                ])
                self.add(particles)
                # Animate particles moving along the triangular path between cats
                self.play(
                    MoveAlongPath(particles[0], lines[0]),
                    MoveAlongPath(particles[1], lines[1]),
                    MoveAlongPath(particles[2], lines[2]),
                    run_time=3.5,
                    rate_func=linear
                )
                # Optional: Add Text to satisfy critical requirement and educational context
                # (Subtly appearing at the top to label the superposition)
                # FIX: Use MathTex for LaTeX content
                eq_label = MathTex(r"|\psi\rangle = \alpha | \text{Chair} \rangle + \beta | \text{Table} \rangle + \gamma | \text{Shelf} \rangle")
                eq_label.scale(0.7).to_edge(UP).set_color(TEAL)
                self.play(Write(eq_label), run_time=1.5)
                self.wait(1)
        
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
