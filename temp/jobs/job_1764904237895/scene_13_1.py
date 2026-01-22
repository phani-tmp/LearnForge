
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
        # Scene: SLO 13: Feature Importance Analysis
        # Description: Opening the 'Black Box' to reveal feature weights.
        # 1. Setup the Black Box
        # A stylized representation of an AI model: a dark square with a label.
        box_body = Square(side_length=5).set_fill(color=BLACK, opacity=1).set_stroke(WHITE, width=4)
        box_text = Text("AI MODEL", font_size=48, weight=BOLD).set_color(WHITE)
        black_box = VGroup(box_body, box_text).set_z_index(10)
        # 2. Setup the Inner Network (The "Brain")
        # A simple neural network visualization to sit behind the box.
        layer_sizes = [3, 4, 3]
        layers = VGroup()
        # Create nodes
        for i, size in enumerate(layer_sizes):
            layer = VGroup()
            for j in range(size):
                dot = Dot(radius=0.15, color=BLUE)
                layer.add(dot)
            layer.arrange(DOWN, buff=0.8)
            layers.add(layer)
        layers.arrange(RIGHT, buff=1.5)
        # Create connections (edges)
        edges = VGroup()
        for i in range(len(layers) - 1):
            for node_a in layers[i]:
                for node_b in layers[i+1]:
                    line = Line(node_a.get_center(), node_b.get_center(), stroke_width=2, color=BLUE)
                    line.set_opacity(0.4)
                    edges.add(line)
        network = VGroup(edges, layers).move_to(ORIGIN).scale(0.8)
        # 3. Setup Data Points (Features)
        # These will emerge from the network.
        feat_vitals = Text("Vitals", font_size=36, color=WHITE)
        feat_age = Text("Age", font_size=36, color=WHITE)
        feat_labs = Text("Labs", font_size=36, color=WHITE)
        feat_gen = Text("Genetics", font_size=36, color=WHITE)
        # Group them for initial positioning
        features = VGroup(feat_vitals, feat_age, feat_labs, feat_gen)
        features.move_to(ORIGIN) # Start inside
        features.set_opacity(0)
        # SECTION 1: The Black Box (0s - 3s)
        self.play(FadeIn(black_box, shift=UP), run_time=1.5)
        self.wait(0.5)
        # SECTION 2: Opening the Box (3s - 6s)
        # Split the box to reveal the network
        left_gate = VGroup(
            box_body.copy().stretch_to_fit_width(2.5).move_to(box_body.get_center() + LEFT*1.25),
            box_text.copy().set_opacity(0) # Hide text during split
        )
        right_gate = VGroup(
            box_body.copy().stretch_to_fit_width(2.5).move_to(box_body.get_center() + RIGHT*1.25),
            box_text.copy().set_opacity(0)
        )
        # We replace the original box with these two halves for the animation
        self.add(left_gate, right_gate)
        self.remove(black_box)
        self.play(
            FadeIn(network),
            left_gate.animate.shift(LEFT * 4).set_opacity(0),
            right_gate.animate.shift(RIGHT * 4).set_opacity(0),
            run_time=2.5
        )
        # SECTION 3: Features Float Out (6s - 9s)
        # Move features to distinct positions
        target_vitals = UR * 2.5
        target_age = UL * 2.5
        target_labs = DL * 2.5
        target_gen = DR * 2.5
        self.play(
            features.animate.set_opacity(1),
            feat_vitals.animate.move_to(target_vitals),
            feat_age.animate.move_to(target_age),
            feat_labs.animate.move_to(target_labs),
            feat_gen.animate.move_to(target_gen),
            run_time=2.5,
            rate_func=rate_functions.ease_out_elastic # Replaced unknown ease_out_back
        )
        # SECTION 4: Feature Importance Ranking (9s - 13.6s)
        # "Vitals" becomes large and glowing (Yellow)
        # "Age" stays medium (Blue)
        # "Labs" and "Genetics" shrink and fade (White with opacity)
        self.play(
            # Key Driver: Vitals
            feat_vitals.animate.scale(2.0).set_color(YELLOW).set_weight(BOLD),
            # Moderate Driver: Age
            feat_age.animate.scale(1.2).set_color(BLUE),
            # Low Drivers: Labs/Genetics
            feat_labs.animate.scale(0.7).set_color(WHITE).set_opacity(0.4),
            feat_gen.animate.scale(0.7).set_color(WHITE).set_opacity(0.4),
            # Dim the network to emphasize the data
            network.animate.set_opacity(0.2),
            run_time=3.0
        )
        # Add a subtle pulse to the main driver to highlight "Strongest Influence"
        self.play(
            feat_vitals.animate.scale(1.1),
            run_time=0.8,
            rate_func=rate_functions.there_and_back
        )
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.604
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
