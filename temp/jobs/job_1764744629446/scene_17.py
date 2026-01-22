
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 17: Comparative Analysis: ", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup: Nodes representing tokens in a sequence
        # Using 8 nodes to represent a sentence
        nodes = VGroup(*[Circle(radius=0.2, color=WHITE, fill_opacity=0.2) for _ in range(8)])
        nodes.arrange(RIGHT, buff=0.7)
        nodes.shift(DOWN * 1.5)
        self.add(nodes)
        # --- PHASE 1: RNN (Sequential) ---
        # Text labels
        rnn_label = Text("RNN: Sequential", font_size=40, color=BLUE).to_edge(UP, buff=1)
        rnn_metric = Text("Path Length: O(n)", font_size=30, color=GRAY).next_to(rnn_label, DOWN)
        # Visuals: Sequential arrows
        arrows = VGroup()
        for i in range(7):
            arrows.add(Arrow(nodes[i].get_right(), nodes[i+1].get_left(), buff=0.1, color=BLUE, stroke_width=4, max_tip_length_to_length_ratio=0.25))
        # Animation: Show arrows appearing and text
        self.play(
            Write(rnn_label), 
            FadeIn(rnn_metric), 
            LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3), 
            run_time=2.5
        )
        # Signal propagation: A dot moving sequentially
        signal = Dot(color=YELLOW, radius=0.15).move_to(nodes[0])
        self.add(signal)
        path_coords = [n.get_center() for n in nodes]
        trace_path = VMobject().set_points_as_corners(path_coords)
        # Move dot from start to end
        self.play
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(13.048)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
