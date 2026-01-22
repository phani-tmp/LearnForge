
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 4: Input Representation: E", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # SLO 4: Input Representation: Embeddings and the Need for Order
        # Context: Visualizing how words become vectors and why position indices are added (since the Transformer has no recurrence).
        # 1. Setup Objects
        # Words to be embedded
        word_1 = Text("Cats", font_size=36).move_to(LEFT * 3)
        word_2 = Text("Chase", font_size=36)
        word_3 = Text("Mice", font_size=36).move_to(RIGHT * 3)
        words = VGroup(word_1, word_2, word_3)
        # Create Vector Representations (Columns of Squares)
        def create_vector(color, center_point):
            squares = VGroup(*[
                Square(side_length=0.5).set_fill(color, opacity=0.8).set_stroke(WHITE, 1) 
                for _ in range(4)
            ])
            squares.arrange(DOWN, buff=0)
            squares.move_to(center_point)
            return squares
        vec_1 = create_vector(BLUE, word_1.get_center())
        vec_2 = create_vector(TEAL, word_2.get_center())
        vec_3 = create_vector(GREEN, word_3.get_center())
        vectors = VGroup(vec_1, vec_2, vec_3)
        # Position Encodings (Simple Numbers to represent order)
        pos_1 = Text("1", color=YELLOW, font_size=48).next_to(vec_1, DOWN)
        pos_2 = Text("2", color=YELLOW, font_size=48).next_to(vec_2, DOWN)
        pos_3 = Text("3", color=YELLOW, font_size=48).next_to(vec_3, DOWN)
        positions = VGroup(pos_1, pos_2, pos_3)
        # Labels
        label_embed = Text("Embeddings", font_size=24, color=GREY).to_edge(UP)
        label_pos = Text("+ Position", font_size=24, color=YELLOW).next_to(label_embed, RIGHT)
        # 2. Animation Sequence
        # Step 1: Show words converting to Embeddings
        self.play(Write(words), run_time=1)
        self.wait(0.5)
        self.play(
            ReplacementTransform(word_1, vec_1),
            ReplacementTransform(word_2, vec_2),
            ReplacementTransform(word_3, vec_3),
            FadeIn(label_embed),
            run_time=1.5
        )
        # Step 2: The Problem - Shuffle (Simulating lack of inherent order in Attention)
        # We swap the first and last vector to show that without tags, they are just floating lists
        self.play(
            vec_1.animate.move_to(RIGHT * 3),
            vec_3.animate.move_to(LEFT * 3),
            run_time=1
        )
        # Swap back to establish correct syntax order
        self.play(
            vec_1.animate.move_to(LEFT * 3),
            vec_3.animate.move_to(RIGHT * 3),
            run_time=1
        )
        # Step 3: The Solution - Add Position Indices
        self.play(
            FadeIn(positions, shift=UP),
            Write(label_pos),
            run_time=1.5
        )
        # Highlight the combination
        rects = VGroup()
        for v, p in zip(vectors, positions):
            group_rect = SurroundingRectangle(VGroup(v, p), color=YELLOW, buff=0.1)
            rects.add(group_rect)
        self.play(Create(rects), run_time=1)
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
