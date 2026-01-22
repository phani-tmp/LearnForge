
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
        # Header setup
        header = Text("SLO 7: Understanding Self-Atte", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create 3 tokens (squares) at the bottom
        tokens = VGroup(*[Square(side_length=0.8, color=WHITE, fill_opacity=0.2) for _ in range(3)])
        tokens.arrange(RIGHT, buff=2.0).to_edge(DOWN, buff=0.5)
        token_labels = VGroup(
            Text("Word 1", font_size=20).next_to(tokens[0], DOWN),
            Text("Word 2", font_size=20).next_to(tokens[1], DOWN),
            Text("Word 3", font_size=20).next_to(tokens[2], DOWN)
        )
        # Initial Input Vectors (White Arrows)
        input_vectors = VGroup(*[
            Arrow(start=t.get_center(), end=t.get_center() + UP*1.5, color=WHITE, buff=0)
            for t in tokens
        ])
        # Create Q, K, V arrows for each token
        # Q: Red (Left-ish), K: Yellow (Up), V: Blue (Right-ish)
        q_arrows = VGroup()
        k_arrows = VGroup()
        v_arrows = VGroup()
        q_labels = VGroup()
        k_labels = VGroup()
        v_labels = VGroup()
        for i, t in enumerate(tokens):
            base = t.get_center() + UP * 0.5
            # Query (Red, angled left) - Using UL (Up-Left) direction
            q = Arrow(start=base, end=base + UL * 1.5, color=RED, buff=0)
            ql = Text("Q", color=RED, font_size=20).next_to(q.get_end(), LEFT, buff=0.1)
            # Key (Yellow, straight up)
            k = Arrow(start=base, end=base + UP * 1.5, color=YELLOW, buff=0)
            kl = Text("K", color=YELLOW, font_size=20).next_to(k.get_end(), UP, buff=0.1)
            # Value (Blue, angled right) - Using UR (Up-Right) direction
            v = Arrow(start=base, end=base + UR * 1.5, color=BLUE, buff=0)
            vl = Text("V", color=BLUE, font_size=20).next_to(v.get_end(), RIGHT, buff=0.1)
            q_arrows.add(q)
            k_arrows.add(k)
            v_arrows.add(v)
            q_labels.add(ql)
            k_labels.add(kl)
            v_labels.add(vl)
        # Group all QKV for animation
        qkv_group = VGroup(q_arrows, k_arrows, v_arrows, q_labels, k_labels, v_labels)
        # ---------------------------------------------------------
        # ANIMATION PHASE 1: Inputs to QKV (0s - 4s)
        # ---------------------------------------------------------
        self.play(
            Create(tokens),
            Write(token_labels),
            GrowArrow(input_vectors[0]),
            GrowArrow(input_vectors[1]),
            GrowArrow(input_vectors[2]),
            run_time=1.5
        )
        # Morph input vectors into Q, K, V
        self.play(
            ReplacementTransform(input_vectors, qkv_group),
            run_time=2.0
        )
        # ---------------------------------------------------------
        # ANIMATION PHASE 2: Attention Scores (4s - 9s)
        # ---------------------------------------------------------
        # Focus on Word 2's Query (Q2)
        # Fade out other Qs, fade out all Vs for now
        self.play(
            q_arrows[0].animate.set_opacity(0.2), q_labels[0].animate.set_opacity(0.2),
            q_arrows[2].animate.set_opacity(0.2), q_labels[2].animate.set_opacity(0.2),
            v_arrows.animate.set_opacity(0.2), v_labels.animate.set_opacity(0.2),
            run_time=1.0
        )
        # Highlight Q2 and all Ks
        active_q = q_arrows[1] # Middle Query
        # Create lines representing dot products
        dot_lines = VGroup()
        for k in k_arrows:
            line = DashedLine(active_q.get_end(), k.get_end(), color=YELLOW)
            dot_lines.add(line)
        self.play(Create(dot_lines), run_time=1.0)
        # Create Score Bars (Softmax result)
        # Let's assume scores: High for self (
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(15.664)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
