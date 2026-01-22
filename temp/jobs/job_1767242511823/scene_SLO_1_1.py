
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
                # Set background color to simulate parchment
        parchment = Rectangle(width=config.frame_width, height=config.frame_height)
        parchment.set_fill("#E6D2B5", opacity=1)  # Light tan/parchment color
        parchment.set_stroke(width=0)
        self.add(parchment)
        # Define the main geometric shapes
        # Radius 2.5 allows room for text above/below
        radius_val = 2.5
        main_circle = Circle(radius=radius_val, color=BLACK, stroke_width=6)
        # Inscribed square
        # Side length = radius * sqrt(2) * 2 / sqrt(2) ? No.
        # Diagonal of square = Diameter of circle = 2 * radius
        # Side length = Diameter / sqrt(2) = 2r / sqrt(2) = r * sqrt(2)
        side_len = radius_val * np.sqrt(2) * 2 / 2 * np.sqrt(2) # Wait, diagonal is 2r. s^2 + s^2 = (2r)^2 -> 2s^2 = 4r^2 -> s = r*sqrt(2) *sqrt(2)? No. s = r*sqrt(2).
        # Let's double check: r=1, dia=2. side=sqrt(2). 1.414. Correct. 
        # Manim Square side_length is the height/width. 
        sq_side = radius_val * np.sqrt(2) 
        inscribed_square = Square(side_length=sq_side, color=TEAL, stroke_width=4)
        inscribed_square.set_fill(TEAL, opacity=0.2)
        # Rotate square to sit flat (optional, but standard squares are flat. 
        # To touch the circle at points, a standard square fits if circle is centered.
        # However, the diagonal of a standard square is sqrt(2)*side.
        # If side = r*sqrt(2), diagonal = r*2. Correct.
        # No rotation needed for vertices to touch circle if circle is large enough? 
        # Actually, Square() is axis aligned. Circle() is round. 
        # The vertices of Square() are at (+-s/2, +-s/2). Distance is sqrt(s^2/4 + s^2/4) = s/sqrt(2) = r. 
        # Yes, it fits perfectly without rotation.
        # Define MathTex for the concept
        area_text = MathTex(r"A_{circle} \approx A_{polygon}?", color=BLACK)
        area_text.to_edge(UP, buff=1.0)
        # Arrows pointing to the gaps (the circular segments)
        # Gaps are located at UP, DOWN, LEFT, RIGHT relative to center
        gap_arrows = VGroup()
        for direction in [UP, DOWN, LEFT, RIGHT]:
            # Start inside the gap, point outwards to the curve
            start_point = direction * (radius_val * 0.8)
            end_point = direction * (radius_val * 0.95)
            # Actually simpler: Point from outside in towards the gap region
            arrow = Arrow(start=direction * 3.5, end=direction * 2.6, color=RED_E, stroke_width=4)
            gap_arrows.add(arrow)
        # Animation Sequence (Total approx 11.8s)
        # 1. Draw the Circle (The Curved Shape) - 3 seconds
        self.play(
            Create(main_circle, rate_func=smooth),
            run_time=3
        )
        # 2. Draw the Inscribed Square (The Straight Line Approximation) - 3 seconds
        self.play(
            Create(inscribed_square, rate_func=linear),
            FadeIn(inscribed_square.copy().set_fill(opacity=0), rate_func=smooth), # Flash effect
            run_time=3
        )
        # 3. Highlight the Gaps (The Error) - 3 seconds
        self.play(
            FadeIn(gap_arrows, shift=IN, rate_func=smooth),
            main_circle.animate.set_stroke(color=RED_E), # Highlight boundary color change
            run_time=1.5
        )
        self.wait(1.5)
        # 4. Present the Problem Text - 2.8 seconds
        self.play(
            Write(area_text, rate_func=smooth),
            FadeOut(gap_arrows),
            main_circle.animate.set_stroke(color=BLACK), # Return to black
            run_time=2.8
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.828
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
