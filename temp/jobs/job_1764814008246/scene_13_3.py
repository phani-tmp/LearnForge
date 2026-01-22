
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
        # 1. SETUP OBJECTS
        # Input Vector (Blue) - d_model = 512
        # Visualized as a horizontal bar with vertical segments
        in_w, in_h = 1.5, 0.6
        input_rect = Rectangle(width=in_w, height=in_h, fill_color=BLUE, fill_opacity=0.9, stroke_color=WHITE)
        input_lines = VGroup(*[
            Line(
                input_rect.get_corner(UL) + RIGHT * (i * in_w / 4),
                input_rect.get_corner(DL) + RIGHT * (i * in_w / 4),
                stroke_color=WHITE, stroke_width=1.5
            ) for i in range(1, 4)
        ])
        input_label = Text("d_model = 512", font_size=20).next_to(input_rect, UP, buff=0.2)
        input_group = VGroup(input_rect, input_lines, input_label).to_edge(LEFT, buff=1.0)
        # Linear Layer Matrix (Grey Box)
        # Represents the first transformation W1
        layer_w, layer_h = 2.5, 3.5
        layer_rect = Rectangle(width=layer_w, height=layer_h, fill_color=GREY_E, fill_opacity=0.8, stroke_color=GREY_A)
        layer_label = Text("Linear Layer 1", font_size=24).next_to(layer_rect, UP, buff=0.2)
        # Matrix grid lines for visual texture
        grid_lines = VGroup()
        for i in range(1, 5): # Vertical grid lines
            grid_lines.add(Line(
                layer_rect.get_corner(UL) + RIGHT * (i * layer_w / 5),
                layer_rect.get_corner(DL) + RIGHT * (i * layer_w / 5),
                color=GREY_B, stroke_opacity=0.3
            ))
        for i in range(1, 7): # Horizontal grid lines
            grid_lines.add(Line(
                layer_rect.get_corner(UL) + DOWN * (i * layer_h / 7),
                layer_rect.get_corner(UR) + DOWN * (i * layer_h / 7),
                color=GREY_B, stroke_opacity=0.3
            ))
        layer_group = VGroup(layer_rect, grid_lines, layer_label).move_to(ORIGIN)
        # Output Vector (Green) - d_ff = 2048
        # 4x wider than input to represent expansion
        out_w = in_w * 4
        output_rect_final = Rectangle(width=out_w, height=in_h, fill_color=GREEN, fill_opacity=0.9, stroke_color=WHITE)
        output_lines_final = VGroup(*[
            Line(
                output_rect_final.get_corner(UL) + RIGHT * (i * out_w / 16),
                output_rect_final.get_corner(DL) + RIGHT * (i * out_w / 16),
                stroke_color=WHITE, stroke_width=1.5
            ) for i in range(1, 16)
        ])
        output_label = Text("d_ff = 2048", font_size=20).next_to(output_rect_final, UP, buff=0.2)
        # Position the final output group on the right
        output_group_final = VGroup(output_rect_final, output_lines_final, output_label).to_edge(RIGHT, buff=0.5)
        # Intermediate object for animation (Green rect starting inside matrix)
        # Starts small (input size) then grows
        temp_rect = Rectangle(width=in_w, height=in_h, fill_color=GREEN, fill_opacity=0.9, stroke_color=WHITE).move_to(layer_rect.get_center())
        # Explanation Text
        expansion_text = Text("4x Expansion", font_size=32, color=YELLOW).next_to(layer_rect, DOWN, buff=0.5)
        # 2. ANIMATION SEQUENCE (Total ~13.5s)
        # Scene starts blank, wait briefly
        self.wait(0.5)
        # Animation 1: Introduce Input Vector (1.5s)
        self.play(FadeIn(input_group, shift=RIGHT), run_time=1.5)
        # Animation 2: Introduce Linear Layer (1.5s)
        self.play(Create(layer_group), run_time=1.5)
        # Animation 3: Input moves into Linear Layer (1.5s)
        # Vector moves to center of matrix
        self.play(
            input_group.animate.move_to(layer_rect.get_center()),
            run_time=1.5
        )
        # Animation 4: Processing Flash (0.5s)
        # Input turns green (temp_rect) and matrix flashes
        self.play(
            FadeOut(input_group),
            FadeIn(temp_rect),
            layer_rect.animate.set_stroke(color=YELLOW, width=5),
            run_time=0.5
        )
        # Animation 5: Reset Matrix Stroke (0.5s)
        self.play(layer_rect.animate.set_stroke(color=GREY_A, width=2), run_time=0.5)
        # Animation 6: Expansion / Projection (2.5s)
        # The small green rect transforms into the wide final rect at the right position
        # We only transform the rectangle first, lines add later for cleanliness
        target_rect_only = output_rect_final.copy()
        self.play(
            Transform(temp_rect, target_rect_only),
            Write(expansion_text),
            run_time=2.5
        )
        # Animation 7: Finalize Output Labels and Details (1.5s)
        # Swap the temp transform object with the real group
        self.remove(temp_rect)
        self.add(output_rect_final) 
        self.play(
            Create(output_lines_final),
            Write(output_label),
            run_time=1.5
        )
        # Animation 8: Hold for narration (3.5s)
        self.wait(3.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.508
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
