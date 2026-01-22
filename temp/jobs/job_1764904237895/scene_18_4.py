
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
        # ---------------------------------------------------------
        # Scene: Study Limitations: Geographic Constraints
        # Duration: ~12.5 seconds
        # ---------------------------------------------------------
        # 1. Title (0s - 1.5s)
        # NARRATION: "Additionally, the study faces geographic constraints."
        title = Text("Study Limitations: Geographic Constraints", font_size=36, color=BLUE_B)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.5)
        # 2. Draw Abstract Map (1.5s - 3.0s)
        # Creating a stylized polygon to represent a landmass (e.g., North America)
        land_points = [
            [-4.0, 1.5, 0], [-1.0, 1.8, 0], [3.0, 2.2, 0],  # Northern border
            [3.5, 0.5, 0], [2.8, -1.5, 0], [1.5, -2.0, 0],  # East Coast / South
            [-0.5, -2.2, 0], [-3.5, -1.0, 0], [-4.2, 0, 0]  # West Coast
        ]
        land_map = Polygon(*land_points, color=GREY_B, fill_color=GREY_E, fill_opacity=0.5, stroke_width=4)
        land_map.shift(DOWN * 0.5)
        self.play(FadeIn(land_map), run_time=1.5)
        # 3. Highlight Specific Region (3.0s - 4.5s)
        # NARRATION: "The patient data was likely sourced from specific hospital systems..."
        # Focusing on the 'East Coast' area
        region_center = land_map.get_center() + RIGHT * 2.2 + UP * 0.2
        region_zone = Circle(radius=1.3, color=YELLOW, stroke_width=2, fill_opacity=0.2)
        region_zone.move_to(region_center)
        region_label = Text("Hospital System Data", font_size=20, color=YELLOW)
        region_label.next_to(region_zone, UP)
        self.play(
            Create(region_zone),
            Write(region_label),
            run_time=1.5
        )
        # 4. Populate with Patients (4.5s - 7.0s)
        # Creating silhouettes of patients appearing ONLY in the highlighted region
        patients = VGroup()
        def get_patient_icon():
            # Simple geometric person icon
            head = Circle(radius=0.08, color=WHITE, fill_opacity=1, stroke_width=0)
            body = RoundedRectangle(corner_radius=0.04, height=0.2, width=0.16, color=WHITE, fill_opacity=1, stroke_width=0)
            body.next_to(head, DOWN, buff=0.02)
            return VGroup(head, body)
        # Generate 15 patients distributed randomly within the circle
        for _ in range(15):
            icon = get_patient_icon()
            # Random polar coordinates for uniform distribution within circle
            r = 1.0 * np.sqrt(random.random()) 
            theta = random.uniform(0, 2 * PI)
            offset = np.array([r * np.cos(theta), r * np.sin(theta), 0])
            icon.move_to(region_center + offset)
            patients.add(icon)
        self.play(
            LaggedStart(
                *[GrowFromCenter(p) for p in patients],
                lag_ratio=0.1
            ),
            run_time=2.5
        )
        # 5. Emphasize Constraints (7.0s - 10.0s)
        # NARRATION: "...meaning the dataset reflects the demographics of that specific region only."
        # Visualizing the lack of data elsewhere
        # '?' markers on the rest of the map
        markers = VGroup()
        for _ in range(3):
            # Random spots on the left side of the map
            pos = land_map.get_center() + LEFT * random.uniform(1.5, 3.5) + UP * random.uniform(-1, 1)
            mark = Text("?", font_size=40, color=GREY_A)
            mark.move_to(pos)
            markers.add(mark)
        constraint_text = Text("Region Specific Demographics", font_size=24, color=RED_B)
        constraint_text.to_corner(DL).shift(RIGHT * 2 + UP * 0.5)
        # Arrow pointing from text to the populated region
        arrow = Arrow(constraint_text.get_right(), region_zone.get_bottom(), color=RED_B, buff=0.2)
        self.play(
            FadeIn(markers, lag_ratio=0.2),
            Write(constraint_text),
            Create(arrow),
            land_map.animate.set_fill(opacity=0.2), # Fade map background to emphasize the limitation
            run_time=3.0
        )
        # 6. Hold (10.0s - 12.5s)
        self.wait(2.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.452
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
