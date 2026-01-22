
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
                # Scene 1: The Big Picture: Introduction to DeepSeek-V3 - Part 2
        # Narration: "To understand why V3 is special... it only activates 37 billion specific parameters."
        # 1. Setup the vast grid (The 671B Parameters)
        # Create a grid of small dots representing the neural network parameters
        rows = 18
        cols = 32
        dots = VGroup()
        for i in range(rows * cols):
            dot = Dot(radius=0.04, color=GREY_D)
            dots.add(dot)
        dots.arrange_in_grid(rows=rows, cols=cols, buff=0.2)
        dots.move_to(ORIGIN)
        # 2. Labels
        total_text = MathTex(r"\text{Total Parameters: } 671\text{B}")
        total_text.to_edge(UP)
        total_text.set_color(WHITE)
        active_text = MathTex(r"\text{Active Parameters: } 37\text{B}")
        active_text.next_to(total_text, DOWN)
        active_text.set_color(BLUE)
        # 3. Animation: Create the Grid
        # Narration: "Imagine a massive university with 671 billion professors."
        self.play(
            Create(dots, lag_ratio=0.005),
            run_time=5,
            rate_func=linear
        )
        self.play(Write(total_text), run_time=2)
        # 4. Animation: The "Normal Model" (Dense) visualization
        # Narration: "In a normal model, you'd have to ask every single professor..."
        # Flash all dots slightly reddish to imply high cost/heat
        self.play(
            dots.animate.set_color(MAROON_B),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        # Fade back to dormant state
        self.play(
            dots.animate.set_color(GREY_D),
            run_time=2,
            rate_func=smooth
        )
        # 5. Animation: The Signal (Query)
        # Narration: "In DeepSeek-V3, for every token..."
        signal = Dot(color=YELLOW, radius=0.1)
        signal.move_to(LEFT * 7)
        signal_trail = TracedPath(signal.get_center, stroke_color=YELLOW, stroke_width=2, dissipating_time=0.5)
        self.add(signal, signal_trail)
        self.play(
            signal.animate.move_to(ORIGIN),
            run_time=2,
            rate_func=smooth
        )
        # 6. Animation: MoE Activation (Sparse)
        # Narration: "...it only activates 37 billion specific parameters."
        # Select specific clusters to act as "Experts"
        experts = VGroup()
        # We pick 3 distinct cluster centers based on grid indices
        cluster_centers = [
            dots[int(rows * cols * 0.25)], # UP-leftish
            dots[int(rows * cols * 0.55)], # ORIGIN-rightish
            dots[int(rows * cols * 0.85)]  # DOWN-rightish
        ]
        # Find neighbors for these centers to create "clusters"
        for dot in dots:
            for ORIGIN in cluster_centers:
                if np.linalg.norm(dot.get_center() - ORIGIN.get_center()) < 1.2:
                    experts.add(dot)
        # Ensure experts are unique in the group
        experts = VGroup(*list(set(experts)))
        # Signal disperses to experts
        self.play(
            FadeOut(signal),
            experts.animate.set_color(BLUE).scale(1.5),
            run_time=1.5,
            rate_func=smooth
        )
        # Pulse the experts to show activity
        self.play(
            experts.animate.set_color(TEAL),
            run_time=0.5,
            rate_func=linear
        )
        self.play(
            experts.animate.set_color(BLUE),
            run_time=0.5,
            rate_func=linear
        )
        # 7. Animation: Active Label and Comparison
        # Narration: "It essentially picks the specific experts needed..."
        self.play(Write(active_text), run_time=2)
        # Highlight the contrast visually
        rect_total = SurroundingRectangle(dots, color=GREY, buff=0.1, stroke_width=1)
        rect_active = VGroup(*[SurroundingRectangle(c, color=BLUE, buff=0.05) for c in cluster_centers]) # Abstract representation
        self.play(
            Create(rect_total),
            run_time=2
        )
        # Hold for final narration
        # Narration: "...for that exact moment."
        self.wait(6)
        # Cleanup
        self.play(
            FadeOut(dots),
            FadeOut(total_text),
            FadeOut(active_text),
            FadeOut(rect_total),
            FadeOut(experts),
            run_time=2
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 31.532
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
