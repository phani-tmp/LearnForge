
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
                # SCENE 5: Efficient Training: The FP8 Mixed Precision Framework and Quantization - Part 4
        # Setup the 3D scene
        self.set_camera_orientation(phi=70 * DEGREES, theta=-45 * DEGREES)
        # 1. Create Axes and Floor
        axes = ThreeDAxes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            z_range=[0, 12, 4],
            x_length=8,
            y_length=8,
            z_length=6
        ).add_coordinates()
        # Hide axes labels for cleaner look, just keep lines
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y", z_label="Value")
        # 2. Generate Data Bars (3D Cubes)
        bars = VGroup()
        grid_size = 4
        bar_width = 0.6
        normal_color = BLUE
        outlier_color = RED
        # Create a grid of bars
        outlier_bar = None
        outlier_idx = (2, 2) # Center-ish
        for x in range(-grid_size, grid_size + 1, 2):
            for y in range(-grid_size, grid_size + 1, 2):
                # Normal random height for activation values
                height = random.uniform(0.5, 1.5)
                # Create the bar (Cube)
                bar = Cube(side_length=1)
                bar.set_fill(normal_color, opacity=0.8)
                bar.set_stroke(WHITE, width=0.5)
                # Scale to shape
                bar.scale([bar_width, bar_width, height])
                # Position: x, y, and z=height/2 (to sit on floor)
                bar.move_to(axes.c2p(x/2, y/2, height/2))
                # Identify the outlier location
                if x == 0 and y == 0:
                    outlier_bar = bar
                    # Store initial height property for later reference if needed
                    bar.original_height = height
                bars.add(bar)
        # 3. Text Elements
        outlier_label = MathTex(r"\text{Outlier Spikes}", color=RED).scale(0.7)
        outlier_label.to_corner(UL)
        fp8_label = MathTex(r"\text{FP8 Dynamic Range}", color=YELLOW).scale(0.7)
        fp8_label.next_to(outlier_label, DOWN)
        loss_label = MathTex(r"\text{Small Values} \to 0", color=GREY).scale(0.7)
        loss_label.next_to(fp8_label, DOWN)
        # ANIMATION SEQUENCE (Total ~19s)
        # Scene Start: Show Axes and Normal Data
        self.play(Create(axes), run_time=1.5, rate_func=smooth)
        self.play(FadeIn(bars), run_time=2.0, rate_func=smooth)
        self.wait(0.5)
        # Narration: "The biggest enemy... outliers."
        # Action: Outlier grows massively
        target_height = 10.0
        scale_factor = target_height / outlier_bar.get_depth() # get_depth is z-height for Cube in default orientation
        self.play(
            outlier_bar.animate.stretch_to_fit_depth(target_height, about_edge=DOWN).set_color(RED),
            outlier_bar.animate.move_to(axes.c2p(0, 0, target_height/2)), # Re-center Z
            Write(outlier_label),
            run_time=3.0,
            rate_func=smooth
        )
        self.wait(1.0)
        # Narration: "Fit a giant spike into a small FP8 box..."
        # Action: Create the Quantization Box (Wireframe) representing FP8 limits
        # Let's say FP8 range is height 2 (visual representation)
        box_height = 2.0
        fp8_box = Cube(side_length=1)
        fp8_box.scale([6, 6, box_height]) # Covers the grid area, height 2
        fp8_box.move_to(axes.c2p(0, 0, box_height/2))
        fp8_box.set_fill(opacity=0)
        fp8_box.set_stroke(YELLOW, width=4)
        self.play(
            Create(fp8_box),
            Write(fp8_label),
            run_time=2.0,
            rate_func=smooth
        )
        # Narration: "...squash all the other smaller, important numbers down..."
        # Action: To fit the outlier (height 10) into the box (height 2), we must scale everything by 0.2
        squash_factor = box_height / target_height
        # We group everything to scale it together
        all_data = VGroup(bars) 
        # Create an arrow pointing to the lost data
        arrow = Arrow(start=RIGHT, end=LEFT, color=GREY).rotate(90*DEGREES, axis=RIGHT)
        arrow.next_to(axes.c2p(2, 2, 0.2), UP)
        self.play(
            # Scale Z axis only, about the floor (z=0)
            bars.animate.stretch_to_fit_depth(target_height * squash_factor, about_edge=DOWN).set_opacity(0.5),
            # We must manually adjust positions because stretch_to_fit_depth on a group 
            # might behave differently than individual items regarding local centers.
            # Instead, let's use apply_matrix for pure Z scaling about ORIGIN
            # Matrix: [[1,0,0], [0,1,0], [0,0,squash_factor]]
            run_time=4.0,
            rate_func=smooth
        )
        # Visual fix: ensure the outlier is exactly at box height now
        self.play(
            outlier_bar.animate.set_color(MAROON), # Darker red to show it's "contained"
            Write(loss_label),
            run_time=1.0
        )
        # Narration: "...effectively erasing the model's subtle memories."
        # Action: Highlight that normal bars are now tiny flat pancakes
        # Zoom camera in to show the flatness
        self.move_camera(
            phi=80 * DEGREES,
            theta=-30 * DEGREES,
            zoom=1.5,
            frame_center=axes.c2p(2, 2, 0),
            run_time=3.0,
            rate_func=smooth
        )
        # Flash the tiny bars to emphasize they are gone
        normal_bars = VGroup(*[b for b in bars if b is not outlier_bar])
        self.play(
            normal_bars.animate.set_color(GREY),
            run_time=1.5,
            rate_func=linear
        )
        self.wait(2.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.244
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
