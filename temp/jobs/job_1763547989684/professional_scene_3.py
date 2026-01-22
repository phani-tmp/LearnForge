
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Engaging intro
        title = Text("Illustrate the synthesis of the final co", font_size=42, color=WHITE, weight=BOLD)
        title.to_edge(UP)
        
        # Animated background elements
        background_circles = VGroup(*[
            Circle(radius=0.3, color=BLUE_E, fill_opacity=0.1)
            .shift(np.random.uniform(-7, 7, 3))
            for _ in range(8)
        ])
        
        self.add(background_circles)
        self.play(
            LaggedStart(*[FadeIn(circle) for circle in background_circles], lag_ratio=0.2),
            Write(title, run_time=2)
        )
        self.wait(0.5)
        
        # Educational content
        title = Text("Context Vector Synthesis", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))
        # 1. Define Value Vectors (represented as Rectangles)
        # Initial state: Equal magnitude
        v1 = Rectangle(height=2.0, width=0.5, fill_color=BLUE, fill_opacity=0.5, stroke_color=WHITE)
        v2 = Rectangle(height=2.0, width=0.5, fill_color=BLUE, fill_opacity=0.5, stroke_color=WHITE)
        v3 = Rectangle(height=2.0, width=0.5, fill_color=BLUE, fill_opacity=0.5, stroke_color=WHITE)
        # Position them on the left
        v_group = VGroup(v1, v2, v3).arrange(RIGHT, buff=1.5).shift(LEFT * 2)
        v_label = Text("Values", font_size=24, color=BLUE).next_to(v_group, DOWN)
        self.play(Create(v_group), Write(v_label))
        # 2. Define Attention Probabilities
        scores = [0.2, 0.6, 0.2]
        a1 = DecimalNumber(scores[0], color=YELLOW, num_decimal_places=1)
        a2 = DecimalNumber(scores[1], color=YELLOW, num_decimal_places=1)
        a3 = DecimalNumber(scores[2], color=YELLOW, num_decimal_places=1)
        a1.next_to(v1, UP)
        a2.next_to(v2, UP)
        a3.next_to(v3, UP)
        a_label = Text("Attention Scores", font_size=24, color=YELLOW).next_to(VGroup(a1, a2, a3), UP)
        self.play(Write(a_label), FadeIn(a1), FadeIn(a2), FadeIn(a3))
        # 3. Scale Vectors by Attention Probabilities
        # We create target rectangles representing the weighted vectors
        v1_scaled = Rectangle(height=2.0 * scores[0], width=0.5, fill_color=BLUE, fill_opacity=1.0, stroke_color=WHITE)
        v1_scaled.move_to(v1.get_bottom(), aligned_edge=DOWN)
        v2_scaled = Rectangle(height=2.0 * scores[1], width=0.5, fill_color=BLUE, fill_opacity=1.0, stroke_color=WHITE)
        v2_scaled.move_to(v2.get_bottom(), aligned_edge=DOWN)
        v3_scaled = Rectangle(height=2.0 * scores[2], width=0.5, fill_color=BLUE, fill_opacity=1.0, stroke_color=WHITE)
        v3_scaled.move_to(v3.get_bottom(), aligned_edge=DOWN)
        self.play(
            Transform(v1, v1_scaled),
            Transform(v2, v2_scaled),
            Transform(v3, v3_scaled),
            run_time=2
        )
        # 4. Aggregate (Sum) into Context Vector
        # Create an arrow pointing to the result
        arrow = Arrow(start=LEFT, end=RIGHT, color=WHITE).next_to(v3, RIGHT, buff=1)
        context_pos = arrow.get_end() + RIGHT * 1
        # The final context vector (sum of weighted parts roughly creates a mix, represented here as a full vector)
        # Visually, we merge them.
        c_vector = Rectangle(height=2.0, width=0.5, fill_color=RED, fill_opacity=1.0, stroke_color=WHITE).move_to(context_pos)
        c_label = Text("Context Vector", font_size=24, color=RED).next_to(c_vector, DOWN)
        self.play(Create(arrow))
        # Move scaled vectors to the context position and fade into the result
        self.play(
            v1.animate.move_to(context_pos),
            v2.animate.move_to(context_pos),
            v3.animate.move_to(context_pos),
            FadeOut(a1), FadeOut(a2), FadeOut(a3),
            run_time=1.5
        )
        self.play(
            ReplacementTransform(VGroup(v1, v2, v3), c_vector),
            Write(c_label)
        )
        self.wait(2)
        
        # Clean outro
        self.play(
            FadeOut(title),
            *[FadeOut(mob) for mob in self.mobjects if mob != title and mob not in background_circles]
        )
        self.wait(0.5)
