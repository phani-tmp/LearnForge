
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
        # Setup the scene elements
        # 1. Input Data (Normalized tokens)
        # Representing 3 tokens (positions) as vertical vectors (rectangles)
        token_spacing = 2.0
        tokens = VGroup()
        for i in range(3):
            # Create a "vector" representation
            vec = Rectangle(height=1.0, width=0.3, fill_color=BLUE, fill_opacity=0.8, stroke_color=WHITE, stroke_width=2)
            tokens.add(vec)
        tokens.arrange(DOWN, buff=token_spacing)
        tokens.move_to(LEFT * 6)
        # 2. Feed Forward Structure
        # A large container
        ffn_frame = Rectangle(height=7.5, width=10, color=GREY, stroke_opacity=0.5)
        ffn_label = Text("Feed Forward Network", font_size=36, color=WHITE).next_to(ffn_frame, UP)
        # 3. Parallel Pipes (Position-wise processing)
        pipes = VGroup()
        for i in range(3):
            # Each pipe corresponds to a token position
            pipe_border = Rectangle(height=1.8, width=9, color=GREY_B, stroke_opacity=0.3)
            pipe_border.move_to(tokens[i].get_center() + RIGHT * 5) # Align Y with tokens, shift X to center
            pipes.add(pipe_border)
        # Grouping for clean animation
        scene_layout = VGroup(ffn_frame, ffn_label, pipes)
        # ANIMATION SEQUENCE
        # 0s - 3s: Intro layout and data entry
        # "The data then flows into the second sub-layer..."
        self.play(
            FadeIn(ffn_frame),
            Write(ffn_label),
            Create(pipes),
            FadeIn(tokens),
            run_time=2
        )
        # Move tokens into the start of the pipes
        target_entry_x = pipes[0].get_left()[0] + 1.0
        self.play(
            tokens.animate.move_to([target_entry_x, 0, 0], coor_mask=[1, 0, 0]), # Move X only, keep Y alignment
            run_time=1.5,
            rate_func=smooth
        )
        # 3s - 8s: Expansion (Linear 1)
        # "It consists of two linear transformations..."
        # "...expanding..."
        # Visual: Tokens get wider (increasing dimensionality)
        expanded_tokens = VGroup()
        labels_linear1 = VGroup()
        for i in range(3):
            # Create the expanded shape target
            wide_token = Rectangle(height=1.0, width=2.0, fill_color=TEAL, fill_opacity=0.8, stroke_color=WHITE)
            wide_token.move_to(pipes[i].get_center() + LEFT * 2) # Position in first third of pipe
            expanded_tokens.add(wide_token)
            if i == 0: # Label only the top one to reduce clutter
                l1 = Text("Linear: Expand", font_size=20, color=TEAL).next_to(wide_token, UP, buff=0.1)
                labels_linear1.add(l1)
        self.play(
            Transform(tokens, expanded_tokens),
            FadeIn(labels_linear1),
            run_time=2.5
        )
        self.wait(0.5)
        # 8s - 13s: Activation (ReLU) and Compression
        # "...with a ReLU activation in between..."
        # Visual: Flash bright color
        self.play(
            tokens.animate.set_fill(YELLOW, opacity=1).set_stroke(color=YELLOW),
            FadeOut(labels_linear1),
            run_time=0.5
        )
        relu_label = Text("ReLU", font_size=24, color=YELLOW).next_to(tokens[0], UP, buff=0.1)
        self.play(FadeIn(relu_label), run_time=0.5)
        # Settle back to a processed color
        self.play(
            tokens.animate.set_fill(GREEN, opacity=0.8).set_stroke(color=WHITE),
            run_time=0.5
        )
        # "...and then compressing the data dimensions."
        # Visual: Shrink back to original width
        compressed_tokens = VGroup()
        labels_linear2 = VGroup()
        for i in range(3):
            # Create the compressed shape target (back to original width)
            thin_token = Rectangle(height=1.0, width=0.3, fill_color=BLUE_D, fill_opacity=0.8, stroke_color=WHITE)
            thin_token.move_to(pipes[i].get_right() + LEFT * 1.5) # Position near end of pipe
            compressed_tokens.add(thin_token)
            if i == 0:
                l2 = Text("Linear: Compress", font_size=20, color=BLUE_D).next_to(thin_token, UP, buff=0.1)
                labels_linear2.add(l2)
        self.play(
            Transform(tokens, compressed_tokens),
            ReplacementTransform(relu_label, labels_linear2),
            run_time=2.5
        )
        # 13s - 17.5s: Exit
        # Data flows out
        exit_target = RIGHT * 7
        self.play(
            tokens.animate.move_to([exit_target[0], 0, 0], coor_mask=[1, 0, 0]),
            FadeOut(labels_linear2),
            run_time=2
        )
        self.play(
            FadeOut(tokens),
            FadeOut(scene_layout),
            run_time=2
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.54
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
