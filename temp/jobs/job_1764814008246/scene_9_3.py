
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
        # ----------------
        # Colors for Q, K, V
        col_q = RED
        col_k = GREEN
        col_v = BLUE
        # --- INPUTS (Left Side) ---
        # Create vectors representing the initial Query, Key, Value
        in_q = Rectangle(height=0.8, width=0.4, fill_opacity=0.5, color=col_q)
        in_k = Rectangle(height=0.8, width=0.4, fill_opacity=0.5, color=col_k)
        in_v = Rectangle(height=0.8, width=0.4, fill_opacity=0.5, color=col_v)
        in_label_q = Text("Q", font_size=24).move_to(in_q)
        in_label_k = Text("K", font_size=24).move_to(in_k)
        in_label_v = Text("V", font_size=24).move_to(in_v)
        input_group = VGroup(
            VGroup(in_q, in_label_q),
            VGroup(in_k, in_label_k),
            VGroup(in_v, in_label_v)
        ).arrange(DOWN, buff=0.5).to_edge(LEFT, buff=1.0)
        # Label for the input section
        input_text = Text("Input Vectors", font_size=20, color=GREY).next_to(input_group, UP)
        # --- WEIGHT MATRICES (Middle) ---
        # We need 3 Heads, each with W_Q, W_K, W_V
        # Grid: 3 Rows (Heads) x 3 Cols (Q, K, V weights)
        weights = VGroup()
        heads_labels = VGroup()
        # Spacing parameters
        h_buff = 0.4
        v_buff = 1.2
        for i in range(3): # 3 Heads
            # Create weights for this head
            # W_Q
            wq = Square(side_length=0.6, color=col_q, fill_opacity=0.2)
            lbl_wq = Text(f"W_Q{i+1}", font_size=16).move_to(wq)
            g_wq = VGroup(wq, lbl_wq)
            # W_K
            wk = Square(side_length=0.6, color=col_k, fill_opacity=0.2)
            lbl_wk = Text(f"W_K{i+1}", font_size=16).move_to(wk)
            g_wk = VGroup(wk, lbl_wk)
            # W_V
            wv = Square(side_length=0.6, color=col_v, fill_opacity=0.2)
            lbl_wv = Text(f"W_V{i+1}", font_size=16).move_to(wv)
            g_wv = VGroup(wv, lbl_wv)
            # Group for this head row
            head_row = VGroup(g_wq, g_wk, g_wv).arrange(RIGHT, buff=h_buff)
            # Add Head Label
            h_lbl = Text(f"Head {i+1}", font_size=18, color=GREY_B).next_to(head_row, UP, buff=0.1)
            heads_labels.add(h_lbl)
            weights.add(head_row)
        weights.arrange(DOWN, buff=v_buff).move_to(ORIGIN)
        heads_labels.move_to(weights).shift(UP * 0.5) # Re-align labels slightly
        # Adjust labels positions manually after grouping
        for i, label in enumerate(heads_labels):
            label.next_to(weights[i], UP, buff=0.1)
        # --- OUTPUTS (Right Side) ---
        # Smaller vectors resulting from the projection
        outputs = VGroup()
        for i in range(3): # 3 Heads
            # Output Q, K, V for this head
            out_q = Rectangle(height=0.5, width=0.2, fill_opacity=0.8, color=col_q)
            out_k = Rectangle(height=0.5, width=0.2, fill_opacity=0.8, color=col_k)
            out_v = Rectangle(height=0.5, width=0.2, fill_opacity=0.8, color=col_v)
            row_out = VGroup(out_q, out_k, out_v).arrange(RIGHT, buff=0.8) # Match weight spacing roughly
            outputs.add(row_out)
        # Align outputs with weights
        for i in range(3):
            outputs[i].next_to(weights[i], RIGHT, buff=2.0)
            # Align individual elements with their source weights
            outputs[i][0].match_y(weights[i][0])
            outputs[i][1].match_y(weights[i][1])
            outputs[i][2].match_y(weights[i][2])
        output_text = Text("Projected Q, K, V", font_size=20, color=GREY).next_to(outputs, UP)
        # 2. ANIMATION SEQUENCE
        # ---------------------
        # A. Intro Inputs (2s)
        self.play(
            FadeIn(input_group, shift=RIGHT),
            Write(input_text),
            run_time=1.5
        )
        self.wait(0.5)
        # B. Branching Lines & Weights Appearing (4.5s)
        # Create connection lines dynamically
        connections_in = VGroup()
        # Logic: Input Q connects to all W_Q squares, etc.
        for head_idx in range(3):
            # Line Q -> W_Q
            l_q = Line(
                start=input_group[0].get_right(), 
                end=weights[head_idx][0].get_left(), 
                color=col_q, 
                stroke_width=2,
                stroke_opacity=0.5
            )
            # Line K -> W_K
            l_k = Line(
                start=input_group[1].get_right(), 
                end=weights[head_idx][1].get_left(), 
                color=col_k, 
                stroke_width=2,
                stroke_opacity=0.5
            )
            # Line V -> W_V
            l_v = Line(
                start=input_group[2].get_right(), 
                end=weights[head_idx][2].get_left(), 
                color=col_v, 
                stroke_width=2,
                stroke_opacity=0.5
            )
            connections_in.add(l_q, l_k, l_v)
        self.play(
            Create(connections_in, lag_ratio=0.1),
            FadeIn(weights, shift=LEFT),
            FadeIn(heads_labels),
            run_time=4.0
        )
        # C. Processing / Transformation (3s)
        # Animate the squares pulsing or lighting up to show "learning/projection"
        self.play(
            weights.animate.scale(1.1),
            run_time=0.5
        )
        self.play(
            weights.animate.scale(1/1.1),
            run_time=0.5
        )
        # Create outgoing lines
        connections_out = VGroup()
        for head_idx in range(3):
            for type_idx in range(3): # Q, K, V
                l = Arrow(
                    start=weights[head_idx][type_idx].get_right(),
                    end=outputs[head_idx][type_idx].get_left(),
                    color=weights[head_idx][type_idx][0].get_color(),
                    buff=0.1,
                    stroke_width=2,
                    max_tip_length_to_length_ratio=0.15
                )
                connections_out.add(l)
        # D. Output Reveal (4s)
        self.play(
            GrowArrow(connections_out[0]),
            GrowArrow(connections_out[1]),
            GrowArrow(connections_out[2]),
            GrowArrow(connections_out[3]),
            GrowArrow(connections_out[4]),
            GrowArrow(connections_out[5]),
            GrowArrow(connections_out[6]),
            GrowArrow(connections_out[7]),
            GrowArrow(connections_out[8]),
            run_time=2.0
        )
        self.play(
            FadeIn(outputs, shift=LEFT),
            Write(output_text),
            run_time=1.5
        )
        # Final pause to fill time
        self.wait(0.6)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.628
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
