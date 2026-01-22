
from manim import *
import numpy as np
import random
import math

# Optional imports (will work if installed)
try:
    from manim_physics import *
except ImportError:
    pass
try:
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass

class MyScene(ThreeDScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # --- PREMIUM STYLE CONFIG ---
        self.camera.background_color = "#0f172a" # Dark Slate (SaaS Look)
        Text.set_default(font="Arial", color=WHITE) # Sans-Serif Default
        
        # Style Constants (Available to AI)
        PRIMARY = "#3b82f6"   # Vibrant Blue
        SECONDARY = "#10b981" # Emerald Green
        ACCENT = "#8b5cf6"    # Violet
        TEXT_COLOR = "#f8fafc" # Off-white

        
        # Main Content
        # ---------------------------------------------------------
        # SETUP & ASSETS
        # ---------------------------------------------------------
        # Narration: "However, standard Python lists do not act like mathematical vectors."
        # Helper to create a "List" visualization
        def create_visual_list(elements, color, position=ORIGIN):
            squares = VGroup()
            for el in elements:
                sq = Square(side_length=1.0, color=color, fill_opacity=0.2)
                num = Text(str(el), font_size=36).move_to(sq.get_center())
                squares.add(VGroup(sq, num))
            squares.arrange(RIGHT, buff=0)
            # Add brackets
            left_bracket = Text("[", font_size=60).next_to(squares, LEFT, buff=0.1)
            right_bracket = Text("]", font_size=60).next_to(squares, RIGHT, buff=0.1)
            container = VGroup(left_bracket, squares, right_bracket)
            container.move_to(position)
            return container
        # Create initial lists
        list_a = create_visual_list([1, 2], BLUE).shift(LEFT * 3)
        list_b = create_visual_list([3, 4], GREEN).shift(RIGHT * 3)
        plus_sign = Text("+", font_size=48).move_to(ORIGIN)
        # ---------------------------------------------------------
        # ANIMATION: The "False" Addition (Concatenation)
        # ---------------------------------------------------------
        # Show lists
        self.play(
            FadeIn(list_a, shift=RIGHT),
            FadeIn(list_b, shift=LEFT),
            run_time=1.5
        )
        self.play(Write(plus_sign), run_time=0.5)
        self.wait(0.5)
        # Narration: "They provide no native facilities for vector arithmetic..."
        # Move them towards each other to "add"
        self.play(
            list_a.animate.move_to(LEFT * 1.5),
            list_b.animate.move_to(RIGHT * 1.5),
            FadeOut(plus_sign),
            run_time=1.0
        )
        # Create the resulting concatenated list [1, 2, 3, 4]
        # We construct it manually to match the visual style
        concat_squares = VGroup()
        for i, col in zip([1, 2, 3, 4], [BLUE, BLUE, GREEN, GREEN]):
            sq = Square(side_length=1.0, color=col, fill_opacity=0.2)
            num = Text(str(i), font_size=36).move_to(sq.get_center())
            concat_squares.add(VGroup(sq, num))
        concat_squares.arrange(RIGHT, buff=0)
        lb_final = Text("[", font_size=60).next_to(concat_squares, LEFT, buff=0.1)
        rb_final = Text("]", font_size=60).next_to(concat_squares, RIGHT, buff=0.1)
        combined_list = VGroup(lb_final, concat_squares, rb_final).move_to(ORIGIN)
        # Transform separate lists into the concatenated one
        self.play(
            ReplacementTransform(VGroup(list_a, list_b), combined_list),
            run_time=0.8
        )
        # Show the result is just a longer list, not vector addition
        result_label = Text("Concatenation", font_size=24, color=GREY).next_to(combined_list, DOWN)
        self.play(FadeIn(result_label), run_time=0.5)
        # REJECT the result
        cross = VGroup(
            Line(UR, DL, color=RED, stroke_width=8),
            Line(UL, DR, color=RED, stroke_width=8)
        ).scale(1.5).move_to(combined_list.get_center())
        self.play(Create(cross), run_time=0.5)
        self.play(
            combined_list.animate.set_opacity(0.4),
            result_label.animate.set_color(RED),
            run_time=0.5
        )
        self.wait(1.5)
        # ---------------------------------------------------------
        # ANIMATION: The Tool (Building from scratch)
        # ---------------------------------------------------------
        # Narration: "...meaning we must build our own tools to perform operations componentwise."
        # Clear scene
        self.play(
            FadeOut(combined_list),
            FadeOut(cross),
            FadeOut(result_label),
            run_time=1.0
        )
        # Construct a geometric Wrench/Spanner
        # Handle
        handle = RoundedRectangle(corner_radius=0.1, height=3.5, width=0.6, color=GREY, fill_opacity=1)
        handle.set_fill(GREY_C)
        handle.rotate(PI / 4)
        # Head (Ring spanner style)
        head_outer = Circle(radius=0.7, color=GREY, fill_opacity=1).set_fill(GREY_C)
        head_inner = Circle(radius=0.35, color=BLACK, fill_opacity=1) # The hole
        head_group = VGroup(head_outer, head_inner).move_to(handle.get_corner(UR)).shift(DL * 0.2)
        # Bottom Head (Open spanner style - visual trick using a square mask)
        bottom_head = Circle(radius=0.6, color=GREY, fill_opacity=1).set_fill(GREY_C)
        bottom_head.move_to(handle.get_corner(DL)).shift(UR * 0.2)
        mask = Square(side_length=0.6, color=BLACK, fill_opacity=1).move_to(bottom_head.get_center()).shift(DL * 0.4).rotate(PI/4)
        wrench = VGroup(handle, bottom_head, mask, head_group).move_to(ORIGIN)
        # Text explanation
        tool_text = Text("Build Componentwise Tools", font_size=36, color=YELLOW)
        tool_text.next_to(wrench, DOWN, buff=0.5)
        # Animate Wrench appearance
        self.play(
            DrawBorderThenFill(wrench),
            run_time=1.5
        )
        self.play(Write(tool_text), run_time=1.0)
        # Simple action: Rotate wrench slightly as if working
        self.play(
            Rotate(wrench, angle=PI/6, about_point=wrench.get_center(), rate_func=there_and_back),
            run_time=1.0
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.764
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
