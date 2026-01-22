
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Scene: SLO 1: The AI Architect Blueprint
        # Duration: ~11.228 seconds
        # Visuals: Split screen (Fragile Notebook vs. Solid Blueprint/Skyscraper)
        # 1. SETUP SPLIT SCREEN
        separator = Line(UP * 4, DOWN * 4, color=GREY, stroke_width=2)
        left_title = Text("Raw Algo", font_size=36, color=RED_C).move_to(UP * 3 + LEFT * 3.5)
        right_title = Text("Real Product", font_size=36, color=BLUE_C).move_to(UP * 3 + RIGHT * 3.5)
        self.play(
            Create(separator),
            Write(left_title),
            Write(right_title),
            run_time=1.5
        )
        # 2. LEFT SIDE: FRAGILE NOTEBOOK (Raw Algo)
        # Create a paper-like rectangle
        paper = Rectangle(height=4, width=3, fill_color=WHITE, fill_opacity=0.1, color=GREY_B)
        paper.move_to(LEFT * 3.5)
        # Create "code" lines (scribbles)
        code_lines = VGroup()
        for i in range(6):
            line = Line(start=LEFT, end=RIGHT, color=GREY_A, stroke_width=2)
            line.width = 2.0 if i % 2 == 0 else 1.5
            code_lines.add(line)
        code_lines.arrange(DOWN, buff=0.4).move_to(paper.get_center())
        notebook_label = Text("Notebook.ipynb", font_size=20, color=GREY).next_to(paper, DOWN)
        notebook_group = VGroup(paper, code_lines, notebook_label)
        self.play(FadeIn(notebook_group, shift=UP), run_time=1.0)
        # Narration: "Stop treating AI like a science fair project."
        # Effect: Notebook shakes and cracks (turns red/fragile)
        self.play(
            notebook_group.animate.rotate(10 * DEGREES).set_color(RED_E),
            Wiggle(notebook_group, scale_value=1.2, rotation_angle=0.05 * TAU),
            run_time=2.0
        )
        # 3. RIGHT SIDE: BLUEPRINT TO SKYSCRAPER (Real Product)
        # Narration: "The 'AI Architect Blueprint' is how you take a raw algorithm..."
        # Create Blueprint Grid
        blueprint_bg = Rectangle(height=5, width=3.5, color=BLUE_E, fill_opacity=0.2)
        blueprint_bg.move_to(RIGHT * 3.5)
        grid_lines = VGroup()
        for i in range(6):
            h_line = Line(blueprint_bg.get_left(), blueprint_bg.get_right(), color=BLUE_A, stroke_width=1, stroke_opacity=0.5)
            h_line.move_to(blueprint_bg.get_top() + DOWN * i * 1.0)
            grid_lines.add(h_line)
        for i in range(4):
            v_line = Line(blueprint_bg.get_top(), blueprint_bg.get_bottom(), color=BLUE_A, stroke_width=1, stroke_opacity=0.5)
            v_line.move_to(blueprint_bg.get_left() + RIGHT * i * 1.0)
            grid_lines.add(v_line)
        blueprint_group = VGroup(blueprint_bg, grid_lines)
        self.play(
            Create(blueprint_bg),
            Create(grid_lines),
            run_time=1.5
        )
        # Narration: "...and harden it into a product..."
        # Effect: Transform blueprint into a solid "Skyscraper" structure
        # We build it floor by floor
        floors = VGroup()
        for i in range(5):
            floor = Rectangle(height=0.8, width=3, color=BLUE_C, fill_color=BLUE_E, fill_opacity=0.8)
            # Add metallic sheen (lines)
            sheen = Line(floor.get_corner(DL), floor.get_corner(UR), color=WHITE, stroke_opacity=0.2)
            floor_grp = VGroup(floor, sheen)
            floors.add(floor_grp)
        floors.arrange(DOWN, buff=0).move_to(blueprint_bg.get_center())
        # Transform the flimsy grid into solid floors
        self.play(
            ReplacementTransform(grid_lines, floors),
            blueprint_bg.animate.set_stroke(color=WHITE, width=4),
            run_time=2.0
        )
        # 4. SCALABILITY & ZOOM
        # Narration: "...that handles thousands of users without cracking."
        # Add "users" (dots) flowing into the skyscraper
        users = VGroup(*[Circle(radius=0.05, color=YELLOW, fill_opacity=1) for _ in range(10)])
        users.arrange(RIGHT, buff=0.1).next_to(floors, LEFT)
        # Animate users entering
        self.play(
            MoveAlongPath(users, Line(users.get_center(), floors.get_center())),
            floors.animate.set_fill(TEAL_E, opacity=1), # Hardening effect
            run_time=1.5
        )
        # Fast Zoom into the solid structure
        self.play(
            self.camera.frame.animate.scale(0.4).move_to(floors.get_center()),
            FadeOut(notebook_group),
            FadeOut(separator),
            FadeOut(left_title),
            run_time=1.5
        )
        self.wait(0.228)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.228
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
