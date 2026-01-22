
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Contrast the limitations of se", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup: RNN (Sequential) Visualization
        rnn_text = Text("RNN: Sequential & Slow", font_size=36, color=BLUE).to_edge(UP)
        rnn_nodes = VGroup(*[Square(side_length=1, color=BLUE) for _ in range(5)]).arrange(RIGHT, buff=0.5)
        self.play(Write(rnn_text), Create(rnn_nodes), run_time=1)
        # 2. Animation: The slow, step-by-step processing
        # An arrow moves through nodes one by one, turning RED to show fatigue/limitation
        signal = Arrow(start=LEFT, end=RIGHT, color=WHITE).scale(0.5).next_to(rnn_nodes[0], LEFT)
        for i, node in enumerate(rnn_nodes):
            # Move to next node
            if i == 4:
                # Final step turns red to symbolize information bottleneck/loss
                self.play(
                    signal.animate.move_to(node.get_center()).set_color(RED), 
                    run_time=0.4
                )
            else:
                self.play(signal.animate.move_to(node.get_center()), run_time=0.4)
        # 3. Transition: Clear screen for Attention
        self.play(FadeOut(Group(rnn_text, rnn_nodes, signal)), run_time=0.5)
        # 4. Setup: Attention (Parallel) Visualization
        attn_text = Text("Attention: Parallel & Focused", font_size=36, color=GREEN).to_edge(UP)
        attn_nodes = VGroup(*[Circle(radius=0.5, color=GREEN) for _ in range(5)]).arrange(RIGHT, buff=0.5)
        self.play(Write(attn_text), Create(attn_nodes), run_time=1)
        # 5. Animation: Instant global access
        # The last node connects to all previous nodes simultaneously
        focus_node = attn_nodes[4]
        connections = VGroup()
        for i in range(4):
            # Create lines from the focus node to all others
            line = Line(focus_node.get_center(), attn_nodes[i].get_center(), color=YELLOW)
            connections.add(line)
        # Flash the connections and highlight the focus node instantly
        self.play(
            Create(connections),
            focus_node.animate.set_fill(YELLOW, opacity=0.5),
            run_time=1
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
