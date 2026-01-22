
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
        # Setup the coordinate plane
        plane = NumberPlane(
            x_range=[-6, 6, 1],
            y_range=[-4, 4, 1],
            background_line_style={"stroke_opacity": 0.3}
        )
        # Define vector coordinates
        # Vector A points to (3, 2), Vector B points to (-2, 1)
        coords_a = np.array([3, 2, 0])
        coords_b = np.array([-2, 1, 0])
        # Create the main vectors
        vector_a = Arrow(ORIGIN, coords_a, buff=0, color=BLUE)
        vector_b = Arrow(ORIGIN, coords_b, buff=0, color=TEAL)
        # Create labels for vectors
        label_a = Text("A", font_size=24, color=BLUE).next_to(coords_a, RIGHT, buff=0.2)
        label_b = Text("B", font_size=24, color=TEAL).next_to(coords_b, LEFT, buff=0.2)
        # Group vectors for easier management
        vectors_group = VGroup(vector_a, vector_b, label_a, label_b)
        # Create the Difference Vector (Ghost Vector connecting tips)
        # Represents A - B (Tip of B to Tip of A)
        diff_arrow = Arrow(coords_b, coords_a, buff=0, color=YELLOW)
        # Label for the difference vector
        diff_label = Text("Difference Vector", font_size=24, color=YELLOW)
        diff_label.next_to(diff_arrow, UP, buff=0.1)
        # Final text for Distance
        # Using Unicode bars for absolute value/magnitude
        dist_text = Text("Distance = |A - B|", font_size=40, color=WHITE)
        dist_text.to_edge(UP)
        # --- ANIMATION SEQUENCE (Total ~10.844s) ---
        # 1. Show environment (0.8s)
        self.play(FadeIn(plane), run_time=0.8)
        # 2. Show Vectors A and B (1.2s)
        self.play(
            GrowArrow(vector_a), 
            GrowArrow(vector_b), 
            Write(label_a), 
            Write(label_b), 
            run_time=1.2
        )
        # Pause for narration (0.5s)
        self.wait(0.5)
        # 3. Animate the Ghost/Difference Vector (1.2s)
        self.play(GrowArrow(diff_arrow), run_time=1.2)
        # 4. Label the Difference Vector (0.8s)
        self.play(Write(diff_label), run_time=0.8)
        # Pause for narration (0.5s)
        self.wait(0.5)
        # 5. Transform label to Distance Formula (1.2s)
        # "Conceptually, distance is just the magnitude..."
        self.play(
            ReplacementTransform(diff_label, dist_text),
            run_time=1.2
        )
        # 6. Emphasize the length (Magnitude) (1.2s)
        self.play(Indicate(diff_arrow, color=RED, scale_factor=1.1), run_time=1.2)
        # 7. Final wait to match duration (3.444s)
        self.wait(3.444)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.844
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
