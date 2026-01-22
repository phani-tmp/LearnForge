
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
        # Create the main objects for the Feed Forward Network sub-layer
        # Positioned slightly down to allow room for vertical growth
        ff_box = Rectangle(width=5, height=1.5, color=BLUE, fill_opacity=0.2)
        ff_label = Text("Feed Forward", font_size=24, color=WHITE).move_to(ff_box)
        ff_group = VGroup(ff_box, ff_label).shift(DOWN * 1)
        # Input line coming from below (representing output from previous Attention sub-layer)
        input_start = ff_box.get_bottom() + DOWN * 1.5
        input_line = Line(start=input_start, end=ff_box.get_bottom(), color=WHITE)
        input_arrow = Arrow(start=input_line.get_end() + DOWN*0.1, end=ff_box.get_bottom(), buff=0, color=WHITE)
        # 1. Setup the scene with the Feed Forward block
        self.play(
            Create(input_line),
            Create(input_arrow),
            FadeIn(ff_group),
            run_time=2
        )
        # 2. Create the Residual Connection (The Bypass)
        # Path: Splits from input, curves around left, rejoins at top
        split_point = input_line.get_center()
        join_point = ff_box.get_top() + UP * 1
        # Define the path points for a "circuit" style connection
        p1 = split_point
        p2 = split_point + LEFT * 3.5
        p3 = join_point + LEFT * 3.5
        p4 = join_point
        residual_path = VGroup(
            Line(p1, p2, color=YELLOW),
            Line(p2, p3, color=YELLOW),
            Line(p3, p4, color=YELLOW)
        )
        # Add an arrowhead at the end
        residual_arrow = Arrow(start=p3 + RIGHT*2.5, end=p4, color=YELLOW, buff=0)
        # Animate the residual connection
        self.play(
            Create(residual_path),
            Create(residual_arrow),
            run_time=3
        )
        # 3. Create the "Add & Norm" components
        # The Plus Sign (Addition)
        plus_circle = Circle(radius=0.35, color=GREY, fill_opacity=1, fill_color=BLACK).move_to(join_point)
        plus_sign = Text("+", font_size=36, color=WHITE).move_to(plus_circle)
        add_gate = VGroup(plus_circle, plus_sign)
        # Output from Feed Forward to Addition
        ff_out_arrow = Arrow(start=ff_box.get_top(), end=add_gate.get_bottom(), buff=0.1, color=BLUE)
        # The Layer Norm Block
        ln_box = Rectangle(width=4, height=1, color=GREEN, fill_opacity=0.2)
        ln_label = Text("Layer Norm", font_size=20, color=WHITE).move_to(ln_box)
        ln_group = VGroup(ln_box, ln_label).move_to(add_gate.get_top() + UP * 1)
        # Arrow from Add to Norm
        add_to_ln_arrow = Arrow(start=add_gate.get_top(), end=ln_group.get_bottom(), buff=0.1, color=WHITE)
        # Animate the Add and Norm appearing
        self.play(
            FadeIn(add_gate),
            GrowArrow(ff_out_arrow),
            run_time=1.5
        )
        self.play(
            Create(add_to_ln_arrow),
            FadeIn(ln_group),
            run_time=2
        )
        self.wait(1)
        # 4. Zoom out / Consolidate logic
        # Group the entire structure created so far
        full_layer_contents = VGroup(
            input_line, input_arrow, ff_group, 
            residual_path, residual_arrow, 
            ff_out_arrow, add_gate, add_to_ln_arrow, ln_group
        )
        # Create a bounding box representing the "Encoder Layer"
        layer_boundary = Rectangle(
            width=8, height=7, color=WHITE, stroke_opacity=0.5
        ).move_to(full_layer_contents.get_center())
        layer_label = Text("Encoder Layer i", font_size=24, color=GREY).next_to(layer_boundary, UP, buff=0.1)
        full_layer_group = VGroup(layer_boundary, full_layer_contents, layer_label)
        # Scale down and move to show it's part of a stack
        self.play(
            Create(layer_boundary),
            Write(layer_label),
            run_time=2
        )
        # Create the "Next Layer" placeholder
        next_layer_box = Rectangle(width=8, height=1, color=GREY, fill_opacity=0.1).next_to(layer_boundary, UP, buff=0.5)
        next_layer_text = Text("Encoder Layer i+1", font_size=24).move_to(next_layer_box)
        next_layer = VGroup(next_layer_box, next_layer_text)
        # Arrow connecting them
        stack_arrow = Arrow(start=layer_boundary.get_top(), end=next_layer_box.get_bottom(), buff=0.1, color=WHITE)
        # Transform view: Zoom out effect
        target_group = full_layer_group.generate_target()
        target_group.scale(0.6).to_edge(DOWN)
        self.play(
            MoveToTarget(full_layer_group),
            FadeIn(next_layer.scale(0.6).next_to(target_group, UP, buff=0.5)),
            GrowArrow(stack_arrow),
            run_time=4
        )
        # Final pause to fill time
        self.wait(0.912)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.412
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
