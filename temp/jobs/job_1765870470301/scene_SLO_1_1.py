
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
        # SLO 1: The 'Career GPS' Framework - Part 1
        # Duration: Approx 11.68s
        # Setup the split screen environment
        divider = Line(UP * 4, DOWN * 4, stroke_width=2, color=GREY)
        self.play(Create(divider), run_time=0.5)
        # --- LEFT SIDE: The Confusion (Messy Map) ---
        # Narration: "Imagine a GPS for your career. You don't guess the directions..."
        # Create a confused person (Abstract geometric style)
        person_head = Circle(radius=0.3, color=WHITE, fill_opacity=1, fill_color=BLACK)
        person_body = Arc(radius=0.5, start_angle=PI, angle=-PI, color=WHITE).next_to(person_head, DOWN, buff=0)
        person = VGroup(person_head, person_body).move_to(LEFT * 3.5 + DOWN * 2)
        # Create a "Messy Map" (Random nodes and tangled lines)
        # Defining points relative to the left center
        points = [
            LEFT * 5 + UP * 1,
            LEFT * 2 + UP * 2,
            LEFT * 4 + UP * 0,
            LEFT * 2 + DOWN * 1,
            LEFT * 6 + DOWN * 2
        ]
        nodes = VGroup(*[Dot(point, color=RED) for point in points])
        messy_lines = VGroup(
            Line(points[0], points[2], color=RED_E),
            Line(points[2], points[1], color=RED_E),
            Line(points[1], points[3], color=RED_E),
            Line(points[3], points[0], color=RED_E), # Loop
            Line(points[4], points[2], color=RED_E),
            Line(points[3], points[4], color=RED_E)
        )
        # Question marks for confusion
        q_marks = VGroup(
            Text("?", font_size=36, color=YELLOW).next_to(person, UP),
            Text("?", font_size=24, color=YELLOW).next_to(person, UR),
            Text("?", font_size=24, color=YELLOW).next_to(person, UL)
        )
        # Animate Left Side
        self.play(
            FadeIn(person),
            Create(nodes),
            Create(messy_lines),
            run_time=2.0
        )
        self.play(Write(q_marks), run_time=1.0)
        self.wait(0.5)
        # --- RIGHT SIDE: The Solution (Clean UI) ---
        # Narration: "...you just enter the destination."
        # UI Elements
        search_bar = RoundedRectangle(corner_radius=0.2, height=0.8, width=5, color=BLUE)
        search_bar.move_to(RIGHT * 3.5 + UP * 0.5)
        search_label = Text("CareerBuildAI", font_size=20, color=BLUE_A).next_to(search_bar, UP, buff=0.2)
        search_icon = Text("🔍", font_size=20).move_to(search_bar.get_right() + LEFT * 0.4)
        # Placeholder text
        placeholder = Text("Target Job Title...", font_size=24, color=GREY).move_to(search_bar.get_left() + RIGHT * 0.2, aligned_edge=LEFT)
        # Reveal Right Side Layout
        self.play(
            Create(search_bar),
            FadeIn(search_label),
            FadeIn(search_icon),
            Write(placeholder),
            run_time=1.5
        )
        # --- ACTION: Typing and Entering ---
        # Narration: "In CareerBuildAI, you simply type your target job title..."
        # Simulate typing (Replace placeholder)
        target_text = Text("Full Stack Developer", font_size=24, color=WHITE).move_to(placeholder.get_center(), aligned_edge=LEFT)
        cursor = Line(UP*0.2, DOWN*0.2, color=WHITE).next_to(target_text, RIGHT, buff=0.05)
        self.play(FadeOut(placeholder), run_time=0.2)
        self.add(cursor) # Add cursor blink
        self.play(
            Write(target_text),
            run_time=2.5 # Timed for "Full Stack Developer"
        )
        # Narration: "...and the magic starts."
        # Simulate Enter Key Press (Ripple Effect)
        ripple_origin = search_bar.get_center()
        ripples = VGroup(*[
            Circle(radius=0.5, color=BLUE_C, stroke_width=4).move_to(ripple_origin)
            for _ in range(3)
        ])
        # Remove cursor on enter
        self.remove(cursor)
        # Animation: Flash the bar and expand ripples
        self.play(
            search_bar.animate.set_fill(BLUE, opacity=0.3),
            run_time=0.2
        )
        self.play(
            search_bar.animate.set_fill(BLUE, opacity=0),
            *[
                ripple.animate.scale(8).set_opacity(0) 
                for ripple in ripples
            ],
            run_time=1.5,
            rate_func=linear
        )
        self.wait(1.5) # Hold for transition to Part 2
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.684
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
