
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 15: Position-wise Feed-For", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Define vector positions and properties
        positions = [-4.5, -1.5, 1.5, 4.5]
        vector_width = 0.8
        vector_height = 3.0
        expanded_width = 1.6  # Represents d_ff > d_model
        # Title
        title = Text("Position-wise Feed-Forward Network", font_size=40, color=WHITE).to_edge(UP)
        subtitle = Text("Local Transformations", font_size=30, color=GREY).next_to(title, DOWN)
        # Create input vectors (Blue)
        vectors = VGroup()
        labels = VGroup()
        for i, pos in enumerate(positions):
            vec = Rectangle(height=vector_height, width=vector_width, color=BLUE, fill_opacity=0.6, stroke_width=2)
            vec.move_to([pos, -0.5, 0])
            # Add simple grid lines to suggest vector dimensions
            lines = VGroup(*[
                Line(vec.get_left() + UP*y, vec.get_right() + UP*y, stroke_width=1, color=BLUE_E)
                for y in [-0.75, 0, 0.75]
            ])
            group = VGroup(vec, lines)
            vectors.add(group)
            label = Text(str(i+1), font_size=24, color=BLUE_A).next_to(vec, DOWN, buff=0.2)
            labels.add(label)
        # Animation 0: Intro (2.0s)
        self.play(
            Write(title),
            FadeIn(subtitle),
            FadeIn(vectors),
            FadeIn(labels),
            run_time=2.0
        )
        # Setup FFN Visualization (Yellow Box)
        # We focus on the first vector first to explain the mechanism
        focus_idx = 1 # Use the second one for better centering visibility
        target_vec_group = vectors[focus_idx]
        target_vec = target_vec_group[0] # The rectangle
        ffn_box = Rectangle(height=vector_height + 0.8, width=expanded_width + 0.8, color=YELLOW, stroke_width=4)
        ffn_box.move_to(target_vec)
        ffn_label = Text("FFN", font_size=24, color=YELLOW).next_to(ffn_box, UP, buff=0.1)
        # Animation 1: Apply FFN to one position (1.5s)
        self.play(
            Create(ffn_box),
            Write(ffn_label),
            run_time=1.5
        )
        # Animation 2: Expansion - Linear Layer 1 (1.0s)
        # Visualizing d_model -> d_ff (getting wider)
        expanded_vec = Rectangle(height=vector_height, width=expanded_width, color=TEAL, fill_opacity=0.8, stroke_width=0)
        expanded_vec.move_to(target_vec)
        w1_text = Text("Expand", font_size=20, color=TEAL).move_to(target_vec)
        self.play(
            Transform(target_vec, expanded_vec),
            FadeIn(w1_text),
            target_vec_group[1].animate.stretch_to_fit_width(expanded_width).set_opacity(0), # Hide lines temporarily
            run_time=1.0
        )
        # Animation 3: Activation - ReLU (0.5s)
        # Flash white to represent non-linearity
        self.play(
            target_vec.animate.set_color(WHITE),
            ReplacementTransform(w1_text, Text("ReLU", font_size=20, color=BLACK).move_to(target_vec)),
            run_time=0.25
        )
        self.play(
            target_vec.animate.set_color(TEAL),
            run_time=0.25
        )
        # Animation 4: Projection - Linear Layer 2 (1.0s)
        # Visualizing d_ff -> d_model (back to original width, new color)
        final_vec = Rectangle(height=vector_height, width=vector_width, color=GREEN, fill_opacity=0.8, stroke_width=2)
        final_vec.move_to(target_vec)
        # Restore lines
        new_lines = VGroup(*[
            Line(final_vec.get_left() + UP*y, final_vec.get_right() + UP*y, stroke_width=1, color=GREEN_E)
            for y in [-0.75, 0, 0.75]
        ])
        self.play(
            Transform(target_vec, final_vec),
            FadeOut(w1_text), # Actually the ReLU text
            Transform(target_vec_group[1], new_lines),
            target_vec_group[1].animate.set_opacity(1),
            run_time=1.0
        )
        # Animation 5: Parallelization / Identical Weights (2.0s)
        # Show FFN boxes appearing on ALL positions to emphasize "Position-wise"
        ffn_boxes = VGroup()
        for i, group in enumerate(vectors):
            if i == focus_idx:
                ffn_boxes.add(ffn_box)
                continue
            box = ffn_box.copy().move_to(group[0])
            ffn_boxes.add(box)
        self.play(
            Create(ffn_boxes),
            run_time=1.0
        )
        # Transform the rest of the vectors to Green immediately (abstracting the inner steps)
        anims = []
        for i, group in enumerate(vectors):
            if i == focus_idx: continue
            rect = group[0]
            target = Rectangle(height=vector_height, width=vector_width, color=GREEN, fill_opacity=0.8, stroke_width=2).move_to(rect)
            lines = group[1]
            new_lines_target = VGroup(*[
                Line(target.get_left() + UP*y, target.get_right() + UP*y, stroke_width=1, color=GREEN_E)
                for y in [-0.75, 0, 0.75]
            ])
            anims.append(Transform(rect, target))
            anims.append(Transform(lines, new_lines_target))
        text_shared = Text("Identical Weights", font_size=36, color=YELLOW).next_to(vectors, DOWN, buff=0.8)
        self.play(
            *anims,
            Write(text_shared),
            run_time=2.0
        )
        # Animation 6: Conclusion - Local Independence (3.0s)
        # Highlight that no lines connect the vectors
        arrows = VGroup()
        for i in range(len(positions) - 1):
            # Create an arrow between vectors and cross it out
            p1 = vectors[i].get_right()
            p2 = vectors[i+1].get_left()
            arrow = Arrow(p1, p2, color=GREY, buff=0.1, stroke_width=2)
            cross = Cross(arrow, color=RED, scale_factor=0.5)
            arrows.add(VGroup(arrow, cross))
        text_local = Text("Independent Processing", font_size=36, color=GREEN).move_to(text_shared)
        self.play(
            FadeIn(arrows),
            ReplacementTransform(text_shared, text_local),
            FadeOut(ffn_boxes),
            FadeOut(ffn_label),
            run_time=2.0
        )
        self.wait(1.072)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(13.072)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
