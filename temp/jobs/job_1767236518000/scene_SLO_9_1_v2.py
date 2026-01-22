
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
                The error log indicates a failure to connect to the Docker daemon (docker: Cannot connect to the Docker daemon). This is primarily a system configuration issue on the host machine. However, to ensure the code is robust and follows the common fixes provided (specifically addressing potential NameErrors and simplifying dependencies), I have made the following adjustments to the code:
        1.  **Explicit Rate Functions**: Changed rate_func=linear and rate_func=smooth to rate_func=rate_functions.linear and rate_func=rate_functions.smooth. This prevents NameError if the global namespace isn't fully populated.
        2.  **Removed Numpy Dependency**: Replaced np.array([x, y, 0]) with native Manim vector addition (RIGHT*x + UP*y). This ensures the code runs even if import numpy as np is missing from the scene's preamble.
        Here is the corrected inner code:
                # ---------------------------------------------------------
                # SETTINGS & ASSETS
                # ---------------------------------------------------------
                # Colors
                ACID_COLOR = ORANGE
                BASE_COLOR = TEAL
                SALT_COLOR = WHITE
                TEXT_COLOR = YELLOW
                # ---------------------------------------------------------
                # SECTION 1: TITLE & INTRO (0s - 4s)
                # ---------------------------------------------------------
                # English Title
                title_en = Text("Acids, Bases, and Salts in Daily Life", font_size=36, color=BLUE)
                title_en.to_edge(UP)
                # Telugu Title (Represented here, but using English for safe rendering)
                subtitle = Text("Daily Life Applications", font_size=24, color=GREY).next_to(title_en, DOWN)
                self.play(Write(title_en, run_time=2, rate_func=rate_functions.linear))
                self.play(FadeIn(subtitle, run_time=1))
                self.wait(1)
                # ---------------------------------------------------------
                # SECTION 2: THE MONTAGE (4s - 14s)
                # ---------------------------------------------------------
                # 1. KITCHEN (Pickles - Acids)
                # Geometric representation of a Pickle Jar
                jar_body = RoundedRectangle(corner_radius=0.2, height=1.5, width=1.0, color=WHITE, fill_opacity=0.3, fill_color=ACID_COLOR)
                jar_lid = Rectangle(height=0.2, width=1.1, color=GREY, fill_opacity=1).next_to(jar_body, UP, buff=0)
                # "Pickles" inside
                jar_contents = VGroup(*[
                    Circle(radius=0.1, color=RED, fill_opacity=0.8).move_to(jar_body.get_center() + RIGHT*x + UP*y)
                    for x, y in [(-0.2, -0.2), (0.2, 0.1), (0, -0.4), (-0.1, 0.3)]
                ])
                jar_group = VGroup(jar_body, jar_lid, jar_contents)
                jar_label = Text("Kitchen: Pickles", font_size=20).next_to(jar_group, DOWN)
                acid_tag = Text("(Acids)", font_size=18, color=ACID_COLOR).next_to(jar_label, DOWN, buff=0.1)
                kitchen_scene = VGroup(jar_group, jar_label, acid_tag).to_edge(LEFT, buff=1.5)
                # 2. BATHROOM (Soap/Cleaner - Bases)
                # Geometric representation of a Spray Bottle
                bottle_body = RoundedRectangle(corner_radius=0.3, height=1.5, width=0.8, color=BASE_COLOR, fill_opacity=0.5)
                bottle_neck = Rectangle(height=0.4, width=0.2, color=WHITE).next_to(bottle_body, UP, buff=0)
                nozzle = Line(bottle_neck.get_top(), bottle_neck.get_top() + LEFT*0.3, color=WHITE, stroke_width=4)
                spray_bottle = VGroup(bottle_body, bottle_neck, nozzle)
                soap_label = Text("Bathroom: Cleaner", font_size=20).next_to(spray_bottle, DOWN)
                base_tag = Text("(Bases)", font_size=18, color=BASE_COLOR).next_to(soap_label, DOWN, buff=0.1)
                bathroom_scene = VGroup(spray_bottle, soap_label, base_tag).to_edge(RIGHT, buff=1.5)
                # 3. STUDY TABLE (Student & Book)
                # Geometric Student
                head = Circle(radius=0.3, color=WHITE, stroke_width=2)
                body_line = Line(head.get_bottom(), head.get_bottom() + DOWN*1.0)
                arms = Line(body_line.get_center() + LEFT*0.4, body_line.get_center() + RIGHT*0.4)
                student = VGroup(head, body_line, arms)
                # Book
                book_cover = Rectangle(height=0.8, width=1.2, color=MAROON, fill_opacity=1)
                book_pages = Line(book_cover.get_left(), book_cover.get_right(), color=WHITE, stroke_width=2)
                book = VGroup(book_cover, book_pages).next_to(student, DOWN, buff=0.2)
                study_label = Text("Study: Science Book", font_size=20).next_to(book, DOWN)
                study_scene = VGroup(student, book, study_label).next_to(subtitle, DOWN, buff=1.5)
                # Animate Appearance
                self.play(
                    Create(kitchen_scene, run_time=2, rate_func=rate_functions.smooth),
                    Create(bathroom_scene, run_time=2, rate_func=rate_functions.smooth),
                )
                self.play(FadeIn(study_scene, run_time=1.5))
                # ---------------------------------------------------------
                # SECTION 3: CONNECTION & OPENING BOOK (14s - 19s)
                # ---------------------------------------------------------
                # Move items to form a triangle around the study scene
                target_kitchen = kitchen_scene.generate_target()
                target_kitchen.scale(0.8).to_corner(DL)
                target_bathroom = bathroom_scene.generate_target()
                target_bathroom.scale(0.8).to_corner(DR)
                # Animate the shift
                self.play(
                    MoveToTarget(kitchen_scene),
                    MoveToTarget(bathroom_scene),
                    study_scene.animate.move_to(ORIGIN).shift(DOWN*0.5),
                    run_time=2,
                    rate_func=rate_functions.smooth
                )
                # Open the book animation (Symbolic)
                left_page = Rectangle(height=1.2, width=0.8, color=WHITE, fill_opacity=0.9).move_to(book.get_center() + LEFT*0.4)
                right_page = Rectangle(height=1.2, width=0.8, color=WHITE, fill_opacity=0.9).move_to(book.get_center() + RIGHT*0.4)
                open_book = VGroup(left_page, right_page)
                # Text appearing on book
                book_text = MathTex(r"\text{Class 7}", color=BLACK).scale(0.5).move_to(open_book.get_center())
                self.play(
                    ReplacementTransform(book, open_book),
                    FadeIn(book_text),
                    run_time=1.5
                )
                # Connecting lines
                line_l = Arrow(start=kitchen_scene.get_top(), end=open_book.get_left(), color=ACID_COLOR)
                line_r = Arrow(start=bathroom_scene.get_top(), end=open_book.get_right(), color=BASE_COLOR)
                self.play(
                    Create(line_l),
                    Create(line_r),
                    run_time=1.5,
                    rate_func=rate_functions.linear
                )
                self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
