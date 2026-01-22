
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
        # SLO 15: Preserving Autoregression: Implementing Masked Self-Attention - Part 2
        # 1. Setup Objects
        # Tokens A, B, C, D
        labels = ["A", "B", "C", "D"]
        tokens = VGroup()
        # Create token boxes
        for i, char in enumerate(labels):
            # Geometric shapes for clean 3b1b style
            box = RoundedRectangle(corner_radius=0.2, height=1.0, width=1.0, color=BLUE_D, fill_opacity=0.5, fill_color=BLACK)
            label = Text(char, font_size=36, color=WHITE)
            token = VGroup(box, label)
            # Position horizontally
            token.move_to(RIGHT * (i * 2 - 3)) 
            tokens.add(token)
        # 2. Arrows (Valid Attention)
        # A -> A (Self loop)
        p_a = tokens[0].get_top()
        arrow_aa = Arrow(
            start=p_a + UR*0.2, 
            end=p_a + UL*0.2, 
            path_arc=3, 
            color=GREEN, 
            buff=0
        ).scale(1.5)
        # B -> B (Self loop)
        p_b = tokens[1].get_top()
        arrow_bb = Arrow(
            start=p_b + UR*0.2, 
            end=p_b + UL*0.2, 
            path_arc=3, 
            color=GREEN, 
            buff=0
        ).scale(1.5)
        # B -> A (Looking back)
        arrow_ba = CurvedArrow(
            start_point=tokens[1].get_top() + UP*0.1, 
            end_point=tokens[0].get_top() + UP*0.1, 
            color=GREEN,
            angle=-PI/2
        )
        valid_connections = VGroup(arrow_aa, arrow_bb, arrow_ba)
        # 3. Invalid Arrow (Information from C trying to flow to B)
        # Dashed arrow from C to B
        p_c = tokens[2].get_top()
        invalid_arrow = DashedLine(
            start=p_c + UP*0.5,
            end=p_b + UP*0.5,
            color=RED
        ).add_tip()
        # 4. The Barrier
        # A solid wall between B and C
        barrier = Rectangle(height=4, width=0.15, color=YELLOW, fill_opacity=1, fill_color=YELLOW)
        barrier.move_to((tokens[1].get_center() + tokens[2].get_center()) / 2)
        barrier_start_pos = barrier.get_center() + UP * 5 # Start off screen
        # Labels
        prop_text = Text("Autoregressive Property", font_size=32, color=YELLOW).next_to(tokens, DOWN, buff=1.0)
        # --- Animations ---
        # Scene Duration Target: ~12.8s
        # 1. Show Sequence (2s)
        self.play(
            FadeIn(tokens, shift=UP),
            run_time=2
        )
        # 2. Show Valid Connections (3s)
        # "Prediction for current position can only attend to earlier positions"
        self.play(
            Create(arrow_aa),
            Create(arrow_ba),
            Create(arrow_bb),
            run_time=3
        )
        # 3. Attempt Invalid Connection (2s)
        # "Strictly blocking any information flowing backwards..."
        self.play(
            Create(invalid_arrow),
            run_time=2
        )
        # 4. Barrier Slams Down (1.5s)
        # Move barrier from top to position
        barrier.move_to(barrier_start_pos)
        self.add(barrier)
        self.play(
            barrier.animate.move_to((tokens[1].get_center() + tokens[2].get_center()) / 2),
            run_time=0.8,
            rate_func=rush_into
        )
        # Impact effect: Flash and break arrow
        self.play(
            Flash(barrier.get_center(), color=YELLOW, line_length=0.5),
            FadeOut(invalid_arrow),
            run_time=0.7
        )
        # 5. Label and Hold (4.3s)
        self.play(
            Write(prop_text),
            run_time=1.5
        )
        self.wait(2.8)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.812
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
