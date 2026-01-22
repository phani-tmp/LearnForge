
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 7: The Concept of Self-Att", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Detailed Explanation:
        # 1. We visualize the input data as a white square labeled "Input".
        # 2. We demonstrate the linear projection mechanism by growing arrows from the input to three distinct components: Query (Yellow), Key (Teal), and Value (Blue).
        # 3. This establishes the fundamental triplet used in self-attention without using complex math formulas.
        # 4. We animate a dashed line from Query to Key to symbolize the "matching" or "dot product" phase.
        # 5. Finally, we highlight the Value vector, indicating that once a match is found, the information is retrieved from the Value.
        # Create the Input representation
        input_lbl = Text("Input", font_size=24)
        input_box = Square(side_length=1.2, color=WHITE).surround(input_lbl)
        input_group = VGroup(input_box, input_lbl).to_edge(DOWN, buff=1.0)
        # Create Query, Key, Value representations
        # Shapes are squares to represent vector containers
        box_side = 1.0
        q_box = Square(side_length=box_side, color=YELLOW, fill_opacity=0.2)
        k_box = Square(side_length=box_side, color=TEAL, fill_opacity=0.2)
        v_box = Square(side_length=box_side, color=BLUE, fill_opacity=0.2)
        # Labels for Q, K, V
        q_text = Text("Query", font_size=20, color=YELLOW)
        k_text = Text("Key", font_size=20, color=TEAL)
        v_text = Text("Value", font_size=20, color=BLUE)
        # Grouping shapes with labels
        q_group = VGroup(q_box, q_text)
        k_group = VGroup(k_box, k_text)
        v_group = VGroup(v_box, v_text)
        # Positioning: Q left, K center, V right
        k_group.move_to(UP * 0.5)
        q_group.next_to(k_group, LEFT, buff=1.5)
        v_group.next_to(k_group, RIGHT, buff=1.5)
        # Arrows representing Linear Projections (Weights)
        arrow_q = Arrow(input_box.get_top(), q_box.get_bottom(), color=YELLOW, buff=0.1)
        arrow_k = Arrow(input_box.get_top(), k_box.get_bottom(), color=TEAL, buff=0.1)
        arrow_v = Arrow(input_box.get_top(), v_box.get_bottom(), color=BLUE, buff=0.1)
        # Animation Sequence
        # 1. Introduce Input
        self.play(FadeIn(input_group, shift=UP), run_time=1.0)
        # 2. Project into Q, K, V
        self.play(
            LaggedStart(
                AnimationGroup(GrowArrow(arrow_q), FadeIn(q_group, shift=UP)),
                AnimationGroup(GrowArrow(arrow_k), FadeIn(k_group, shift=UP)),
                AnimationGroup(GrowArrow(arrow_v), FadeIn(v_group, shift=UP)),
                lag_ratio=0.2
            ),
            run_time=2.0
        )
        # 3. Demonstrate the Interaction (Attention Mechanism)
        # Query "looks" for Key
        search_arc = CurvedArrow(q_box.get_top(), k_box.get_top(), angle=-TAU/4, color=WHITE, linestyle=DashedLineStyle())
        search_text = Text("Match?", font_size=16).next_to(search_arc, UP, buff=0.1)
        self.play(Create(search_arc), Write(search_text), run_time=1.5)
        # 4. Successful match highlights Value
        # If Q matches K, we get V
        self.play(
            Indicate(k_group, color=TEAL, scale_factor=1.2),
            Indicate(q_group, color=YELLOW, scale_factor=1.1),
            run_time=1.0
        )
        # Flash V to show it is the output
        self.play(
            Flash(v_box, color=BLUE, line_length=0.2),
            v_group.animate.set_fill(BLUE, opacity=0.5),
            run_time=1.0
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
