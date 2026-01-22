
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
                # --- SCENE SETUP ---
        # Narration: "Technically, this is called 'Low-Rank Joint Compression.'"
        # Title
        title = Text("Low-Rank Joint Compression", font_size=36, color=TEAL).to_edge(UP, buff=0.5)
        # --- DIAGRAM COMPONENTS ---
        # 1. Input: Massive Attention Input
        # Represented by multiple arrows entering
        input_arrows = VGroup()
        for i in range(5):
            arr = Arrow(start=LEFT, end=RIGHT, color=BLUE, buff=0).scale(0.6)
            input_arrows.add(arr)
        input_arrows.arrange(DOWN, buff=0.3)
        input_label = Text("Massive Input", font_size=20, color=BLUE_B).next_to(input_arrows, UP, buff=0.2)
        input_group = VGroup(input_arrows, input_label).move_to(LEFT * 4)
        # 2. Matrix: Down-Projection
        matrix_rect = Rectangle(height=3.5, width=2.0, color=GREEN, fill_color=BLACK, fill_opacity=0.8, stroke_width=2)
        # Add grid lines to look like a matrix
        grid_h = VGroup(*[Line(matrix_rect.get_left() + UP*i*0.5, matrix_rect.get_right() + UP*i*0.5, color=GREEN_E, stroke_width=1) for i in range(-3, 4)])
        grid_v = VGroup(*[Line(matrix_rect.get_top() + RIGHT*j*0.5, matrix_rect.get_bottom() + RIGHT*j*0.5, color=GREEN_E, stroke_width=1) for i, j in enumerate(range(-1, 2))])
        matrix_text = MathTex(r"W_{Down}", font_size=32, color=WHITE).move_to(matrix_rect.get_center())
        matrix_label = Text("Down-Projection", font_size=18, color=GREEN).next_to(matrix_rect, DOWN, buff=0.2)
        matrix_group = VGroup(matrix_rect, grid_h, grid_v, matrix_text, matrix_label).next_to(input_group, RIGHT, buff=1.5)
        # 3. Output: Latent Vector
        # A thin rectangle
        latent_vector = Rectangle(height=2.5, width=0.3, color=YELLOW, fill_color=YELLOW_E, fill_opacity=1)
        latent_text = MathTex(r"\mathbf{c}", font_size=24, color=BLACK).move_to(latent_vector.get_center())
        latent_label = Text("Latent Vector", font_size=20, color=YELLOW).next_to(latent_vector, UP, buff=0.2)
        latent_group = VGroup(latent_vector, latent_text, latent_label).next_to(matrix_group, RIGHT, buff=1.5)
        # Connecting Arrows
        arrow_in = Arrow(input_group.get_right(), matrix_group.get_left(), color=GREY, buff=0.1)
        arrow_out = Arrow(matrix_group.get_right(), latent_group.get_left(), color=GREY, buff=0.1)
        # --- ANIMATION PART 1: COMPRESSION ---
        self.play(Write(title), run_time=1.5, rate_func=smooth)
        self.play(FadeIn(input_group), run_time=1.0)
        # Narration: "The model takes the massive attention input..."
        self.play(
            GrowArrow(arrow_in),
            FadeIn(matrix_group),
            run_time=1.5,
            rate_func=smooth
        )
        # Narration: "...and projects it down into a compressed latent vector."
        self.play(
            GrowArrow(arrow_out),
            ReplacementTransform(matrix_group.copy(), latent_group),
            run_time=2.0,
            rate_func=linear
        )
        # Narration: "This tiny vector holds the essence of the information."
        self.play(
            latent_vector.animate.set_stroke(color=WHITE, width=4),
            run_time=1.0
        )
        self.wait(0.5)
        # --- ANIMATION PART 2: COMPARISON ---
        # Narration: "During inference, the model only needs to keep this compressed version..."
        # Group the entire diagram and shift UP/Scale down to make room
        full_diagram = VGroup(input_group, matrix_group, latent_group, arrow_in, arrow_out, title)
        self.play(
            full_diagram.animate.scale(0.6).to_edge(UP, buff=0.2),
            run_time=1.5,
            rate_func=smooth
        )
        # Create Comparison Objects
        # 1. Standard: Stack of Books
        books = VGroup()
        book_colors = [BLUE_E, TEAL_E, BLUE_D, TEAL_D, BLUE_C]
        for i in range(8):
            book = Rectangle(height=0.25, width=1.8, color=WHITE, stroke_width=1, fill_color=book_colors[i % 5], fill_opacity=1)
            books.add(book)
        books.arrange(DOWN, buff=0)
        stack_label = Text("Standard KV Cache", font_size=22).next_to(books, DOWN, buff=0.2)
        stack_group = VGroup(books, stack_label).move_to(DL * 2 + RIGHT * 1.5)
        # 2. MLA: Notepad
        notepad_paper = Rectangle(height=1.5, width=1.2, color=GREY_A, fill_color=YELLOW_A, fill_opacity=1)
        notepad_top = Rectangle(height=0.2, width=1.2, color=GREY_D, fill_color=GREY_D, fill_opacity=1).next_to(notepad_paper, UP, buff=0)
        notepad_lines = VGroup()
        for i in range(4):
            line = Line(start=notepad_paper.get_left() + RIGHT*0.2, end=notepad_paper.get_right() + LEFT*0.2, color=GREY_B, stroke_width=2)
            line.shift(UP * (0.4 - i * 0.25))
            notepad_lines.add(line)
        notepad_obj = VGroup(notepad_paper, notepad_top, notepad_lines)
        notepad_label = Text("MLA Cache", font_size=22).next_to(notepad_obj, DOWN, buff=0.2)
        notepad_group = VGroup(notepad_obj, notepad_label).move_to(DR * 2 + LEFT * 1.5)
        # Show Comparison
        # Narration: "...drastically reducing the memory footprint."
        self.play(
            FadeIn(stack_group, shift=UP),
            FadeIn(notepad_group, shift=UP),
            run_time=2.0,
            rate_func=smooth
        )
        # Visual Metaphor: Latent vector dropping into notepad
        vector_copy = latent_vector.copy()
        vector_copy.set_stroke(width=0)
        self.play(
            vector_copy.animate.move_to(notepad_obj.get_center()).scale(0.5).rotate(PI/2),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(FadeOut(vector_copy), run_time=0.5)
        # Final emphasis
        heavy_text = Text("Heavy", color=RED, font_size=24).next_to(stack_group, UP)
        light_text = Text("Light", color=GREEN, font_size=24).next_to(notepad_group, UP)
        self.play(
            Write(heavy_text),
            Write(light_text),
            run_time=1.5
        )
        # Hold for narration to finish
        self.wait(3.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 20.3
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
