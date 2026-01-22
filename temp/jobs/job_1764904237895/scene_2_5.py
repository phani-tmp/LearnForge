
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
        # Setup
        background_color = BLACK
        config.background_color = background_color
        # 1. The Sick Patient (Representation of Burden)
        # Abstract representation: Circle head + RoundedRect body
        head = Circle(radius=0.4, color=RED_E, fill_opacity=0.8)
        head.shift(UP * 0.6)
        body = RoundedRectangle(corner_radius=0.2, height=1.2, width=1.0, color=RED_E, fill_opacity=0.8)
        body.shift(DOWN * 0.5)
        patient_icon = VGroup(head, body).move_to(ORIGIN)
        # Pulse animation to show sickness/urgency
        self.play(FadeIn(patient_icon), run_time=1.0)
        self.play(
            patient_icon.animate.scale(1.1).set_color(RED),
            rate_func=there_and_back,
            run_time=1.0
        )
        # Narration: "Addressing this burden requires more than just treatment; it requires prediction."
        # 2. Transition to Data Dashboard
        # The patient breaks apart into data points
        rows, cols = 5, 8
        data_points = VGroup()
        for _ in range(rows * cols):
            dot = Square(side_length=0.15, color=GREY, fill_opacity=0.6)
            data_points.add(dot)
        # Arrange initially in the shape of the patient, then to grid
        data_points.move_to(patient_icon.get_center())
        # Randomize positions slightly to look like "raw data" first
        for d in data_points:
            d.move_to(patient_icon.get_center() + np.array([
                np.random.uniform(-1, 1),
                np.random.uniform(-1.5, 1.5),
                0
            ]))
        self.play(
            ReplacementTransform(patient_icon, data_points),
            run_time=1.5
        )
        # Organize into a dashboard grid
        grid_target = data_points.copy()
        grid_target.arrange_in_grid(rows=rows, cols=cols, buff=0.2).move_to(ORIGIN)
        self.play(Transform(data_points, grid_target), run_time=1.0)
        # Narration: "This urgency drives the development of AI models like the Random Forest Classifier..."
        # 3. AI Scanning Loop
        # A vertical scanner line moving across the grid
        scanner_line = Line(
            start=grid_target.get_corner(UL) + UP*0.2,
            end=grid_target.get_corner(DL) + DOWN*0.2,
            color=BLUE_E,
            stroke_width=4
        )
        scanner_line.move_to(grid_target.get_left() + LEFT*0.5)
        ai_label = Text("Random Forest Classifier", font_size=24, color=BLUE).next_to(grid_target, UP)
        self.play(
            FadeIn(scanner_line),
            Write(ai_label),
            run_time=1.0
        )
        # Animate scanner moving right, turning points Green (Safe) or Red (Risk)
        # We will simulate the "prediction" aspect by changing colors as the line passes
        def update_colors(mob):
            scanner_x = scanner_line.get_center()[0]
            for dot in mob:
                if dot.get_center()[0] < scanner_x:
                    # Pseudo-random logic for visual interest: mostly green, some red
                    if dot.get_center()[1] > 0.5 and dot.get_center()[0] > 0:
                        dot.set_color(RED) # Detected Risk
                    else:
                        dot.set_color(GREEN) # Safe
        self.play(
            scanner_line.animate.move_to(grid_target.get_right() + RIGHT*0.5),
            UpdateFromFunc(data_points, update_colors),
            run_time=2.5,
            rate_func=linear
        )
        self.play(FadeOut(scanner_line), run_time=0.5)
        # Narration: "...to detect these risks before they become critical."
        # 4. Shield Formation
        # The data points coalesce into a shield shape
        shield_outline = VGroup(
            Line(ORIGIN, UP + RIGHT, color=BLUE),
            Line(UP + RIGHT, UP + LEFT, color=BLUE),
            Line(UP + LEFT, ORIGIN, color=BLUE)
        ) 
        # Create a proper shield shape using points
        p1 = [-1.5, 1, 0]
        p2 = [1.5, 1, 0]
        p3 = [0, -2, 0]
        shield_poly = Polygon(p1, p2, p3, color=BLUE, fill_opacity=0.3, stroke_width=4)
        shield_poly.round_corners(radius=0.5) # Soften edges
        # Transform data grid into the shield
        self.play(
            ReplacementTransform(data_points, shield_poly),
            FadeOut(ai_label),
            run_time=1.5
        )
        # 5. Blocking the Infection
        # An infection arrow tries to enter
        infection_arrow = Arrow(start=LEFT*4, end=LEFT*1.5, color=RED, buff=0, stroke_width=6)
        infection_label = Text("Sepsis/SSI Risk", font_size=20, color=RED).next_to(infection_arrow, UP)
        self.play(
            GrowArrow(infection_arrow),
            FadeIn(infection_label),
            run_time=1.0
        )
        # The arrow hits the shield and bounces/stops
        self.play(
            infection_arrow.animate.put_start_and_end_on(LEFT*4, shield_poly.get_left() + LEFT*0.1),
            run_time=0.5
        )
        # Shield glows to indicate protection
        self.play(
            shield_poly.animate.set_fill(BLUE, opacity=0.6).set_stroke(color=TEAL, width=6),
            infection_arrow.animate.set_opacity(0.5), # Threat neutralized
            run_time=1.0
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.244
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
