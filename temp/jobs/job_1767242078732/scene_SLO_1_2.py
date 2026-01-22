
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
                # ---------------------------------------------------------
        # SETUP & INTRO (Archimedes Representation)
        # ---------------------------------------------------------
        # Title Text
        title = MathTex(r"\text{Archimedes of Syracuse}", font_size=48).to_edge(UP)
        subtitle = MathTex(r"\text{The Method of Exhaustion}", font_size=36, color=YELLOW).next_to(title, DOWN)
        # Geometric Representation of a Bust/Statue on a Plinth
        # Using simple geometry to avoid external asset dependencies
        plinth_base = Rectangle(width=1.2, height=0.15, color=GREY_B, fill_opacity=1)
        plinth_col = Rectangle(width=0.8, height=2.0, color=GREY_B, fill_opacity=1).next_to(plinth_base, UP, buff=0)
        plinth_top = Rectangle(width=1.2, height=0.15, color=GREY_B, fill_opacity=1).next_to(plinth_col, UP, buff=0)
        head = Circle(radius=0.6, color=WHITE, fill_opacity=0.2, stroke_width=4).next_to(plinth_top, UP, buff=0.1)
        shoulders = Arc(radius=0.8, start_angle=PI, angle=-PI, color=WHITE, stroke_width=4).next_to(head, DOWN, buff=-0.3)
        # Group the bust components
        bust_group = VGroup(plinth_base, plinth_col, plinth_top, head, shoulders).move_to(ORIGIN).shift(DOWN*0.5)
        # Animation 1: Intro (approx 3s)
        self.play(Write(title), run_time=1.5, rate_func=smooth)
        self.play(
            FadeIn(bust_group, shift=UP), 
            FadeIn(subtitle), 
            run_time=1.5, 
            rate_func=smooth
        )
        self.wait(0.5)
        # ---------------------------------------------------------
        # TRANSITION TO GEOMETRY
        # ---------------------------------------------------------
        # Move title, fade out bust
        self.play(
            FadeOut(bust_group),
            FadeOut(subtitle),
            title.animate.scale(0.7).to_corner(UL),
            run_time=1.5,
            rate_func=smooth
        )
        # ---------------------------------------------------------
        # THE CIRCLE AND SQUARES
        # ---------------------------------------------------------
        # Define Radius
        R = 2.2
        # 1. The Circle
        main_circle = Circle(radius=R, color=BLUE, stroke_width=4)
        # 2. Inner Square (Inscribed)
        # Side length for inscribed square = R * sqrt(2)
        inner_side = R * np.sqrt(2)
        inner_square = Square(side_length=inner_side, color=GREEN, stroke_width=4)
        # Rotate 0 degrees (default square is axis aligned, which fits inscribed if corners are at 45 deg)
        # Actually, default Square has flat sides UP/DOWN/LEFT/RIGHT.
        # To inscribe in a circle, the distance from center to corner must be R.
        # For a square of side S, dist to corner is S/sqrt(2).
        # S = R*sqrt(2) -> dist = R. This works for axis-aligned square.
        # 3. Outer Square (Circumscribed)
        # Side length = 2 * R
        outer_side = 2 * R
        outer_square = Square(side_length=outer_side, color=RED, stroke_width=4)
        # Animate Circle
        self.play(Create(main_circle), run_time=1.5, rate_func=smooth)
        # Animate Inner Square
        self.play(Create(inner_square), run_time=1.5, rate_func=smooth)
        # Animate Outer Square
        self.play(Create(outer_square), run_time=1.5, rate_func=smooth)
        # ---------------------------------------------------------
        # HIGHLIGHTING THE METHOD
        # ---------------------------------------------------------
        # Create filled versions for highlighting areas
        # Inner Area (Green)
        inner_fill = inner_square.copy().set_fill(GREEN, opacity=0.4).set_stroke(width=0)
        # Outer Area (Red) - will be placed behind circle
        outer_fill = outer_square.copy().set_fill(RED, opacity=0.3).set_stroke(width=0)
        # Circle Mask (Black fill) - to cover the Red inside the circle
        circle_mask = main_circle.copy().set_fill(BLACK, opacity=1).set_stroke(width=0)
        # Text Equations
        eq_group = VGroup(
            MathTex(r"A_{in} < A_{circle}", color=GREEN),
            MathTex(r"A_{circle} < A_{out}", color=RED)
        ).arrange(DOWN, aligned_edge=LEFT).to_corner(DL).shift(RIGHT*0.5)
        # Animation Sequence for Highlighting
        # 1. Show Inner Area (Green)
        self.play(
            FadeIn(inner_fill),
            Write(eq_group[0]),
            run_time=1.5,
            rate_func=smooth
        )
        # 2. Show Outer Area (Red) restricted to outside circle
        # We do this by adding Red Square, then Circle Mask, then Inner Green on top
        # Z-Index management
        outer_fill.set_z_index(-2)
        circle_mask.set_z_index(-1)
        inner_fill.set_z_index(0)
        main_circle.set_z_index(1)
        inner_square.set_z_index(2)
        outer_square.set_z_index(2)
        self.add(outer_fill) # Add behind scene
        self.add(circle_mask) # Add behind scene but above outer_fill
        # Animate the opacity appearing to simulate "filling"
        # We use a value tracker or just fade in the mobjects. 
        # Since we added them, they appear. Let's use FadeIn on them properly.
        self.remove(outer_fill, circle_mask) # Remove to animate properly
        self.play(
            FadeIn(outer_fill),
            FadeIn(circle_mask),
            Write(eq_group[1]),
            run_time=2.0,
            rate_func=smooth
        )
        # Visual Result:
        # Green Square in center.
        # Black ring (gap) between Green and Blue Circle.
        # Red corners (gap) between Blue Circle and Red Square.
        # This perfectly illustrates the bounds.
        # Hold for narration
        self.wait(2.368)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.868
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
