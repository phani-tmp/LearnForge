
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 2: The Transformer Proposa", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create the input nodes (representing words/tokens)
        nodes = VGroup(*[Circle(radius=0.35, color=BLUE, fill_opacity=0.5) for _ in range(5)])
        nodes.arrange(RIGHT, buff=1.2)
        # Create text labels (No Text allowed)
        rnn_label = Text("Recurrence", font_size=40, color=BLUE_B).to_edge(UP, buff=1)
        seq_label = Text("Sequential Processing", font_size=24, color=GREY).next_to(rnn_label, DOWN)
        trans_label = Text("Transformer", font_size=40, color=YELLOW).to_edge(UP, buff=1)
        att_label = Text("Self-Attention", font_size=24, color=TEAL).next_to(trans_label, DOWN)
        par_label = Text("Parallelizable", font_size=24, color=GREEN).next_to(trans_label, DOWN)
        # 1. Setup RNN Scene (0s - 1s)
        self.play(
            FadeIn(nodes, lag_ratio=0.1),
            Write(rnn_label),
            run_time=1.5
        )
        # 2. Visualize Sequential Nature (RNN) (1.5s - 6s)
        # Create arrows between nodes to show dependency
        arrows = VGroup()
        for i in range(len(nodes) - 1):
            arrow = Arrow(
                start=nodes[i].get_right(),
                end=nodes[i+1].get_left(),
                buff=0.1,
                color=BLUE_E,
                max_tip_length_to_length_ratio=0.2
            )
            arrows.add(arrow)
        self.play(FadeIn(arrows), FadeIn(seq_label), run_time=1)
        # Animate a "signal" passing through sequentially
        signal_dot = Dot(color=YELLOW, radius=0.15)
        signal_dot.move_to(nodes[0].get_center())
        self.add(signal_dot)
        # Move dot node to node
        for i in range(len(nodes) - 1):
            self.play(
                signal_dot.animate.move_to(nodes[i+1].get_center()),
                nodes[i].animate.set_fill(opacity=0.2), # Dim previous
                nodes[i+1].animate.set_fill(opacity=0.8), # Highlight current
                run_time=0.6,
                rate_func=linear
            )
        # 3. Transition to Transformer (6s - 8s)
        # Remove arrows and sequential constraints
        self.play(
            FadeOut(arrows),
            FadeOut(signal_dot),
            FadeOut(seq_label),
            ReplacementTransform(rnn_label, trans_label),
            nodes.animate.set_fill(opacity=0.5).set_color(TEAL), # Reset nodes
            run_time=1.5
        )
        # 4. Visualize Attention (8s - 12s)
        # Create all-to-all connections
        attention_lines = VGroup()
        for i in range(len(nodes)):
            for j in range(len(nodes)):
                if i != j:
                    # Create arcs to show "looking at everyone"
                    # Alternating arc direction for visual clarity
                    direction = UP if (j - i) % 2 == 0 else DOWN
                    line = Line(
                        nodes[i].get_center(),
                        nodes[j].get_center(),
                        stroke_width=2,
                        color=YELLOW,
                        stroke_opacity=0.0
                    )
                    attention_lines.add(line)
        self.play(Write(att_label), run_time=1)
        # Animate lines appearing to represent "Attention"
        # We make them visible then fade slightly
        attention_lines.set_stroke(opacity=0.3)
        self.play(
            Create(attention_lines, lag_ratio=0.05),
            run_time=3
        )
        # 5. Parallelism / Conclusion (12s - 15.28s)
        # Show that all nodes can "process" at once
        self.play(
            ReplacementTransform(att_label, par_label),
            nodes.animate.set_color(YELLOW).set_fill(opacity=1.0),
            attention_lines.animate.set_color(TEAL).set_stroke(opacity=0.1),
            run_time=1.0
        )
        # Pulse to emphasize power
        self.play(
            nodes.animate.scale(1.1),
            run_time=0.5
        )
        self.play(
            nodes.animate.scale(1/1.1),
            run_time=0.5
        )
        self.wait(1.28) # Pad to exact timing
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(15.28)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
