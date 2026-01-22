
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
        # 1. Setup Text: "The bank of the river"
        # Focusing on "bank" as the Query token
        t1 = Text("The", font_size=36)
        t2 = Text("bank", font_size=36, weight=BOLD)
        t3 = Text("of", font_size=36)
        t4 = Text("the", font_size=36)
        t5 = Text("river", font_size=36)
        # Arrange and position sentence
        sentence = VGroup(t1, t2, t3, t4, t5).arrange(RIGHT, buff=0.7).to_edge(DOWN, buff=1.5)
        # Color coding: Query (Blue), Keys (Teal)
        t2.set_color(BLUE) 
        t1.set_color(TEAL)
        t5.set_color(TEAL)
        # Animate sentence appearance
        self.play(Write(sentence), run_time=1.5)
        self.wait(0.5)
        # 2. Setup Vectors (Query and Keys)
        # Query Vector (Blue) rising from "bank"
        q_start = t2.get_top() + UP * 0.2
        q_end = q_start + UP * 1.5
        q_vec = Arrow(start=q_start, end=q_end, color=BLUE, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.15)
        q_label = Text("Query", color=BLUE, font_size=24).next_to(q_vec, UP, buff=0.1)
        # Key Vectors (Teal) rising from "The" and "river"
        # Key 1: "The"
        k1_start = t1.get_top() + UP * 0.2
        k1_end = k1_start + UP * 1.5
        k1_vec = Arrow(start=k1_start, end=k1_end, color=TEAL, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.15)
        k1_label = Text("Key", color=TEAL, font_size=24).next_to(k1_vec, UP, buff=0.1)
        # Key 2: "river"
        k2_start = t5.get_top() + UP * 0.2
        k2_end = k2_start + UP * 1.5
        k2_vec = Arrow(start=k2_start, end=k2_end, color=TEAL, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.15)
        k2_label = Text("Key", color=TEAL, font_size=24).next_to(k2_vec, UP, buff=0.1)
        # Animate Vectors appearing
        self.play(GrowArrow(q_vec), FadeIn(q_label), run_time=0.8)
        self.play(
            GrowArrow(k1_vec), FadeIn(k1_label),
            GrowArrow(k2_vec), FadeIn(k2_label),
            run_time=0.8
        )
        # 3. The "Searchlight" / Dot Product Action
        # Visualizing the comparison mechanism
        # Lines representing the dot product calculation
        conn_1 = Line(q_vec.get_end(), k1_vec.get_end(), color=WHITE, stroke_width=2).set_opacity(0.5)
        conn_2 = Line(q_vec.get_end(), k2_vec.get_end(), color=WHITE, stroke_width=2).set_opacity(0.5)
        # Searchlight beam effect: A semi-transparent triangle sweeping across
        beam_color = YELLOW
        beam_opacity = 0.3
        # Beam targeting "The"
        beam_shape_1 = Polygon(
            q_vec.get_end(), 
            k1_vec.get_end() + LEFT*0.3, 
            k1_vec.get_end() + RIGHT*0.3, 
            color=beam_color, fill_opacity=beam_opacity, stroke_width=0
        )
        # Beam targeting "river"
        beam_shape_2 = Polygon(
            q_vec.get_end(), 
            k2_vec.get_end() + LEFT*0.3, 
            k2_vec.get_end() + RIGHT*0.3, 
            color=beam_color, fill_opacity=beam_opacity, stroke_width=0
        )
        # Animate the scan
        # Narration: "The mechanism compares the Query against all Keys..."
        self.play(
            FadeIn(beam_shape_1),
            Create(conn_1),
            run_time=1.0
        )
        # Scan moves to the next key
        self.play(
            Transform(beam_shape_1, beam_shape_2),
            Create(conn_2),
            run_time=1.0
        )
        # Beam fades, leaving calculation lines
        self.play(FadeOut(beam_shape_1), run_time=0.5)
        # 4. Result: Weighing the connections
        # Narration: "...signaling a strong relationship between the words."
        # Define the "High Match" style (Strong, Glowing Yellow)
        conn_2_strong = Line(q_vec.get_end(), k2_vec.get_end(), color=YELLOW, stroke_width=6)
        conn_2_glow = Line(q_vec.get_end(), k2_vec.get_end(), color=YELLOW, stroke_width=20, stroke_opacity=0.3)
        # Define the "Low Match" style (Weak, Dim Grey)
        conn_1_weak = Line(q_vec.get_end(), k1_vec.get_end(), color=GREY, stroke_width=1, stroke_opacity=0.3)
        # Labels for the scores
        score_high = Text("High Match", color=YELLOW, font_size=20, weight=BOLD).next_to(conn_2_strong.get_center(), UP, buff=0.1)
        score_low = Text("Low Match", color=GREY, font_size=20).next_to(conn_1_weak.get_center(), UP, buff=0.1)
        # Transform the neutral lines into weighted lines
        self.play(
            ReplacementTransform(conn_2, VGroup(conn_2_strong, conn_2_glow)),
            ReplacementTransform(conn_1, conn_1_weak),
            run_time=2.0
        )
        # Show labels
        self.play(
            Write(score_high),
            Write(score_low),
            run_time=1.5
        )
        # Final emphasis: Pulse the strong connection
        self.play(
            conn_2_glow.animate.set_stroke(opacity=0.6, width=25),
            run_time=1.0, 
            rate_func=there_and_back
        )
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.02
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
