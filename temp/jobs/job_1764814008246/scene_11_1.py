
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
        # Create a stack of N grey blocks representing Encoder Layers
        layers = VGroup()
        num_layers = 6
        for i in range(num_layers):
            layer = Rectangle(height=0.5, width=3, color=GREY, fill_opacity=0.5)
            layers.add(layer)
        # Arrange them vertically
        layers.arrange(UP, buff=0.1)
        # Create label for the stack
        brace = Line(
            start=layers.get_corner(UR) + RIGHT * 0.2,
            end=layers.get_corner(DR) + RIGHT * 0.2,
            color=WHITE
        )
        n_label = Text("N x Layers", font_size=24, color=WHITE)
        n_label.next_to(brace, RIGHT)
        stack_group = VGroup(layers, brace, n_label)
        stack_group.move_to(ORIGIN)
        # Animation 1: Show the stack (Approx 0s - 5s)
        self.play(
            Create(layers),
            Create(brace),
            Write(n_label),
            run_time=3
        )
        self.wait(2)
        # Prepare for Zoom
        # We will focus on the 4th layer (index 3)
        target_layer = layers[3]
        # Group everything else to fade out
        other_objects = VGroup()
        for i, mob in enumerate(layers):
            if i != 3:
                other_objects.add(mob)
        other_objects.add(brace, n_label)
        # Define the zoomed-in view (Large Encoder Layer)
        zoomed_frame = Rectangle(height=6, width=5, color=GREY, fill_opacity=0.2)
        zoomed_frame.move_to(ORIGIN)
        zoomed_label = Text("Encoder Layer", font_size=32, color=GREY_A)
        zoomed_label.next_to(zoomed_frame, UP)
        # Animation 2: Zoom into one layer (Approx 5s - 10s)
        self.play(
            FadeOut(other_objects),
            ReplacementTransform(target_layer, zoomed_frame),
            FadeIn(zoomed_label),
            run_time=3
        )
        self.wait(2)
        # Prepare internal structure (Sub-layers)
        # Bottom: Multi-Head Attention
        attn_box = Rectangle(height=2, width=4, color=TEAL, fill_opacity=0.8)
        attn_label = Text("Multi-Head\nAttention", font_size=24, color=WHITE)
        attn_label.move_to(attn_box.get_center())
        attn_group = VGroup(attn_box, attn_label)
        # Top: Feed Forward
        ff_box = Rectangle(height=2, width=4, color=BLUE, fill_opacity=0.8)
        ff_label = Text("Feed Forward", font_size=24, color=WHITE)
        ff_label.move_to(ff_box.get_center())
        ff_group = VGroup(ff_box, ff_label)
        # Position them inside the zoomed frame
        # We arrange them vertically within the frame
        # Feed Forward on top, Attention on bottom
        ff_group.move_to(zoomed_frame.get_center() + UP * 1.3)
        attn_group.move_to(zoomed_frame.get_center() + DOWN * 1.3)
        # Animation 3: Reveal internal structure (Approx 10s - 16.3s)
        self.play(
            FadeIn(attn_group, shift=UP),
            run_time=2
        )
        self.play(
            FadeIn(ff_group, shift=DOWN),
            run_time=2
        )
        # Final hold to reach ~16.3s
        self.wait(2.3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.316000000000003
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
