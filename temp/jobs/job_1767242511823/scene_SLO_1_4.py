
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
                # Scene 1: Ancient Origins: The Method of Exhaustion and Early Accumulation - Part 4
        # Initialize the shapes
        # The "complex polygon" representing the method of exhaustion (a 24-gon approximating a circle)
        radius = 2.5
        polygon = RegularPolygon(n=24, radius=radius, color=BLUE)
        polygon.set_fill(BLUE, opacity=0.5)
        polygon.move_to(ORIGIN)
        # The circle outline for context
        circle_outline = Circle(radius=radius, color=GREY_B)
        circle_outline.move_to(ORIGIN)
        # Group the initial state
        ancient_shape = VGroup(circle_outline, polygon)
        # Setup the "Ancient Greek geometric diagram" elements
        # These are radial lines representing the triangulation method used in exhaustion
        radial_lines = VGroup()
        vertices = polygon.get_vertices()
        for vertex in vertices:
            radial_lines.add(Line(ORIGIN, vertex, color=WHITE, stroke_width=1.5))
        # The modern integral symbol
        integral_symbol = MathTex(r"\int", color=YELLOW).scale(7)
        integral_text = MathTex(r"\int_{a}^{b} f(x) \, dx", color=YELLOW).scale(1.5)
        # We will transform into the full expression for clarity
        integral_group = VGroup(integral_symbol) # Placeholder if we want just the symbol, but text is better for "calculus"
        # Position the text
        integral_text.move_to(ORIGIN)
        # ANIMATION SEQUENCE (Total approx 11.276s)
        # 0.0s - 1.0s: Establish the scene (Assuming continuation, but ensuring presence)
        self.play(FadeIn(ancient_shape), run_time=1.0, rate_func=linear)
        # 1.0s - 3.0s: "The complex polygon fades slightly."
        # Narration: "Although they lacked modern algebraic notation..."
        self.play(
            ancient_shape.animate.set_opacity(0.2),
            run_time=2.0,
            rate_func=linear
        )
        # 3.0s - 5.0s: Draw the specific Greek diagram lines to visualize "accumulation"
        # Narration: "...this technique was an early mastery of accumulation and limits..."
        self.play(
            Create(radial_lines),
            run_time=2.0,
            rate_func=smooth
        )
        # 5.0s - 9.0s: Transition diagram to modern notation
        # Narration: "...laying the essential groundwork for integral calculus centuries later."
        # We transform the radial lines (the ancient method) into the Integral symbol (the modern method)
        self.play(
            ReplacementTransform(radial_lines, integral_text),
            run_time=4.0,
            rate_func=smooth
        )
        # 9.0s - 11.276s: Hold the final frame
        # The faded polygon remains in background showing the link between geometry and calculus
        self.wait(2.276)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.276
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
