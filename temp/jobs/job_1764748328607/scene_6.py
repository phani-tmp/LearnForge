
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 6: The Core Mechanism: Def", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup geometric constants
        step_size = 2.0
        origin_x = -4
        key_y = 1.5
        val_y = -1.5
        bar_height_max = 1.5
        # 1. Create Data Objects
        # Query Vector (Yellow)
        query_vec = Arrow(start=ORIGIN, end=UP + RIGHT, color=YELLOW, buff=0).shift(LEFT * 6 + UP * 0.5)
        query_label = Text("Query", font_size=24, color=YELLOW).next_to(query_vec, UP)
        query_group = VGroup(query_vec, query_label)
        # Key Vectors (Blue) - Array
        keys = VGroup()
        key_centers = []
        # Define specific directions for visual clarity (some match query, some don't)
        key_dirs = [RIGHT, UP + RIGHT, DOWN, UP + RIGHT * 0.5, LEFT] 
        for i in range(5):
            center = np.array([origin_x + i * step_size, key_y, 0])
            key_centers.append(center)
            # Create arrow
            arrow = Arrow(start=ORIGIN, end=key_dirs[i], color=BLUE, buff=0).move_to(center)
            keys.add(arrow)
        key_label = Text("Keys", font_size=24, color=BLUE).next_to(keys, LEFT)
        # Value Vectors (Green) - Array
        values = VGroup()
        val_centers = []
        val_dirs = [UP, RIGHT, UP+LEFT, DOWN+RIGHT, UP] # Arbitrary directions
        for i in range(5):
            center = np.array([origin_x + i * step_size, val_y, 0])
            val_centers.append(center)
            arrow = Arrow(start=ORIGIN, end=val_dirs[i], color=GREEN, buff=0).move_to(center)
            values.add(arrow)
        val_label = Text("Values", font_size=24, color=GREEN).next_to(values, LEFT)
        # Score Bars (Histogram placeholders)
        scores = [0.2, 1.0, 0.1, 0.9, 0.3] # Pre-calculated "relevance"
        bars = VGroup()
        for i in range(5):
            # Create bar at key location, initially height 0
            bar = Rectangle(width=0.5, height=0.01, color=TEAL, fill_opacity=0.8, stroke_width=0)
            bar.move_to(keys[i].get_top() + UP * 0.2, aligned_edge=DOWN)
            bars.add(bar)
        # 2. Animation Sequence
        # Scene Intro (2s)
        self.play(
            FadeIn(query_group, shift=RIGHT),
            FadeIn(keys, shift=UP),
            FadeIn(key_label),
            FadeIn(values, shift=DOWN),
            FadeIn(val_label),
            run_time=2.0
        )
        # Scanning Mechanism (Dot Product) (5s)
        # Query slides across keys, bars grow
        for i in range(5):
            target_x = keys[i].get_center()[0]
            # Move Query to Key
            self.play(
                query_group.animate.move_to([target_x, key_y + 1.5, 0]),
                run_time=0.5,
                rate_func=smooth
            )
            # "Calculate" Score - Grow Bar
            target_height = scores[i] * bar_height_max
            # Ensure minimum visibility
            if target_height < 0.1: target_height = 0.1
            self.play(
                bars[i].animate.stretch_to_fit_height(target_height).move_to(keys[i].get_top() + UP * 0.2, aligned_edge=DOWN),
                keys[i].animate.set_color(TEAL).set_opacity(0.5 + scores[i]*0.5), # Highlight active key
                run_time=0.5
            )
            # Reset key color slightly
            self.play(keys[i].animate.set_color(BLUE), run_time=0.1)
        # Move Query away to clear view
        self.play(FadeOut(query_group), run_time=0.5)
        # Transfer Weights: Bars become multipliers for Values (3s)
        # Bars detach and move down to cover values
        multipliers = VGroup()
        for i in range(5):
            # Create a box around the value vector representing the scalar weight
            mult = Rectangle(width=1.2, height=1.2, color=TEAL, stroke_width=2).move_to(values[i])
            multipliers.add(mult)
        self.play(
            ReplacementTransform(bars, multipliers),
            run_time=2.0
        )
        # Apply Scaling (Shrink/Grow Values) (3s)
        # Scale the values based on the scores
        scale_anims = []
        for i in range(5):
            # Scale the arrow
            scale_factor = scores[i]
            # Visual clarity: if score is low, make it very small and transparent
            opacity = 1.0 if scale_factor > 0.5 else 0.3
            scale_anims.append(
                values[i].animate.scale(scale_factor).set_opacity(opacity)
            )
            # Fade out the multiplier box
            scale_anims.append(FadeOut(multipliers[i]))
        self.play(*scale_anims, run_time=3.0)
        # Weighted Summation (3.65s)
        # Move all scaled values to a central point to sum them
        sum_point = RIGHT * 4
        result_arrow = Arrow(start=ORIGIN, end=UP*1.5 + RIGHT, color=PURPLE, buff=0, stroke_width=6).move_to(sum_point)
        result_label = Text("Output", font_size=24, color=PURPLE).next_to(result_arrow, UP)
        self.play(
            *[v.animate.move_to(sum_point) for v in values],
            run_time=2.0,
            rate_func=rush_into
        )
        self.play(
            ReplacementTransform(values, result_arrow),
            Write(result_label),
            run_time=1.652
        )
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(17.152)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
