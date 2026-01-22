
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Visualize the information bott", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup: Create a sequence of RNN hidden states
        # We use circles to represent state at time t
        states = VGroup(*[
            Circle(radius=0.35, color=BLUE_C, fill_opacity=0.5).set_fill(BLUE_E)
            for _ in range(6)
        ]).arrange(RIGHT, buff=1.2)
        # Add time labels
        labels = VGroup(*[
            MathTex(f"h_{i}").next_to(state, DOWN) 
            for i, state in enumerate(states)
        ])
        # Sequential connections (RNN arrows)
        arrows = VGroup(*[
            Arrow(states[i].get_right(), states[i+1].get_left(), buff=0.1, color=GREY, max_tip_length_to_length_ratio=0.15)
            for i in range(len(states)-1)
        ])
        self.add(states, labels, arrows)
        # 2. Visualize Sequential Bottleneck
        # Information (represented by a yellow dot) travels sequentially and decays
        info_packet = Dot(color=YELLOW, radius=0.15).move_to(states[0].get_center())
        # Label for the concept
        bottleneck_text = Text("Sequential Path: Info Decay", font_size=24, color=RED).to_edge(UP)
        self.play(FadeIn(bottleneck_text, run_time=0.5))
        # Animate the packet moving through the chain, shrinking each step
        self.add(info_packet)
        for i in range(len(states) - 1):
            self.play(
                info_packet.animate.move_to(states[i+1].get_center())
                .scale(0.7) # Shrink to represent information loss/bottleneck
                .set_opacity(1 - (i * 0.15)), # Fade out
                run_time=0.4,
                rate_func=linear
            )
        # Emphasize the loss at the end
        self.play(Indicate(states[-1], color=RED, scale_factor=1.2), run_time=0.5)
        # 3. Visualize Direct Access (Attention mechanism)
        # Remove old packet, change text
        self.remove(info_packet)
        direct_text = Text("Direct Access: No Bottleneck", font_size=24, color=GREEN).to_edge(UP)
        # Create a curved arrow bypassing the sequence
        direct_arrow = CurvedArrow(
            states[0].get_top(), 
            states[-1].get_top(), 
            angle=-PI/3, 
            color=GREEN
        )
        self.play(
            FadeOut(bottleneck_text), 
            FadeIn(direct_text),
            Create(direct_arrow),
            run_time=1
        )
        # Send new information packet directly
        new_packet = Dot(color=YELLOW, radius=0.15).move_to(states[0].get_center())
        self.add(new_packet)
        # Move along the path (MoveAlongPath) without shrinking
        self.play(
            MoveAlongPath(new_packet, direct_arrow),
            run_time=1.5,
            rate_func=smooth
        )
        # Final success state
        self.play(
            states[-1].animate.set_color(YELLOW).set_fill(YELLOW, opacity=0.8),
            Flash(states[-1], color=YELLOW, line_length=0.3),
            run_time=0.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
