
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
                # Scene 2: The 17th Century Precursors: Fermat, Descartes, and the Problem of Tangents - Part 3
        # Setup Axes and Curve
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[0, 5, 1],
            x_length=7,
            y_length=4,
            axis_config={"include_tip": True, "color": GREY}
        ).to_edge(DOWN, buff=0.5)
        curve_func = lambda x: 4 - x**2
        curve = axes.plot(curve_func, color=BLUE, stroke_width=4)
        curve_label = MathTex(r"y = f(x)", color=BLUE).next_to(curve, UR)
        graph_group = VGroup(axes, curve, curve_label)
        # Algebra Setup (The Fermat Method)
        # Step 1: The difference terms
        term_start = MathTex(r"2xe + e^2", font_size=60)
        term_start.to_edge(UP, buff=1)
        # Step 2: Divided by e
        term_div = MathTex(r"2x + e", font_size=60)
        term_div.move_to(term_start)
        # Step 3: e approaches 0 (highlighting e to remove)
        term_fading = MathTex(r"2x +", r"e", font_size=60)
        term_fading[1].set_color(RED) # Highlight the 'e'
        term_fading.move_to(term_start)
        # Step 4: Result
        term_final = MathTex(r"2x", font_size=60)
        term_final.move_to(term_start)
        # Step 5: Set to zero
        term_zero = MathTex(r"2x = 0", font_size=60)
        term_zero.move_to(term_start)
        # Tangent Line Logic
        x_tracker = ValueTracker(-2.0)
        tangent_line = always_redraw(lambda: 
            axes.get_tangent_lines_to_graph(
                curve, 
                x_range=[x_tracker.get_value(), x_tracker.get_value()],
                length=3, 
                color=YELLOW
            )[0]
        )
        dot = always_redraw(lambda: 
            Dot(point=axes.c2p(x_tracker.get_value(), curve_func(x_tracker.get_value())), color=YELLOW)
        )
        # ANIMATION SEQUENCE
        # 1. Intro: Show graph and the initial algebraic error terms
        # "Fermat’s method involved simplifying the equation..."
        self.play(
            FadeIn(graph_group),
            Write(term_start),
            Create(tangent_line),
            FadeIn(dot),
            run_time=2,
            rate_func=linear
        )
        # 2. Divide by e
        # "...and removing terms containing this tiny increment."
        self.play(
            ReplacementTransform(term_start, term_div),
            x_tracker.animate.set_value(-1.0), # Move tangent slightly
            run_time=2,
            rate_func=smooth
        )
        # 3. Highlight and Fade 'e'
        # Visualizing the logic of discarding the infinitesimal
        self.play(ReplacementTransform(term_div, term_fading), run_time=0.5)
        self.play(
            FadeOut(term_fading[1]), # Fade the 'e'
            term_fading[0].animate.move_to(term_start.get_center()), # Center the '2x'
            x_tracker.animate.set_value(-0.5),
            run_time=1.5,
            rate_func=smooth
        )
        # 4. Set to Zero and Find Peak
        # "By setting the remaining error to zero, he successfully located maximums and minimums."
        # Transform '2x' to '2x = 0' while moving tangent to the horizontal peak
        self.play(
            ReplacementTransform(term_fading[0], term_zero),
            x_tracker.animate.set_value(0),
            run_time=3,
            rate_func=smooth
        )
        # 5. Highlight the result
        # Flash the peak and the equation to emphasize the connection
        peak_dot = Dot(point=axes.c2p(0, 4), color=WHITE, radius=0.12)
        self.play(
            FadeIn(peak_dot, scale=1.5),
            term_zero.animate.set_color(YELLOW),
            tangent_line.animate.set_color(WHITE),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.044
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
