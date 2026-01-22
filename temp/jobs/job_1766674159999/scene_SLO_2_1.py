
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
        # Create the Book Cover
        book_color = BLUE
        spine_color = DARK_BLUE
        cover_rect = Rectangle(height=5, width=3.5, fill_color=book_color, fill_opacity=1, stroke_width=0)
        spine_rect = Rectangle(height=5, width=0.3, fill_color=spine_color, fill_opacity=1, stroke_width=0)
        spine_rect.next_to(cover_rect, LEFT, buff=0)
        title_text = Text("Data Science", font_size=32, color=WHITE).move_to(cover_rect.get_center() + UP * 0.5)
        subtitle_text = Text("Foundations", font_size=24, color=GREY_B).next_to(title_text, DOWN)
        book_group = VGroup(spine_rect, cover_rect, title_text, subtitle_text)
        book_group.move_to(ORIGIN)
        # Create the Open Book (Table of Contents)
        page_color = GREY_A
        left_page = Rectangle(height=5, width=3.5, fill_color=page_color, fill_opacity=1, stroke_color=GREY)
        right_page = Rectangle(height=5, width=3.5, fill_color=page_color, fill_opacity=1, stroke_color=GREY)
        left_page.next_to(ORIGIN, LEFT, buff=0)
        right_page.next_to(ORIGIN, RIGHT, buff=0)
        book_crease = Line(UP * 2.5, DOWN * 2.5, color=GREY_D)
        toc_header = Text("Table of Contents", font_size=20, color=BLACK).next_to(right_page.get_top(), DOWN, buff=0.5)
        # TOC Entries
        ch1 = Text("1. Basic Coding", font_size=16, color=BLACK)
        ch2 = Text("2. Statistics", font_size=16, color=BLACK)
        ch3 = Text("3. Probability", font_size=16, color=BLACK)
        ch4 = Text("4. Linear Algebra", font_size=16, color=BLACK) # Target
        ch5 = Text("5. Machine Learning", font_size=16, color=BLACK)
        chapter_list = VGroup(ch1, ch2, ch3, ch4, ch5).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        chapter_list.next_to(toc_header, DOWN, buff=0.4).set_x(right_page.get_x())
        open_book_group = VGroup(left_page, right_page, book_crease, toc_header, chapter_list)
        # Animation 1: Show Book Cover
        self.play(FadeIn(book_group, shift=UP), run_time=1.5)
        self.wait(0.5)
        # Animation 2: Open Book to Table of Contents
        self.play(
            ReplacementTransform(book_group, open_book_group),
            run_time=1.5
        )
        self.wait(1)
        # Animation 3: Highlight Chapter 4
        # Create a highlight box
        highlight_box = SurroundingRectangle(ch4, color=YELLOW, buff=0.1, stroke_width=4)
        self.play(Create(highlight_box), run_time=1)
        self.wait(0.5)
        # Animation 4: Zoom into Chapter 4 Subsections
        # We will transform the view to focus only on Linear Algebra
        # Define the "Zoomed" state objects
        big_header = Text("Chapter 4: Linear Algebra", font_size=42, color=BLUE).to_edge(UP, buff=1)
        # Subsections visuals
        vec_text = Text("Vectors", font_size=36, color=GREEN)
        mat_text = Text("Matrices", font_size=36, color=TEAL)
        # Simple icons for vectors and matrices
        vec_arrow = Arrow(LEFT, RIGHT, color=GREEN).scale(0.8)
        # Create a simple grid for matrix representation using small squares
        grid_squares = VGroup(*[Square(side_length=0.2, color=TEAL, stroke_width=2) for _ in range(9)])
        grid_squares.arrange_in_grid(rows=3, cols=3, buff=0.1)
        matrix_brackets = VGroup(
            Line(UL, DL, color=TEAL).scale(0.5).next_to(grid_squares, LEFT, buff=0.1),
            Line(UR, DR, color=TEAL).scale(0.5).next_to(grid_squares, RIGHT, buff=0.1)
        )
        matrix_icon = VGroup(grid_squares, matrix_brackets)
        # Grouping text and icons
        vec_group = VGroup(vec_text, vec_arrow).arrange(DOWN, buff=0.5)
        mat_group = VGroup(mat_text, matrix_icon).arrange(DOWN, buff=0.5)
        subsections = VGroup(vec_group, mat_group).arrange(RIGHT, buff=3).next_to(big_header, DOWN, buff=1.5)
        # The Zoom Transition
        # Fade out unrelated book parts, transform highlighted text to header
        self.play(
            FadeOut(left_page),
            FadeOut(right_page),
            FadeOut(book_crease),
            FadeOut(toc_header),
            FadeOut(ch1), FadeOut(ch2), FadeOut(ch3), FadeOut(ch5),
            ReplacementTransform(VGroup(ch4, highlight_box), big_header),
            run_time=1.5
        )
        # Reveal sub-sections
        self.play(
            FadeIn(subsections, shift=UP),
            run_time=1.5
        )
        # Final Emphasis
        self.play(
            vec_group.animate.scale(1.1),
            mat_group.animate.scale(1.1),
            run_time=2
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.188
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
