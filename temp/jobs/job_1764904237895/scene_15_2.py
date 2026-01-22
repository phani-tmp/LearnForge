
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # 1. SETUP OBJECTS
        # Spectrum Bar (Bottom of screen)
        # Create a rectangle with a gradient fill from Green to Red
        spectrum_width = 8
        spectrum_height = 0.6
        spectrum = Rectangle(width=spectrum_width, height=spectrum_height)
        spectrum.set_fill(color=[GREEN, YELLOW, RED], opacity=1)
        spectrum.set_stroke(WHITE, 2)
        spectrum.to_edge(DOWN, buff=1.5)
        # Labels for the spectrum
        lbl_clean = Text("Clean", font_size=24, color=GREEN).next_to(spectrum, DOWN, aligned_edge=LEFT)
        lbl_dirty = Text("Dirty/Infected", font_size=24, color=RED).next_to(spectrum, DOWN, aligned_edge=RIGHT)
        spectrum_group = VGroup(spectrum, lbl_clean, lbl_dirty)
        # Graph Axes (Top/Center of screen)
        # FIX: Removed 'tip_shape': ArrowTriangleFilled to resolve NameError. 
        # 'tips=True' will use the default arrow tip.
        ax = Axes(
            x_range=[0, 1, 0.2],
            y_range=[0, 1, 0.2],
            x_length=8,
            y_length=4,
            axis_config={"include_numbers": False}, 
            tips=True
        ).to_edge(UP, buff=1.0)
        # Axis Labels (Using Text, no LaTeX)
        x_label = Text("Contamination Level", font_size=24).next_to(ax.x_axis, DOWN)
        y_label = Text("Sepsis Probability", font_size=24).rotate(PI/2).next_to(ax.y_axis, LEFT)
        axes_group = VGroup(ax, x_label, y_label)
        # Cursor (Triangle indicator above the spectrum)
        cursor = Triangle(color=WHITE, fill_opacity=1).scale(0.15).rotate(PI)
        # Initial position setup (will be overridden by updater)
        cursor.move_to(spectrum.get_left() + UP * 0.5)
        # 2. ANIMATION LOGIC & UPDATERS
        # ValueTracker controls the state of the scene (0 = Clean, 1 = Dirty)
        # Start at a tiny value > 0 to prevent graphing errors
        progress = ValueTracker(0.001)
        # Updater for Cursor: Moves horizontally along the spectrum
        def update_cursor(mob):
            val = progress.get_value()
            # Linear interpolation for x position
            start_x = spectrum.get_left()[0]
            current_x = start_x + (spectrum_width * val)
            mob.move_to([current_x, spectrum.get_top()[1] + 0.2, 0])
        cursor.add_updater(update_cursor)
        # Risk Function: Cubic curve to show sharp increase at high contamination
        # y = 0.05 + 0.9 * x^3
        def risk_function(x):
            return 0.05 + 0.90 * (x**3)
        # Dynamic Graph Curve: Redraws as progress increases
        graph_curve = always_redraw(lambda: ax.plot(
            risk_function,
            x_range=[0, progress.get_value()],
            color=RED,
            stroke_width=4
        ))
        # Dynamic Dot: Stays at the tip of the curve
        dot = always_redraw(lambda: Dot(
            point=ax.c2p(progress.get_value(), risk_function(progress.get_value())),
            color=RED
        ))
        # Visual Connector: Dashed line from cursor to graph point
        connector = always_redraw(lambda: DashedLine(
            start=cursor.get_top(),
            end=dot.get_center(),
            color=GREY,
            stroke_opacity=0.5
        ))
        # 3. SCENE EXECUTION (Total time ~16.1s)
        # Phase 1: Introduce Wound Classification (0s - 4s)
        # Narration: "The first key factor is wound classification..."
        self.play(FadeIn(spectrum_group, shift=UP), run_time=2.0)
        self.wait(2.0)
        # Phase 2: Introduce Graph (4s - 8s)
        # Narration: "...which categorizes the surgical site ranging from clean to contaminated or dirty."
        self.play(Create(axes_group), run_time=2.0)
        self.wait(2.0)
        # Phase 3: The Correlation Animation (8s - 16.1s)
        # Narration: "The model identifies that higher contamination levels correlate strongly..."
        self.add(cursor, graph_curve, dot, connector)
        self.play(
            progress.animate.set_value(1.0),
            run_time=7.5,
            rate_func=linear
        )
        self.wait(0.6)
        # Clean up updaters
        cursor.remove_updater(update_cursor)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.1
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
