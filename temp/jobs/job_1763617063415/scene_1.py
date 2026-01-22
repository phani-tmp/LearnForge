
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Visualize the 'Information Bot", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup RNN Structure
        n_steps = 6
        # Hidden states (circles)
        h_nodes = VGroup(*[Circle(radius=0.3, color=WHITE) for _ in range(n_steps)])
        h_nodes.arrange(RIGHT, buff=1.2)
        # Recurrent connections (arrows)
        arrows = VGroup()
        for i in range(n_steps - 1):
            arrow = Arrow(h_nodes[i].get_right(), h_nodes[i+1].get_left(), buff=0.1, max_tip_length_to_length_ratio=0.15)
            arrows.add(arrow)
        rnn_group = VGroup(h_nodes, arrows).center()
        # Labels
        start_label = Text("Start", font_size=20).next_to(h_nodes[0], DOWN)
        end_label = Text("Prediction", font_size=20).next_to(h_nodes[-1], DOWN)
        self.play(FadeIn(rnn_group), Write(start_label), Write(end_label), run_time=1.5)
        # 2. Visualize the "Bottleneck" (Sequential Processing)
        # Information packet starts big and bright, gets smaller and dimmer
        info_dot = Dot(color=YELLOW, radius=0.2).move_to(h_nodes[0])
        self.add(info_dot)
        # Text indicating the problem
        bottleneck_text = Text("Information Loss", color=RED, font_size=24).next_to(rnn_group, UP)
        # Animate flow through the chain with decay
        for i in range(n_steps - 1):
            new_radius = 0.2 * (0.6 ** (i + 1)) # Shrink
            new_opacity = 1.0 - (i * 0.15)      # Fade
            self.play(
                info_dot.animate.move_to(h_nodes[i+1]).set_opacity(new_opacity).set_radius(new_radius),
                h_nodes[i].animate.set_stroke(opacity=0.3), # Previous nodes fade out
                run_time=0.5,
                rate_func=linear
            )
        self.play(FadeIn(bottleneck_text), h_nodes[-1].animate.set_color(RED), run_time=0.5)
        self.wait(0.5)
        # 3. Visualize "Direct Access" (Attention Mechanism)
        # Create arcs from early states directly to the final state
        access_lines = VGroup()
        for i in range(3): # Connect first 3 nodes to the last
            arc = ArcBetweenPoints(
                h_nodes[i].get_top(), 
                h_nodes[-1].get_top(), 
                angle=-PI/3, 
                color=BLUE
            )
            access_lines.add(arc)
        solution_text = Text("Direct Context Access", color=BLUE, font_size=24).next_to(rnn_group, UP)
        # Animate the fix
        self.play(
            ReplacementTransform(bottleneck_text, solution_text),
            Create(access_lines, lag_ratio=0.3),
            h_nodes[-1].animate.set_color(YELLOW), # Final node recovers info
            info_dot.animate.set_radius(0.2).set_opacity(1).set_color(BLUE), # Info restored
            run_time=2
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
