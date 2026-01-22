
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
        # Create the initial single "Encoder" block
        initial_box = Rectangle(height=6, width=4, color=BLUE, fill_opacity=0.5)
        initial_label = Text("ENCODER", font_size=48, color=WHITE)
        initial_group = VGroup(initial_box, initial_label)
        initial_group.move_to(ORIGIN)
        # Create the target stack of 6 layers
        stack_group = VGroup()
        for i in range(6):
            # Creating 6 identical layers
            layer_box = Rectangle(height=0.9, width=4, color=BLUE, fill_opacity=0.5)
            # Numbering from bottom (1) to top (6)
            layer_text = Text(str(i + 1), font_size=24, color=WHITE)
            layer = VGroup(layer_box, layer_text)
            stack_group.add(layer)
        # Arrange the stack vertically
        stack_group.arrange(UP, buff=0.1)
        stack_group.move_to(ORIGIN)
        # Create the label "Nx = 6"
        # Using a Line to simulate a bracket/indicator next to the stack
        bracket_line = Line(
            start=stack_group.get_corner(UR) + RIGHT * 0.2,
            end=stack_group.get_corner(DR) + RIGHT * 0.2,
            color=WHITE
        )
        nx_label = Text("Nx = 6", font_size=36, color=YELLOW)
        nx_label.next_to(bracket_line, RIGHT, buff=0.2)
        label_group = VGroup(bracket_line, nx_label)
        # Create the flow arrow
        flow_arrow = Arrow(
            start=stack_group.get_bottom() + DOWN * 0.5,
            end=stack_group.get_top() + UP * 0.5,
            color=YELLOW,
            buff=0,
            max_tip_length_to_length_ratio=0.15
        )
        # --- ANIMATION SEQUENCE (Total approx 11.3s) ---
        # 1. Setup: Show the single block (1.0s)
        self.play(FadeIn(initial_group), run_time=1.0)
        self.wait(0.5)
        # 2. Transform: Split into stack (3.5s)
        # Narration: "The encoder is not just a single processing block. It is actually a stack..."
        self.play(
            ReplacementTransform(initial_group, stack_group),
            run_time=3.5
        )
        # 3. Labeling: Show Nx = 6 (2.0s)
        # Narration: "...of six identical layers sitting on top of each other..."
        self.play(
            Create(bracket_line),
            Write(nx_label),
            run_time=2.0
        )
        # 4. Flow: Arrow moves up and layers light up (4.0s)
        # Narration: "...where the output of one feeds directly into the next."
        self.play(Create(flow_arrow), run_time=1.5)
        # Sequential highlight of layers to emphasize flow
        for layer in stack_group:
            self.play(
                layer[0].animate.set_color(YELLOW), # Highlight box
                run_time=0.2
            )
            self.play(
                layer[0].animate.set_color(BLUE), # Return to blue
                run_time=0.2
            )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.324
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
