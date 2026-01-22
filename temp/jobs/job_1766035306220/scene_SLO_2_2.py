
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
        # Scene 2: DeepSeek-V3 MLA: Low-Rank Joint Compression Mechanism - Part 2
        # 1. Setup Objects
        # Input Hidden State Node (h_t)
        input_circle = Circle(radius=0.6, color=WHITE, fill_opacity=0.1).set_stroke(width=5)
        input_text = Text("h_t", font="Arial", font_size=32).move_to(input_circle)
        input_node = VGroup(input_circle, input_text).to_edge(LEFT, buff=1.5)
        # Glow effect for input (simulated with a layered circle)
        input_glow = input_circle.copy().set_stroke(color=YELLOW, width=10, opacity=0.5)
        # MLA Processing Block (Initial View)
        mla_frame = Rectangle(height=5, width=8, color=BLUE_E).set_fill(BLACK, 0.8)
        mla_frame.move_to(RIGHT * 1.5)
        mla_label = Text("MLA Architecture", font="Arial", font_size=36, color=BLUE).next_to(mla_frame, UP)
        # Connection Path
        path_line = Line(input_node.get_right(), mla_frame.get_left(), color=GREY)
        path_arrow = Arrow(input_node.get_right(), mla_frame.get_left(), color=YELLOW, buff=0.1)
        # 2. Schematic / Blueprint Internal View Objects
        # Representation of High-Dimension Input Vector inside MLA
        schematic_input_rect = Rectangle(height=4, width=0.5, color=TEAL, fill_opacity=0.5)
        schematic_input_rect.move_to(mla_frame.get_left() + RIGHT * 1.5)
        schematic_input_label = Text("Input State", font="Arial", font_size=20, color=TEAL).next_to(schematic_input_rect, UP)
        # Representation of Low-Rank Latent Vector (Compressed)
        schematic_latent_rect = Rectangle(height=1.5, width=0.5, color=YELLOW, fill_opacity=0.8)
        schematic_latent_rect.move_to(mla_frame.get_center() + RIGHT * 1.0)
        schematic_latent_label = Text("c_KV", font="Arial", font_size=20, color=YELLOW).next_to(schematic_latent_rect, UP)
        schematic_sublabel = Text("(Compressed)", font="Arial", font_size=16, color=GREY).next_to(schematic_latent_rect, DOWN)
        # "Circuit" lines connecting High-Dim to Low-Dim (Compression)
        # Drawing lines from top/bottom of input to top/bottom of latent to show "squeezing"
        compression_lines = VGroup()
        for i in range(5):
            start_y = 2 - i * 1.0  # Distributed along input height
            end_y = 0.75 - i * 0.375 # Distributed along latent height
            # Create start and end points relative to the rects
            p1 = schematic_input_rect.get_center() + RIGHT * 0.25 + UP * (2 - i*1.0) # Approx vertical distribution
            # Actually let's just use the corners and edges for cleaner look
            p_start = schematic_input_rect.get_right() + UP * (1.5 - i * 0.75)
            p_end = schematic_latent_rect.get_left() + UP * (0.5 - i * 0.25)
            line = Line(p_start, p_end, color=BLUE_C, stroke_width=2)
            compression_lines.add(line)
        # Label for the mechanism
        mechanism_label = Text("Low-Rank Joint Compression", font="Arial", font_size=28, color=WHITE)
        mechanism_label.move_to(mla_frame.get_bottom() + UP * 0.8)
        # Grouping for blueprint
        blueprint_group = VGroup(
            schematic_input_rect, 
            schematic_input_label,
            schematic_latent_rect, 
            schematic_latent_label,
            schematic_sublabel,
            compression_lines,
            mechanism_label
        )
        # 3. Animation Sequence
        # Start with clear screen
        self.clear()
        # Animation 1: Introduce Input Node (0s - 3s)
        self.play(FadeIn(input_node), run_time=1.5)
        self.play(FadeIn(input_glow), run_time=1)
        self.play(FadeOut(input_glow), run_time=0.5)
        # Animation 2: Path to MLA (3s - 6s)
        self.play(
            Create(path_arrow),
            FadeIn(mla_frame),
            Write(mla_label),
            run_time=2.5
        )
        self.wait(0.5)
        # Animation 3: Shift to Blueprint View (6s - 12s)
        # Fade out the simple arrow, move input node slightly to integrate into schematic
        self.play(
            FadeOut(path_arrow),
            input_node.animate.scale(0.8).next_to(mla_frame, LEFT, buff=0.5),
            mla_frame.animate.set_stroke(opacity=0.3), # Dim the container
            run_time=2
        )
        # Draw the internal compression mechanism
        self.play(
            Create(schematic_input_rect),
            Write(schematic_input_label),
            run_time=1.5
        )
        self.play(
            Create(compression_lines),
            run_time=1.5
        )
        self.play(
            ReplacementTransform(compression_lines.copy(), schematic_latent_rect), # Flow effect
            Write(schematic_latent_label),
            Write(schematic_sublabel),
            run_time=1.5
        )
        # Animation 4: Emphasize the Innovation (12s - 16.6s)
        # Highlight the text and the compressed vector
        self.play(Write(mechanism_label), run_time=1.5)
        # Pulse the latent vector to show it holds the compressed info
        self.play(
            schematic_latent_rect.animate.set_color(WHITE).scale(1.1),
            run_time=0.5
        )
        self.play(
            schematic_latent_rect.animate.set_color(YELLOW).scale(1/1.1),
            run_time=0.5
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.604
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
