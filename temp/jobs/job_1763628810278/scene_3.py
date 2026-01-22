
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 3: Demonstrate the aggre", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Scene 3: Aggregation and Multi-Head Attention
        # 1. Setup nodes representing tokens
        # Central node (Target)
        target_circle = Circle(radius=0.6, color=WHITE).move_to(DOWN * 1.5)
        target_text = Text("Bank", font_size=24).move_to(target_circle.get_center())
        target_group = VGroup(target_circle, target_text)
        # Context nodes (Sources)
        context_left = Circle(radius=0.6, color=GREEN).move_to(UP * 1.5 + LEFT * 2.5)
        text_left = Text("River", font_size=24).move_to(context_left.get_center())
        group_left = VGroup(context_left, text_left)
        context_right = Circle(radius=0.6, color=GREEN).move_to(UP * 1.5 + RIGHT * 2.5)
        text_right = Text("The", font_size=24).move_to(context_right.get_center())
        group_right = VGroup(context_right, text_right)
        # Display tokens
        self.play(
            FadeIn(target_group),
            FadeIn(group_left),
            FadeIn(group_right),
            run_time=1.5
        )
        # 2. Visualize Multi-Head Attention
        # Head 1: Focuses on Meaning (River -> Bank) - BLUE
        arrow_head1 = Arrow(start=context_left.get_bottom(), end=target_circle.get_top(), color=BLUE, stroke_width=6)
        label_head1 = Text("Head 1: Meaning", font_size=20, color=BLUE).next_to(arrow_head1, LEFT)
        # Head 2: Focuses on Grammar (The -> Bank) - RED
        arrow_head2 = Arrow(start=context_right.get_bottom(), end=target_circle.get_top(), color=RED, stroke_width=4)
        label_head2 = Text("Head 2: Grammar", font_size=20, color=RED).next_to(arrow_head2, RIGHT)
        # Show simultaneous attention
        self.play(
            Create(arrow_head1),
            Write(label_head1),
            Create(arrow_head2),
            Write(label_head2),
            run_time=2.0
        )
        # 3. Aggregation Step
        # Arrows absorb into the target, changing its state
        final_circle = Circle(radius=0.7, color=YELLOW, fill_opacity=0.5).move_to(target_circle.get_center())
        final_label = Text("Contextualized", font_size=24, color=YELLOW).next_to(final_circle, DOWN)
        self.play(
            Transform(target_circle, final_circle),
            FadeOut(arrow_head1),
            FadeOut(arrow_head2),
            FadeOut(label_head1),
            FadeOut(label_head2),
            Write(final_label),
            run_time=2.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
