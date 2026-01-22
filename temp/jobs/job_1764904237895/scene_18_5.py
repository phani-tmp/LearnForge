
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
        # Create the local "Training Zone" (Map Region 1)
        local_map = RegularPolygon(n=6, start_angle=30*DEGREES, color=BLUE, fill_opacity=0.2)
        local_map.height = 3.5
        local_map.shift(LEFT * 3.5)
        local_label = Text("Local Population", font_size=20, color=BLUE)
        local_label.next_to(local_map, UP)
        # Create the "Other Parts of World" (Map Region 2)
        global_map = RegularPolygon(n=8, color=GREY, fill_opacity=0.2)
        global_map.height = 4
        global_map.shift(RIGHT * 3.5)
        global_label = Text("Global Population", font_size=20, color=GREY)
        global_label.next_to(global_map, UP)
        # Create the AI Model Icon (Abstract Neural Net Chip)
        chip_bg = Square(side_length=1.2, color=WHITE, fill_opacity=0.1)
        nodes = VGroup(*[Circle(radius=0.08, color=WHITE, fill_opacity=1) for _ in range(4)])
        nodes.arrange_in_grid(rows=2, cols=2, buff=0.4)
        connections = VGroup(
            Line(nodes[0].get_center(), nodes[3].get_center(), stroke_width=2),
            Line(nodes[1].get_center(), nodes[2].get_center(), stroke_width=2),
            Line(nodes[0].get_center(), nodes[2].get_center(), stroke_width=2),
            Line(nodes[1].get_center(), nodes[3].get_center(), stroke_width=2),
        )
        ai_model = VGroup(chip_bg, connections, nodes).move_to(local_map.get_center())
        # Status Indicators
        confidence_bar = Rectangle(width=1.5, height=0.2, color=GREEN, fill_opacity=1)
        confidence_text = Text("High Confidence", font_size=16, color=GREEN).next_to(confidence_bar, UP, buff=0.1)
        status_group = VGroup(confidence_text, confidence_bar).next_to(ai_model, DOWN, buff=0.2)
        # Diverse Patient Icons (Abstract colored dots representing genetic/socioeconomic factors)
        colors = [RED, YELLOW, PURPLE, TEAL, ORANGE]
        patients = VGroup()
        for i in range(5):
            p = Circle(radius=0.15, color=colors[i], fill_opacity=0.8)
            # Position them randomly within the global map area
            angle = i * (2 * PI / 5)
            radius = 1.2
            p.move_to(global_map.get_center() + np.array([np.cos(angle)*radius, np.sin(angle)*radius, 0]))
            patients.add(p)
        # Warning Symbol
        warning_sign = Text("!", font_size=48, color=RED, weight=BOLD)
        warning_circle = Circle(radius=0.4, color=RED, stroke_width=3)
        warning_icon = VGroup(warning_circle, warning_sign).move_to(status_group.get_center())
        # Animation Sequence ----------------------------------------------------------
        # 1. Setup Local Scene (0s - 4s)
        # "This lack of diversity creates a generalization gap."
        self.play(
            Create(local_map),
            Write(local_label),
            FadeIn(ai_model),
            run_time=1.5
        )
        self.play(
            FadeIn(status_group),
            ai_model.animate.scale(1.1),
            run_time=1
        )
        self.play(ai_model.animate.scale(1/1.1), run_time=0.5)
        self.wait(1)
        # 2. Transition to Global (4s - 9s)
        # "The model might overfit to the local population's genetic or socioeconomic factors..."
        gap_text = Text("Generalization Gap", font_size=24, color=RED)
        gap_text.move_to(ORIGIN)
        self.play(
            Create(global_map),
            Write(global_label),
            FadeIn(patients),
            run_time=2
        )
        self.play(
            ai_model.animate.move_to(global_map.get_center()),
            # Keep status group following the model, but we will transform it shortly
            FadeOut(status_group), 
            Write(gap_text),
            run_time=2
        )
        # 3. Failure Visualization (9s - 13.8s)
        # "...and fail to predict complications accurately in patients from other parts of the world."
        low_conf_text = Text("Low Confidence", font_size=16, color=RED).next_to(warning_icon, UP, buff=0.1)
        warning_full = VGroup(warning_icon, low_conf_text).next_to(ai_model, DOWN, buff=0.2)
        self.play(
            FadeIn(warning_full),
            ai_model.animate.set_color(RED),
            run_time=1
        )
        # Visualize "Bounce off" / Failure to connect with diverse patients
        lines_fail = VGroup()
        for p in patients:
            l = Line(ai_model.get_center(), p.get_center(), color=RED, stroke_opacity=0.5)
            lines_fail.add(l)
        self.play(Create(lines_fail), run_time=1)
        self.play(
            lines_fail.animate.set_opacity(0),
            Wiggle(ai_model),
            run_time=2
        )
        self.wait(0.8)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.844
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
