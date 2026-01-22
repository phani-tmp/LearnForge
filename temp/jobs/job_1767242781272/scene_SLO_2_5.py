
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
                # Scene 2: The 17th Century Precursors: Fermat, Descartes, and the Problem of Tangents - Part 5
        # Duration: ~11.156 seconds
            # ---------------------------------------------------------
            # 1. SETUP: FERMAT (LEFT) & DESCARTES (RIGHT)
            # ---------------------------------------------------------
            # Fermat's Algebraic Side (Left)
            # Represents the algebraic approach to tangents (Adequality)
            fermat_title = Text("Fermat", font_size=24, color=BLUE).move_to(UL * 1.5 + LEFT * 2)
            # MathTex for Fermat's adequality
            eq_adequality = MathTex(r"f(x + e) \approx f(x)", color=BLUE_A)
            eq_diff = MathTex(r"\frac{f(x+e) - f(x)}{e}", color=BLUE_B)
            fermat_group = VGroup(eq_adequality, eq_diff).arrange(DOWN, buff=0.5)
            fermat_group.next_to(fermat_title, DOWN, buff=0.5)
            # Grouping all Fermat elements
            fermat_full = VGroup(fermat_title, fermat_group)
            # Descartes' Geometric Side (Right)
            # Represents the method of normals using circles
            descartes_title = Text("Descartes", font_size=24, color=GREEN).move_to(UR * 1.5 + RIGHT * 2)
            # Axes and geometric shapes
            axes = Axes(
                x_range=[-2, 2], y_range=[-0.5, 2.5],
                x_length=3, y_length=3,
                axis_config={"color": GREY, "stroke_width": 2}
            )
            # Parabola y = x^2
            parabola = axes.plot(lambda x: 0.5 * x**2, color=GREEN)
            # Circle tangent to the parabola (visual approximation of Method of Normals)
            # Tangent at (0,0) for simplicity visually, circle sitting on top
            circle = Circle(radius=0.8, color=YELLOW, stroke_width=3)
            circle.move_to(axes.c2p(0, 0.8))
            descartes_geo = VGroup(axes, parabola, circle)
            descartes_geo.next_to(descartes_title, DOWN, buff=0.2)
            # Grouping all Descartes elements
            descartes_full = VGroup(descartes_title, descartes_geo)
            # ---------------------------------------------------------
            # 2. SETUP: THE UNIFIED PATH (CENTER)
            # ---------------------------------------------------------
            # A glowing path leading UP (representing the future unification)
            path_core = Line(DOWN * 4, UP * 4, color=GOLD, stroke_width=6)
            path_glow_1 = Line(DOWN * 4, UP * 4, color=YELLOW, stroke_width=15, stroke_opacity=0.4)
            path_glow_2 = Line(DOWN * 4, UP * 4, color=YELLOW, stroke_width=30, stroke_opacity=0.2)
            # Perspective lines to give depth to the path
            path_left = Line(DL * 2 + DOWN*2, UP * 3 + LEFT * 0.5, color=GOLD_A, stroke_width=2)
            path_right = Line(DR * 2 + DOWN*2, UP * 3 + RIGHT * 0.5, color=GOLD_A, stroke_width=2)
            unified_path = VGroup(path_glow_2, path_glow_1, path_core, path_left, path_right)
            unified_path.move_to(ORIGIN)
            # Final Text
            final_text = Text("The Precursors to Calculus", font_size=40, color=WHITE)
            final_text.to_edge(UP, buff=1.0)
            # ---------------------------------------------------------
            # 3. ANIMATION SEQUENCE
            # ---------------------------------------------------------
            # Phase 1: Show the separate approaches (0s - 4s)
            # Narration: "While neither man created the full system of Calculus..."
            self.play(
                Write(fermat_full),
                Create(descartes_full),
                run_time=3.5,
                rate_func=linear
            )
            self.wait(0.5)
            # Phase 2: Merge into the future path (4s - 8s)
            # Narration: "...their work on tangents provided the critical geometric and algebraic foundations..."
            self.play(
                ReplacementTransform(fermat_full, unified_path),
                ReplacementTransform(descartes_full, unified_path),
                run_time=3.5,
                rate_func=smooth
            )
            # Phase 3: Text Overlay & Glow Pulse (8s - 11.156s)
            # Narration: "...that Newton and Leibniz would soon unify."
            self.play(
                Write(final_text),
                unified_path.animate.set_color(WHITE).set_opacity(1), # Flash/Glow effect
                run_time=2.5,
                rate_func=smooth
            )
            # Slight fade out or hold to match exact timing
            self.play(
                FadeOut(unified_path),
                FadeOut(final_text),
                run_time=1.0
            )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.156
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
