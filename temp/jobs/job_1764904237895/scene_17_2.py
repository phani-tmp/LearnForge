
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
        # 1. SETUP & ASSETS
        # ---------------------------------------------------------
        # Funnel Construction (Geometric primitives)
        # Top part (Trapezoid)
        funnel_top = Polygon(
            [-2.5, 2.5, 0], [2.5, 2.5, 0], 
            [0.5, 0.5, 0], [-0.5, 0.5, 0],
            color=BLUE_C, fill_opacity=0.4, stroke_width=2
        )
        # Bottom part (Spout)
        funnel_spout = Rectangle(
            width=1.0, height=1.5, 
            color=BLUE_C, fill_opacity=0.4, stroke_width=2
        ).next_to(funnel_top, DOWN, buff=0)
        funnel_label = Text("DiabCompSepsAI", font_size=24, color=WHITE).move_to(funnel_top.get_center())
        funnel_group = VGroup(funnel_top, funnel_spout, funnel_label).move_to(UP * 1.5)
        # Raw Data Inputs (Text representations of clinical data)
        # Using Unicode characters where applicable, no LaTeX
        raw_data_texts = [
            "11.5 K/µL",   # WBC
            "145 mg/dL",   # Glucose
            "39.2 °C",     # Temp
            "HR 110",      # Heart Rate
            "Lactate 2.1"  # Sepsis marker
        ]
        raw_data_objects = VGroup()
        for i, text in enumerate(raw_data_texts):
            d_obj = Text(text, font_size=20, color=GREY_A)
            # Scatter them above the funnel
            x_pos = (i - 2) * 1.5
            d_obj.move_to(UP * 3.5 + RIGHT * x_pos)
            raw_data_objects.add(d_obj)
        # Structured Feature Vector (The output)
        # A row of boxes representing the normalized tensor
        vector_boxes = VGroup(*[
            Square(side_length=0.8, color=TEAL_B, fill_opacity=0.2) 
            for _ in range(5)
        ]).arrange(RIGHT, buff=0.1)
        # Normalized values (0.0 to 1.0) inside the boxes
        norm_values = ["0.85", "0.62", "0.91", "0.44", "0.73"]
        vector_texts = VGroup()
        for i, val in enumerate(norm_values):
            t = Text(val, font_size=16, color=WHITE).move_to(vector_boxes[i].get_center())
            vector_texts.add(t)
        feature_vector = VGroup(vector_boxes, vector_texts).next_to(funnel_spout, DOWN, buff=0.5)
        # Icons/Visuals for specific features
        # WBC: Simplified Cell
        wbc_cell = Circle(radius=0.4, color=RED_B, fill_opacity=0.3)
        wbc_nucleus = VGroup(
            Circle(radius=0.1, color=RED_E, fill_opacity=0.8).shift(UL*0.1),
            Circle(radius=0.08, color=RED_E, fill_opacity=0.8).shift(DR*0.1)
        ).move_to(wbc_cell.get_center())
        wbc_icon = VGroup(wbc_cell, wbc_nucleus)
        wbc_label = Text("WBC Count", font_size=20, color=RED_A).next_to(wbc_icon, UP, buff=0.1)
        wbc_group = VGroup(wbc_icon, wbc_label).next_to(feature_vector, LEFT, buff=1).shift(DOWN*0.5)
        # Insulin/Glucose Marker: Hexagon
        insulin_shape = RegularPolygon(n=6, color=YELLOW, fill_opacity=0.3).scale(0.4)
        insulin_text = Text("Insulin", font_size=20, color=YELLOW).next_to(insulin_shape, UP, buff=0.1)
        insulin_group = VGroup(insulin_shape, insulin_text).next_to(feature_vector, RIGHT, buff=1).shift(DOWN*0.5)
        # Connecting lines
        # Assume index 0 is WBC, index 2 is Insulin
        line_to_wbc = Line(feature_vector[0][0].get_bottom(), wbc_group.get_right(), color=RED_B)
        line_to_insulin = Line(feature_vector[0][2].get_bottom(), insulin_group.get_left(), color=YELLOW)
        # 2. ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # Narration: "The DiabCompSepsAI model acts as a listener, instantly ingesting this raw data."
        self.play(FadeIn(funnel_group), run_time=1.5)
        self.play(FadeIn(raw_data_objects), run_time=1.0)
        self.wait(0.5)
        # Animate data falling into funnel and disappearing
        # They move to the center of the funnel body, shrink, and fade out
        animations = []
        for obj in raw_data_objects:
            animations.append(
                obj.animate.move_to(funnel_top.get_center() + DOWN*0.5).scale(0.1).set_opacity(0)
            )
        self.play(*animations, run_time=2.0, rate_func=rush_into)
        # Narration: "It filters and normalizes the inputs..."
        # Feature vector emerges from the spout
        feature_vector.move_to(funnel_spout.get_center())
        feature_vector.scale(0.1) # Start small inside spout
        self.play(
            feature_vector.animate.scale(10).next_to(funnel_spout, DOWN, buff=1),
            run_time=2.0
        )
        self.wait(0.5)
        # Narration: "...preparing variables like white blood cell counts..."
        # Highlight WBC (Index 0)
        target_box_wbc = vector_boxes[0]
        self.play(
            target_box_wbc.animate.set_color(RED),
            Create(line_to_wbc),
            FadeIn(wbc_group),
            run_time=2.0
        )
        # Narration: "...and insulin resistance markers for the algorithm."
        # Highlight Insulin (Index 2)
        target_box_ins = vector_boxes[2]
        self.play(
            target_box_ins.animate.set_color(YELLOW),
            Create(line_to_insulin),
            FadeIn(insulin_group),
            run_time=2.0
        )
        # Final hold to match timing
        self.wait(3.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.372
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
