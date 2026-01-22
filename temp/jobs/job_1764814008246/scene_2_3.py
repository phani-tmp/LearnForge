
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
        # Create the RNN representation (The Old Way)
        # A series of repeating blocks connected by arrows
        rnn_nodes = VGroup(*[
            Square(side_length=1.2).set_fill(BLUE_E, opacity=0.8).set_stroke(BLUE_A, width=2)
            for _ in range(4)
        ])
        rnn_nodes.arrange(RIGHT, buff=1.5)
        rnn_arrows = VGroup()
        for i in range(len(rnn_nodes) - 1):
            arrow = Arrow(
                start=rnn_nodes[i].get_right(),
                end=rnn_nodes[i+1].get_left(),
                buff=0.1,
                color=GREY_B
            )
            rnn_arrows.add(arrow)
        # Add a recurrence loop to the first node to emphasize "Recurrence"
        loop_arrow = Arrow(
            start=rnn_nodes[0].get_top(),
            end=rnn_nodes[0].get_right(),
            path_arc=-1.5,
            color=GREY_B
        ).scale(0.5).next_to(rnn_nodes[0], UP, buff=0.1)
        rnn_group = VGroup(rnn_nodes, rnn_arrows, loop_arrow).move_to(ORIGIN)
        # Create the Transformer representation (The New Way)
        # A vertical stack of blocks representing layers
        trans_frame = Rectangle(height=6, width=4).set_fill(BLACK, opacity=0).set_stroke(TEAL, width=3)
        trans_blocks = VGroup(*[
            Rectangle(height=1, width=3.5).set_fill(TEAL_E, opacity=0.9).set_stroke(WHITE, width=1)
            for _ in range(4)
        ])
        trans_blocks.arrange(UP, buff=0.3)
        trans_blocks.move_to(trans_frame.get_center())
        # Add labels inside the transformer blocks
        block_labels = VGroup()
        for block in trans_blocks:
            lbl = Text("Attention", font_size=20, color=WHITE).move_to(block.get_center())
            block_labels.add(lbl)
        transformer_group = VGroup(trans_frame, trans_blocks, block_labels)
        transformer_group.move_to(ORIGIN)
        # Create Text overlays
        txt_no_rnn = Text("No Recurrence", font_size=36, color=RED).to_edge(UP, buff=2)
        txt_no_cnn = Text("No Convolutions", font_size=36, color=RED).next_to(txt_no_rnn, DOWN, buff=0.5)
        txt_attn_only = Text("Attention Only", font_size=48, color=YELLOW).next_to(transformer_group, RIGHT, buff=1)
        # --- ANIMATION SEQUENCE (Total ~15s) ---
        # 1. Introduction of the old concept (RNN)
        # Narrator: "The Transformer architecture proposes a radical shift."
        self.play(FadeIn(rnn_group, shift=UP), run_time=1.5)
        self.wait(1)
        # 2. Rejecting the old concepts
        # Narrator: "It dispenses with recurrence and convolutions entirely."
        self.play(Write(txt_no_rnn), run_time=1)
        # Dramatically shatter/fade the RNN
        self.play(
            rnn_group.animate.set_opacity(0.1).scale(0.8).to_edge(DOWN),
            FadeIn(txt_no_cnn, shift=DOWN),
            run_time=2
        )
        self.wait(1)
        # 3. Introducing the Transformer
        # Narrator: "Instead, it relies solely on a mechanism called attention..."
        # Fade out old text and faint RNN, slide in Transformer
        self.play(
            FadeOut(rnn_group),
            FadeOut(txt_no_rnn),
            FadeOut(txt_no_cnn),
            transformer_group.animate.move_to(LEFT * 2), # Position for final layout
            FadeIn(transformer_group, shift=UP),
            run_time=2.5
        )
        # 4. Highlight Attention
        # Narrator: "...to draw global dependencies between input and output."
        self.play(
            Write(txt_attn_only),
            trans_blocks.animate.set_fill(YELLOW_E, opacity=1), # Highlight blocks
            run_time=2
        )
        # Create connection lines representing global dependencies (Attention lines)
        # Visualizing "drawing dependencies"
        lines = VGroup()
        for i in range(5):
            l = Line(
                start=transformer_group.get_left() + UP * (i - 2),
                end=transformer_group.get_right() + UP * (2 - i), # Crossing lines
                color=YELLOW,
                stroke_opacity=0.5
            )
            lines.add(l)
        self.play(Create(lines), run_time=2)
        self.wait(1.78) # Padding to reach ~14.78s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.78
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
