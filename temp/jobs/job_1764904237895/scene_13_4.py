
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
        # Create Title
        title = Text("Feature Importance: Risk Drivers", font_size=36)
        title.to_edge(UP)
        # Define Data: (Label, Width/Score, Color)
        # Widths scaled to fit screen (Max ~5 units)
        data_points = [
            ("O2 Saturation", 5.0, RED),
            ("Heart Rate", 4.2, ORANGE),
            ("Systolic BP", 3.5, GOLD),
            ("Age", 2.2, BLUE),
            ("BMI", 1.8, BLUE_C),
            ("Glucose", 1.2, TEAL),
        ]
        # Create VGroups for organization
        labels = VGroup()
        bars = VGroup()
        # Initial position reference
        start_pos = UP * 2 + LEFT * 2
        # Build the Chart Elements
        for i, (name, width, color) in enumerate(data_points):
            # Create Label
            label = Text(name, font_size=24, color=GREY_B)
            # Create Bar (Rectangle)
            bar = Rectangle(
                width=width, 
                height=0.35, 
                color=color, 
                fill_opacity=0.8
            )
            bar.set_stroke(width=0)
            # Position Label
            # Place label at specific y-coordinate, aligned right to a vertical line
            label.move_to(start_pos + DOWN * i * 0.8)
            label.shift(LEFT * (label.width / 2 + 0.5)) # Offset to left of axis
            # Position Bar
            # Align left edge of bar to the start_pos vertical line
            bar.move_to(start_pos + DOWN * i * 0.8, aligned_edge=LEFT)
            labels.add(label)
            bars.add(bar)
        # Create Y-Axis Line
        y_axis = Line(
            start=start_pos + UP * 0.5,
            end=start_pos + DOWN * (len(data_points) * 0.8 - 0.3),
            color=WHITE
        )
        # Align labels strictly to the left of the axis
        for label in labels:
            label.next_to(y_axis, LEFT, buff=0.3)
        # Group for Key Risk Drivers (Top 3)
        top_bars = VGroup(bars[0], bars[1], bars[2])
        bottom_bars = VGroup(bars[3], bars[4], bars[5])
        # Brace and Label for Top 3
        # We group top bars to define the brace height
        brace_target = VGroup(bars[0], bars[2]) 
        risk_brace = Brace(brace_target, direction=RIGHT, color=RED)
        risk_label = Text("Key Risk Drivers", font_size=24, color=RED)
        risk_label.next_to(risk_brace, RIGHT)
        # --- ANIMATION SEQUENCE ---
        # 1. Setup: Title and Axis (1.5s)
        self.play(
            Write(title),
            Create(y_axis),
            run_time=1.5
        )
        # 2. Animate Bars and Labels (3.5s)
        # Narration: "We visualize these scores using a ranked horizontal bar chart."
        # Bars grow from left to right, labels fade in
        self.play(
            FadeIn(labels, shift=RIGHT, lag_ratio=0.1),
            *[GrowFromEdge(bar, LEFT) for bar in bars],
            run_time=3.5,
            lag_ratio=0.2
        )
        # 3. Highlight Key Risk Drivers (2.5s)
        # Narration: "The features at the very top are the 'Key Risk Drivers'..."
        self.play(
            Create(risk_brace),
            Write(risk_label),
            # Emphasize top bars
            top_bars.animate.set_fill(opacity=1.0),
            # De-emphasize bottom bars
            bottom_bars.animate.set_fill(opacity=0.3).set_color(GREY),
            run_time=2.5
        )
        # 4. Hold for Narration (4.8s)
        # Narration: "...providing an immediate visual hierarchy of what matters most for patient safety."
        self.wait(4.832)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.332
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
