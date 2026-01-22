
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Setup 3D Axes - Removed .add_coordinates() to avoid LaTeX usage
        axes = ThreeDAxes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            z_range=[-2, 6, 2],
            x_length=8,
            y_length=8,
            z_length=6
        )
        # Manually add text labels for axes (No LaTeX)
        x_lab = Text("u", font_size=24).next_to(axes.x_axis.get_end(), RIGHT)
        y_lab = Text("v", font_size=24).next_to(axes.y_axis.get_end(), UP)
        z_lab = Text("Loss", font_size=24).next_to(axes.z_axis.get_end(), OUT)
        axes.add(x_lab, y_lab, z_lab)
        # Define the "Loss Landscape" function
        # A parabolic bowl with some sinusoidal noise to make it "complex"
        def loss_function(u, v):
            base_shape = 0.3 * (u**2 + v**2)
            noise = 0.5 * np.cos(u) * np.sin(v)
            return base_shape + noise + 1  # Lift it up slightly
        # Create the Surface
        resolution_value = 24
        surface = Surface(
            lambda u, v: axes.c2p(u, v, loss_function(u, v)),
            u_range=[-3.5, 3.5],
            v_range=[-3.5, 3.5],
            resolution=(resolution_value, resolution_value),
            v_tc=0,
            u_tc=0
        )
        # Style: Wireframe / Grid look
        surface.set_style(
            fill_opacity=0.2,
            stroke_color=BLUE_C,
            stroke_width=1.5,
            fill_color=BLUE_E
        )
        surface.set_shade_in_3d(True)
        # Group axes and surface
        landscape = VGroup(axes, surface)
        # Initial Camera Setup (High angle)
        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES, zoom=0.8)
        # Animation 1: Introduce the Landscape (2 seconds)
        # "Training is simply the process of minimizing this loss."
        self.play(
            Create(axes, run_time=1.5),
            Create(surface, run_time=2),
        )
        # Animation 2: Camera Move to show depth (3 seconds)
        # "We navigate a complex high-dimensional landscape..."
        self.move_camera(
            phi=75 * DEGREES,
            theta=-135 * DEGREES,
            zoom=1.0,
            run_time=3
        )
        # Setup the Ball (The Model State)
        # Start at a high point (u=3, v=2)
        start_u, start_v = 3.0, 2.0
        start_z = loss_function(start_u, start_v)
        ball = Sphere(radius=0.15, color=YELLOW)
        ball.move_to(axes.c2p(start_u, start_v, start_z))
        # Add a glow effect (simple larger translucent sphere)
        glow = Sphere(radius=0.25, color=YELLOW, fill_opacity=0.3).move_to(ball.get_center())
        ball_group = VGroup(ball, glow)
        # Create a path for the ball (Gradient Descent path)
        # We simulate a path from (3,2) to approx (0,0) with some "steps"
        path_points = []
        num_steps = 30
        for i in range(num_steps + 1):
            t = i / num_steps
            # Interpolate u, v towards 0,0 with a slight curve
            curr_u = (1 - t) * start_u
            curr_v = (1 - t) * start_v + 0.5 * np.sin(t * PI) # Wiggle path
            curr_z = loss_function(curr_u, curr_v)
            path_points.append(axes.c2p(curr_u, curr_v, curr_z))
        # Animation 3: The Ball Rolls Down (5 seconds)
        # "...adjusting the model's weights step-by-step..."
        self.play(FadeIn(ball_group, scale=0.5))
        # Use a ValueTracker to animate along the calculated points
        t_tracker = ValueTracker(0)
        def update_ball(m):
            # Calculate index based on tracker value (0 to 1)
            # Using num_steps ensures we reach the end of the list
            val = t_tracker.get_value()
            idx_float = val * num_steps 
            idx = int(idx_float)
            if idx >= num_steps: 
                idx = num_steps - 1
                alpha = 1.0
            else:
                alpha = idx_float - idx
            p1 = path_points[idx]
            p2 = path_points[idx + 1]
            # Linear interpolation
            new_pos = p1 * (1 - alpha) + p2 * alpha
            m.move_to(new_pos)
        ball_group.add_updater(update_ball)
        # Trace the path
        trace = TracedPath(ball.get_center, stroke_color=RED, stroke_width=3, dissolve_time=2)
        self.add(trace)
        self.play(
            t_tracker.animate.set_value(1),
            run_time=5,
            rate_func=linear
        )
        ball_group.remove_updater(update_ball)
        # Animation 4: Settle and Label (2.74 seconds)
        # "...to find the lowest point where errors are smallest."
        # Create label using Text (No LaTeX)
        label = Text("Minimum Error", font_size=24, color=GREEN)
        # Position label in 2D overlay
        self.add_fixed_in_frame_mobjects(label)
        label.to_corner(DR).shift(UP * 1 + LEFT * 2)
        # Pulse the ball
        self.play(
            ball.animate.scale(1.2).set_color(GREEN),
            glow.animate.scale(1.2).set_color(GREEN),
            Write(label),
            run_time=1.5
        )
        self.play(
            ball.animate.scale(1/1.2),
            glow.animate.scale(1/1.2),
            run_time=1.24
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.74
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
