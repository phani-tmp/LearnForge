
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 2: The Transformer Proposa", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        nodes = VGroup(*[Circle(radius=0.35, color=BLUE, fill_opacity=0.3) for _ in range(5)])
        nodes.arrange(RIGHT, buff=1.0)
        # Labels
        label_rnn = Text("Recurrence: Sequential", font_size=36, color=YELLOW).to_edge(UP)
        label_transformer = Text("Transformer: Global & Parallel", font_size=36, color=TEAL).to_edge(UP)
        # RNN Visuals: Sequential Arrows
        rnn_arrows = VGroup()
        for i in range(4):
            arrow = Arrow(
                start=nodes[i].get_top(), 
                end=nodes[i+1].get_top(), 
                path_arc=-1.0, 
                color=YELLOW, 
                buff=0.1,
                stroke_width=4
            )
            rnn_arrows.add(arrow)
        # Transformer Visuals: All-to-all connections
        attention_lines = VGroup()
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                # Connect every node to every other node
                # Use arcs for distant nodes to visualize "global" reach clearly
                if j == i + 1:
                    line = Line(nodes[i].get_center(), nodes[j].get_center(), color=TEAL)
                else:
                    line = ArcBetweenPoints(
                        nodes[i].get_center(), 
                        nodes[j].get_center(), 
                        angle=-PI/2, 
                        color=TEAL
                    )
                line.set_stroke(opacity=0.5, width=2)
                attention_lines.add(line)
        attention_lines.set_z_index(-1) # Draw lines behind nodes
        # --- ANIMATION SEQUENCE ---
        # 1. Initialize Scene
        self.play(FadeIn(nodes), Write(label_rnn), run_time=0.8)
        # 2. Demonstrate Recurrence (Sequential Processing)
        # Show information passing one by one
        for i in range(4):
            self.play(
                nodes[i].animate.set_fill(color=YELLOW, opacity=0.8),
                Create(rnn_arrows[i]),
                run_time=0.5
            )
            self.play(nodes[i].animate.set_fill(color=BLUE, opacity=0.3), run_time=0.1)
        # Highlight last node briefly
        self.play(nodes[4].animate.set_fill(color=YELLOW, opacity=0.8), run_time=0.4)
        self.play(nodes[4].animate.set_fill(color=BLUE, opacity=0.3), run_time=0.1)
        # 3. The Proposal: Replace Recurrence
        # Remove sequential arrows, switch title
        self.play(
            FadeOut(rnn_arrows),
            ReplacementTransform(label_rnn, label_transformer),
            run_time=1.0
        )
        # 4. Demonstrate Transformer (Global/Parallel Processing)
        # All connections appear simultaneously (lag_ratio=0)
        self.play(
            Create(attention_lines, lag_ratio=0), 
            nodes.animate.set_color(TEAL).set_fill(opacity=0.6),
            run_time=1.5
        )
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
