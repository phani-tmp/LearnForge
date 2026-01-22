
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
        # Setup the Funnel Geometry
        funnel_color = BLUE
        filter_color = RED
        diabetic_color = YELLOW
        generic_color = WHITE
        # Define coordinates
        top_y = 3.0
        filter_y = 0.0
        spout_y = -3.0
        top_width = 6.0
        filter_width = 2.0
        spout_width = 1.0
        # Create Funnel Shapes
        left_wall = Line(
            start=np.array([-top_width/2, top_y, 0]),
            end=np.array([-filter_width/2, filter_y, 0]),
            color=funnel_color, stroke_width=4
        )
        right_wall = Line(
            start=np.array([top_width/2, top_y, 0]),
            end=np.array([filter_width/2, filter_y, 0]),
            color=funnel_color, stroke_width=4
        )
        spout_left = Line(
            start=np.array([-filter_width/2, filter_y, 0]),
            end=np.array([-filter_width/2, spout_y, 0]),
            color=funnel_color, stroke_width=4
        )
        spout_right = Line(
            start=np.array([filter_width/2, filter_y, 0]),
            end=np.array([filter_width/2, spout_y, 0]),
            color=funnel_color, stroke_width=4
        )
        funnel_group = VGroup(left_wall, right_wall, spout_left, spout_right)
        # Create Filter Visuals
        filter_line = DashedLine(
            start=np.array([-filter_width/2, filter_y, 0]),
            end=np.array([filter_width/2, filter_y, 0]),
            color=filter_color
        )
        filter_label = Text("Filter: Diabetic Diagnosis", font_size=24, color=filter_color)
        filter_label.next_to(filter_line, RIGHT)
        # Create Repository Labels
        repo_label = Text("NSQIP Repository (2014-2020)", font_size=32, color=WHITE)
        repo_label.move_to(UP * 3.5)
        result_label = Text("Focused Dataset", font_size=28, color=diabetic_color)
        result_label.move_to(DOWN * 3.5)
        # Animation Phase 1: Setup (Approx 2 seconds)
        self.play(
            FadeIn(repo_label),
            Create(funnel_group),
            run_time=1.5
        )
        self.play(
            Create(filter_line),
            Write(filter_label),
            run_time=1.0
        )
        # Animation Phase 2: The Data Flow (Approx 6 seconds)
        particles = VGroup()
        animations = []
        # Generate 50 particles
        # Using np.random to ensure availability without explicit import random
        for i in range(50):
            # Determine if this particle is diabetic (approx 30% chance)
            is_diabetic = np.random.random() < 0.3
            color = diabetic_color if is_diabetic else generic_color
            dot = Dot(radius=0.08, color=color)
            # Random start position at top
            start_x = np.random.uniform(-top_width/2 + 0.2, top_width/2 - 0.2)
            start_pos = np.array([start_x, top_y, 0])
            dot.move_to(start_pos)
            # Ensure dot is visible at start of animation
            dot.set_opacity(0) 
            # Define trajectory
            if is_diabetic:
                # Move through funnel to spout
                # Target 1: Filter level (narrower x)
                mid_x = start_x * (filter_width / top_width) # Linear interpolation towards center
                mid_pos = np.array([mid_x, filter_y, 0])
                # Target 2: Bottom of spout
                end_x = np.random.uniform(-spout_width/2 + 0.1, spout_width/2 - 0.1)
                end_pos = np.array([end_x, spout_y - 0.5, 0]) # Fall slightly below screen
                # Create path using Succession
                anim = Succession(
                    dot.animate(run_time=0.1).set_opacity(1),
                    dot.animate(run_time=2, rate_func=linear).move_to(mid_pos),
                    dot.animate(run_time=1.5, rate_func=linear).move_to(end_pos),
                    FadeOut(dot, run_time=0.5)
                )
            else:
                # Get stuck at filter
                mid_x = start_x * (filter_width / top_width)
                mid_pos = np.array([mid_x, filter_y + 0.1, 0]) # Stop just above line
                anim = Succession(
                    dot.animate(run_time=0.1).set_opacity(1),
                    dot.animate(run_time=2, rate_func=rate_functions.ease_out_quad).move_to(mid_pos),
                    FadeOut(dot, scale=0.5, run_time=0.5)
                )
            particles.add(dot)
            animations.append(anim)
        # Add particles to scene so they exist for animations
        self.add(particles)
        # Group animations with LaggedStart to simulate continuous flow
        self.play(
            LaggedStart(
                *animations,
                lag_ratio=0.08
            ),
            run_time=6.5
        )
        # Animation Phase 3: Conclusion (Approx 1.5 seconds)
        # Show the resulting dataset label
        self.play(
            FadeIn(result_label, shift=UP),
            funnel_group.animate.set_stroke(opacity=0.3), # Dim the funnel
            filter_label.animate.set_opacity(0.5),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.436
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
