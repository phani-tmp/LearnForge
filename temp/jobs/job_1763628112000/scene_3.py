
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Demonstrate how attention scor", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Visual Elements
        # Header Text
        header = Text("Attention Mechanism", font_size=36, color=WHITE).to_edge(UP)
        # Step 1: Raw Scores (Blue Bars)
        # Representing unnormalized scores
        score_vals = [1.5, 0.5, 2.0]
        raw_bars = VGroup(*[
            Rectangle(width=1, height=val, color=BLUE, fill_opacity=0.6) 
            for val in score_vals
        ]).arrange(RIGHT, buff=1)
        raw_label = Text("Raw Scores", font_size=24, color=BLUE).next_to(raw_bars, UP)
        # Step 2: Softmax / Normalized (Green Bars)
        # Heights change to represent probability distribution (sum to ~1 visual unit)
        soft_vals = [1.2, 0.2, 2.6] # Visual representation of softmax result
        soft_bars = VGroup(*[
            Rectangle(width=1, height=val, color=GREEN, fill_opacity=0.8) 
            for val in soft_vals
        ]).arrange(RIGHT, buff=1).move_to(raw_bars)
        soft_label = Text("Softmax (Probabilities)", font_size=24, color=GREEN).next_to(soft_bars, UP)
        # Step 3: Values (Yellow Squares)
        values = VGroup(*[
            Square(side_length=0.8, color=YELLOW, fill_opacity=0.5)
            for _ in range(3)
        ])
        for i, val in enumerate(values):
            val.next_to(raw_bars[i], DOWN, buff=1)
        val_label = Text("Values", font_size=24, color=YELLOW).next_to(values, DOWN)
        # Step 4: Final Output (Red Block)
        output_box = Rectangle(width=3, height=1.5, color=RED, fill_opacity=0.8).move_to(values)
        output_text = Text("Context Vector", font_size=24, color=WHITE).move_to(output_box)
        output_group = VGroup(output_box, output_text)
        # 2. Animation Sequence (Total approx 7-8s)
        # Scene Start: Show Header and Raw Scores
        self.play(Write(header), run_time=0.5)
        self.play(
            FadeIn(raw_bars, shift=UP), 
            Write(raw_label),
            run_time=1
        )
        # Animation: Normalize Scores (Blue -> Green)
        self.play(
            Transform(raw_bars, soft_bars),
            Transform(raw_label, soft_label),
            run_time=1.5
        )
        # Animation: Show Values
        self.play(
            Create(values), 
            Write(val_label),
            run_time=1
        )
        # Animation: Apply Attention (Scale Values based on Green Bar height)
        # We scale the yellow squares to match the importance of the green bars
        anims = []
        for i in range(3):
            # Scale factor based on the softmax height relative to original
            scale_factor = soft_vals[i] / 1.0 
            anims.append(values[i].animate.scale(scale_factor).set_opacity(1))
        self.play(*anims, run_time=1.5)
        # Animation: Merge into Context Vector
        self.play(
            ReplacementTransform(values, output_box),
            FadeIn(output_text),
            FadeOut(val_label),
            FadeOut(raw_bars), # These are now the green soft_bars
            FadeOut(raw_label), # This is now the soft_label
            run_time=1.5
        )
        self.wait(0.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
