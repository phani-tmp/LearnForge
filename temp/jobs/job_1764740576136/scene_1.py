
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 1: The Bottleneck of Recur", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the scene elements
        title = Text("Sequential Bottleneck", font_size=40).to_edge(UP)
        subtitle = Text("State t depends on t-1", font_size=24, color=GRAY).next_to(title, DOWN)
        # Create nodes representing RNN hidden states
        # Using 4 nodes to fit the time constraint comfortably
        nodes = VGroup(*[Circle(radius=0.5, color=WHITE, stroke_opacity=0.5) for _ in range(4)])
        nodes.arrange(RIGHT, buff=2.0)
        # Simple numeric labels using Text (No LaTeX)
        labels = VGroup()
        for i in range(4):
            lbl = Text(f"h{i+1}", font_size=24).move_to(nodes[i].get_center())
            labels.add(lbl)
        # Group nodes and labels
        sequence_chain = VGroup(nodes, labels).move_to(ORIGIN)
        # Animation Start
        self.play(
            Write(title),
            FadeIn(subtitle),
            Create(nodes),
            Write(labels),
            run_time=1.5
        )
        # Sequential Processing Loop
        # This visualizes that Node N cannot compute until Node N-1 finishes
        prev_node = None
        for i in range(4):
            current_node = nodes[i]
            # 1. Dependency: If there is a previous node, show the information transfer (The Bottleneck)
            if prev_node:
                dependency_arrow = Arrow(
                    start=prev_node.get_right(),
                    end=current_node.get_left(),
                    buff=0.1,
                    color=YELLOW,
                    stroke_width=4,
                    max_tip_length_to_length_ratio=0.2
                )
                # The arrow growing represents the necessary wait time/computation flow
                self.play(GrowArrow(dependency_arrow), run_time=0.6)
                # Previous node dims slightly to show it's "past"
                self.play(
                    prev_node.animate.set_color(TEAL).set_fill(TEAL, opacity=0.2),
                    run_time=0.2
                )
            # 2. Computation: Highlight current node (Processing)
            self.play(
                current_node.animate.set_color(BLUE).set_fill(BLUE, opacity=0.5).scale(1.1),
                run_time=0.4
            )
            # Return to normal size but keep active color temporarily
            self.play(current_node.animate.scale(1/1.1), run_time=0.2)
            prev_node = current_node
        # Final state: All nodes processed
        self.play(
            prev_node.animate.set_color(TEAL).set_fill(TEAL, opacity=0.2),
            run_time=0.5
        )
        # Add a label emphasizing the total time cost
        time_text = Text("Total Time = Sum of all steps", font_size=28, color=YELLOW)
        time_text.next_to(nodes, DOWN, buff=0.5)
        self.play(Write(time_text), run_time=1.0)
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
