
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):


        # Educational content
        title = Text("Attention Aggregation: Weighted Sum", font_size=36).to_edge(UP)
        self.play(Write(title))
        # Define positions
        base_y = DOWN * 2
        v_start_1 = LEFT * 5 + base_y
        v_start_2 = LEFT * 3 + base_y
        v_start_3 = LEFT * 1 + base_y
        stack_x = RIGHT * 3
        # Create initial Value vectors
        v1 = Arrow(start=v_start_1, end=v_start_1 + UP*2.5, color=BLUE, buff=0)
        v2 = Arrow(start=v_start_2, end=v_start_2 + UP*2.5, color=BLUE, buff=0)
        v3 = Arrow(start=v_start_3, end=v_start_3 + UP*2.5, color=BLUE, buff=0)
        l1 = Text("V1", font_size=20).next_to(v1, DOWN)
        l2 = Text("V2", font_size=20).next_to(v2, DOWN)
        l3 = Text("V3", font_size=20).next_to(v3, DOWN)
        self.play(GrowArrow(v1), GrowArrow(v2), GrowArrow(v3))
        self.play(FadeIn(l1), FadeIn(l2), FadeIn(l3))
        # Show Attention Scores
        s1_text = Text("0.2", color=YELLOW, font_size=24).next_to(v1, UP)
        s2_text = Text("0.6", color=YELLOW, font_size=24).next_to(v2, UP)
        s3_text = Text("0.2", color=YELLOW, font_size=24).next_to(v3, UP)
        self.play(FadeIn(s1_text), FadeIn(s2_text), FadeIn(s3_text))
        # Weighting Process (Scaling vectors)
        # Lengths: 2.5 * 0.2 = 0.5, 2.5 * 0.6 = 1.5, 2.5 * 0.2 = 0.5
        w_v1 = Arrow(start=v_start_1, end=v_start_1 + UP*0.5, color=BLUE, buff=0)
        w_v2 = Arrow(start=v_start_2, end=v_start_2 + UP*1.5, color=BLUE, buff=0)
        w_v3 = Arrow(start=v_start_3, end=v_start_3 + UP*0.5, color=BLUE, buff=0)
        self.play(
            Transform(v1, w_v1),
            Transform(v2, w_v2),
            Transform(v3, w_v3),
            s1_text.animate.next_to(w_v1, UP),
            s2_text.animate.next_to(w_v2, UP),
            s3_text.animate.next_to(w_v3, UP),
            run_time=1.5
        )
        # Aggregation Process (Summation/Stacking)
        process_arrow = Arrow(LEFT, RIGHT, color=WHITE).move_to(RIGHT*0.5)
        sum_text = Text("Sum", font_size=24).next_to(process_arrow, UP)
        # Define stacked vectors at destination
        stack_base = base_y + RIGHT * 4
        # Stack order: v1 bottom, v2 middle, v3 top
        # Start y coords relative to stack_base
        # v1: 0 to 0.5
        # v2: 0.5 to 2.0 (0.5 + 1.5)
        # v3: 2.0 to 2.5 (2.0 + 0.5)
        t1 = Arrow(start=stack_base, end=stack_base + UP*0.5, color=BLUE, buff=0)
        t2 = Arrow(start=stack_base + UP*0.5, end=stack_base + UP*2.0, color=BLUE, buff=0)
        t3 = Arrow(start=stack_base + UP*2.0, end=stack_base + UP*2.5, color=BLUE, buff=0)
        self.play(
            Create(process_arrow), FadeIn(sum_text),
            FadeOut(l1), FadeOut(l2), FadeOut(l3),
            FadeOut(s1_text), FadeOut(s2_text), FadeOut(s3_text),
            Transform(v1, t1),
            Transform(v2, t2),
            Transform(v3, t3),
            run_time=2
        )
        # Final Context Vector
        context_vec = Arrow(start=stack_base, end=stack_base + UP*2.5, color=RED, buff=0)
        context_label = Text("Context Vector", color=RED, font_size=24).next_to(context_vec, RIGHT)
        formula = Text("C = Σ α V", font_size=32).to_edge(DOWN)
        self.play(
            ReplacementTransform(VGroup(v1, v2, v3), context_vec),
            Write(context_label),
            Write(formula)
        )
        self.wait(1)


