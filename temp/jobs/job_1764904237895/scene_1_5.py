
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
        # Create chaotic red warning signals (dots)
        chaos_group = VGroup()
        num_dots = 30
        for _ in range(num_dots):
            dot = Dot(color=RED, radius=0.12)
            # Random positioning to simulate chaos
            x_pos = np.random.uniform(-6, 6)
            y_pos = np.random.uniform(-3.5, 3.5)
            dot.move_to([x_pos, y_pos, 0])
            chaos_group.add(dot)
        # Create organized data points (target state)
        # Arranged in a neat grid to represent structured data
        organized_group = VGroup()
        rows = 3
        cols = 10
        for i in range(rows):
            for j in range(cols):
                # Calculate grid position
                x = -4.5 + j * 1.0
                y = 1.0 - i * 1.0
                dot = Dot(point=[x, y, 0], color=TEAL, radius=0.12)
                organized_group.add(dot)
        # AI Grid Visualization
        ai_grid = NumberPlane(
            x_range=(-7, 7, 1),
            y_range=(-4, 4, 1),
            background_line_style={
                "stroke_color": BLUE,
                "stroke_width": 2,
                "stroke_opacity": 0.4
            }
        )
        # Scanner Line (The AI "Scanning" the chaos)
        scanner_line = Line(UP*5, DOWN*5, color=BLUE_A, stroke_width=6)
        scanner_line.move_to(LEFT*7.5)
        scanner_glow = scanner_line.copy().set_stroke(width=15, opacity=0.3)
        scanner_group = VGroup(scanner_line, scanner_glow)
        # Text Elements
        solution_text = Text("DiabCompSepsAI Solution", font_size=48, color=BLUE).to_edge(UP, buff=1.0)
        subtitle_text = Text("Integrated Early Detection Model", font_size=32, color=GREY).next_to(solution_text, DOWN)
        text_group = VGroup(solution_text, subtitle_text)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total approx 10s)
        # ---------------------------------------------------------
        # 1. Initial State: Chaotic signals (0s - 2s)
        self.add(chaos_group)
        # Animate chaos (random jittering)
        # We create a list of animations for the dots to move randomly
        jitter_anims = [
            dot.animate.shift([np.random.uniform(-0.3, 0.3), np.random.uniform(-0.3, 0.3), 0])
            for dot in chaos_group
        ]
        self.play(
            *jitter_anims,
            run_time=2.0,
            rate_func=linear
        )
        # 2. AI Scan & Grid Appearance (2s - 5s)
        # The scanner moves across, revealing the grid logic
        self.play(
            FadeIn(ai_grid),
            scanner_group.animate.move_to(RIGHT*7.5),
            run_time=3.0,
            rate_func=smooth
        )
        # 3. Stabilization / Transformation (5s - 7.5s)
        # Chaos transforms into order as the scan completes
        self.play(
            ReplacementTransform(chaos_group, organized_group),
            FadeOut(scanner_group),
            run_time=2.5
        )
        # 4. Text Reveal (7.5s - 9.98s)
        self.play(
            Write(solution_text),
            FadeIn(subtitle_text, shift=UP*0.5),
            run_time=2.0
        )
        # Final brief pause to fill time
        self.wait(0.48)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 9.98
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
