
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
        # Setup Biological Neuron (Left Side)
        soma = Circle(radius=0.7, color=BLUE, fill_opacity=0.5).move_to(LEFT * 4)
        nucleus = Circle(radius=0.25, color=WHITE, fill_opacity=0.8).move_to(soma.get_center())
        # Create Dendrites (Input branches)
        dendrite_1 = Line(soma.get_left() + UP*0.2, soma.get_left() + UP*1.5 + LEFT*1.5, color=BLUE_E, stroke_width=4)
        dendrite_2 = Line(soma.get_left(), soma.get_left() + LEFT*1.8, color=BLUE_E, stroke_width=4)
        dendrite_3 = Line(soma.get_left() + DOWN*0.2, soma.get_left() + DOWN*1.5 + LEFT*1.5, color=BLUE_E, stroke_width=4)
        # Create Axon (Output branch)
        axon = Line(soma.get_right(), soma.get_right() + RIGHT*1.5, color=BLUE_E, stroke_width=4)
        # Group Biological parts
        bio_neuron = VGroup(soma, nucleus, dendrite_1, dendrite_2, dendrite_3, axon)
        bio_label = Text("Biological Neuron", font_size=24, color=BLUE).next_to(soma, UP, buff=1.0)
        # Setup Artificial Node (Right Side) placeholders
        # Inputs positioned vertically
        x1 = Text("x₁", font_size=40).move_to(RIGHT * 1 + UP * 1.5)
        x2 = Text("x₂", font_size=40).move_to(RIGHT * 1)
        x3 = Text("x₃", font_size=40).move_to(RIGHT * 1 + DOWN * 1.5)
        input_group = VGroup(x1, x2, x3)
        # Central Artificial Node
        artificial_node = Circle(radius=0.7, color=TEAL, fill_opacity=0.5).move_to(RIGHT * 4.5)
        node_label = Text("Artificial Node", font_size=24, color=TEAL).next_to(artificial_node, UP, buff=1.0)
        # Connections from inputs to node
        conn_1 = Line(x1.get_right(), artificial_node.get_left(), color=WHITE)
        conn_2 = Line(x2.get_right(), artificial_node.get_left(), color=WHITE)
        conn_3 = Line(x3.get_right(), artificial_node.get_left(), color=WHITE)
        connections = VGroup(conn_1, conn_2, conn_3)
        # Visual Separator
        separator = Line(UP * 3.5, DOWN * 3.5, color=GREY).move_to(ORIGIN)
        # Animation Sequence
        # 1. Setup Scene (Split Screen)
        self.play(
            FadeIn(bio_neuron),
            Write(bio_label),
            Create(separator),
            run_time=2
        )
        self.wait(0.5)
        # 2. Highlight Dendrites (Narration: "dendrites are replaced by input values")
        self.play(
            dendrite_1.animate.set_color(YELLOW),
            dendrite_2.animate.set_color(YELLOW),
            dendrite_3.animate.set_color(YELLOW),
            run_time=1
        )
        # 3. Morph Dendrites to Math Variables
        # Create copies for the transformation to preserve the original image briefly or just transform
        d1_copy = dendrite_1.copy()
        d2_copy = dendrite_2.copy()
        d3_copy = dendrite_3.copy()
        # We keep the bio neuron on screen, but transform copies of dendrites to the right
        self.play(
            ReplacementTransform(d1_copy, x1),
            ReplacementTransform(d2_copy, x2),
            ReplacementTransform(d3_copy, x3),
            # Return original dendrites to blue to show they are distinct entities now
            dendrite_1.animate.set_color(BLUE_E),
            dendrite_2.animate.set_color(BLUE_E),
            dendrite_3.animate.set_color(BLUE_E),
            run_time=3
        )
        # 4. Build the rest of the Artificial Node
        self.play(
            Create(connections),
            FadeIn(artificial_node),
            Write(node_label),
            run_time=2
        )
        # 5. Contextual Text (Narration: "representing data features...")
        feature_text = Text("Data Features\n(e.g., Pixels)", font_size=20, color=YELLOW).next_to(input_group, DOWN, buff=0.5)
        self.play(Write(feature_text), run_time=1.5)
        # 6. Final Pause
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.068
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
