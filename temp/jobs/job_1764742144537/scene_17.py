
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 17: Architectural Comparis", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create the nodes representing sequence tokens (e.g., words)
        nodes = VGroup(*[Circle(radius=0.25, color=BLUE, fill_opacity=0.8) for _ in range(6)])
        nodes.arrange(RIGHT, buff=0.8)
        # --- RNN SETUP ---
        # Arrows connecting adjacent nodes sequentially (t -> t+1)
        rnn_arrows = VGroup()
        for i in range(len(nodes) - 1):
            arrow = Arrow(
                start=nodes[i].get_right(), 
                end=nodes[i+1].get_left(), 
                buff=0.1, 
                color=YELLOW,
                max_tip_length_to_length_ratio=0.4
            )
            rnn_arrows.add(arrow)
        rnn_title = Text("RNN: Sequential", font_size=36).to_edge(UP)
        rnn_complexity = Text("Path Length: N", font_size=28, color=YELLOW).next_to(nodes, DOWN, buff=0.5)
        # --- TRANSFORMER SETUP ---
        # Arcs connecting the first node to all others (Direct Access / Attention)
        attn_arcs = VGroup()
        for i in range(1, len(nodes)):
            # Curves upward to show connection
            arc = Line(
                nodes[0].get_top(), 
                nodes[i].get_top(), 
                path_arc=-1.5, 
                color=TEAL
            ).set_stroke(width=3)
            attn_arcs.add(arc)
        trans_title = Text("Transformer: Self-Attention", font_size=36).to_edge(UP)
        trans_complexity = Text("Path Length: 1", font_size=28, color=TEAL).next_to(nodes, DOWN, buff=0.5)
        # --- ANIMATION ---
        # 1. Show Nodes
        self.add(nodes)
        # 2. Demonstrate RNN (Sequential Propagation)
        self.play(Write(rnn_title), FadeIn(rnn_complexity), run_time=0.5)
        self.play(
            LaggedStart(*[GrowArrow(a) for a in rnn_arrows], lag_ratio=0.8),
            run_time=2.0
        )
        self.wait(0.5)
        # 3. Transition to Transformer
        self.play(
            FadeOut(rnn_arrows),
            ReplacementTransform(rnn_title, trans_title),
            ReplacementTransform(rnn_complexity, trans_complexity),
            run_time=1.0
        )
        # 4. Demonstrate Attention (Parallel/Direct Access)
        # All connections appear simultaneously
        self.play(Create(attn_arcs), run_time=1.0)
        # Highlight the direct connection from start to end (Long Range Dependency)
        self.play(Indicate(attn_arcs[-1], color=WHITE, scale_factor=1.2), run_time=1.0)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
