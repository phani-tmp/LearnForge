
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
        # SCENE SETUP
        # ---------------------------------------------------------
        # 1. Stylized Portrait of Henry Cavendish
        # Since we cannot 
        frame = Rectangle(height=4.5, width=3.5, color=GOLD, stroke_width=6)
        # Simple geometric head and shoulders
        head = Circle(radius=0.9, color=WHITE, stroke_width=4)
        head.move_to(frame.get_center() + UP * 0.6)
        # Shoulders (using an Arc not strictly in list, so we use a Rectangle masked or just a Line loop? 
        # The prompt allows standard shapes. We'll use a semi-circle approximation using a Circle and clipping or just positioning)
        body_circle = Circle(radius=1.4, color=WHITE, stroke_width=4)
        body_circle.next_to(head, DOWN, buff=0.1)
        # We only want the top half, but for simplicity in "Inner logic", we just group them.
        # To make it look like a bust, we can use a Rectangle to cover the bottom half if needed, 
        # but let's just keep it abstract line art.
        portrait_group = VGroup(frame, head, body_circle)
        portrait_group.move_to(LEFT * 2.5)
        # Text Labels
        name_text = Text("Henry Cavendish", font_size=32, color=WHITE)
        name_text.next_to(frame, DOWN, buff=0.3)
        # Hydrogen Info
        # Using MathTex for chemical formula as required
        h2_formula = MathTex(r"H_2", font_size=96, color=BLUE)
        h2_formula.next_to(frame, RIGHT, buff=2)
        h2_label = Text("Hydrogen Gas", font_size=36, color=BLUE)
        h2_label.next_to(h2_formula, DOWN, buff=0.3)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # Phase 1: Intro Cavendish (approx 3s)
        self.play(
            Create(frame),
            Create(head),
            Create(body_circle),
            Write(name_text),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            Write(h2_formula),
            FadeIn(h2_label, shift=UP),
            run_time=1.5,
            rate_func=smooth
        )
        # Phase 2: Transition to Balloons (approx 2s setup)
        # Target text for the top
        header_text = Text("Henry Cavendish - Hydrogen", font_size=40, color=YELLOW)
        header_text.to_edge(UP)
        # Define Balloon Creator Function
        def create_balloon(color, start_pos):
            # Balloon body: Stretched Circle
            balloon_body = Circle(radius=0.8, color=color, fill_opacity=0.7)
            balloon_body.scale([1, 1.3, 1]) # Make it oval
            # String
            string_start = balloon_body.get_bottom()
            string_end = string_start + DOWN * 1.5
            string = Line(string_start, string_end, color=GREY)
            # Group
            balloon = VGroup(balloon_body, string)
            balloon.move_to(start_pos)
            return balloon
        # Prepare Balloons
        colors = [RED, GREEN, BLUE, YELLOW, TEAL]
        balloons = VGroup()
        # Positions arranged at the bottom
        x_positions = [-4, -2, 0, 2, 4]
        for i, x_pos in enumerate(x_positions):
            c = colors[i % len(colors)]
            # Start slightly below screen to fly in
            pos = RIGHT * x_pos + DOWN * 2
            b = create_balloon(c, pos)
            balloons.add(b)
        # Execute Transition
        self.play(
            FadeOut(portrait_group),
            FadeOut(h2_formula),
            FadeOut(h2_label),
            ReplacementTransform(name_text, header_text),
            run_time=1.5,
            rate_func=smooth
        )
        # Phase 3: Balloons Floating (approx 5s)
        # Animate creation/appearance
        self.play(
            LaggedStart(
                *[GrowFromCenter(b) for b in balloons],
                lag_ratio=0.1
            ),
            run_time=1.5,
            rate_func=smooth
        )
        # Animate floating UP
        # We move them up by varying amounts to look natural
        anims = []
        for i, b in enumerate(balloons):
            # Calculate destination (off screen top)
            # Add some randomness to speed implicitly by distance
            distance = UP * (8 + (i % 2)) 
            anims.append(b.animate.shift(distance))
        self.play(
            *anims,
            run_time=4,
            rate_func=linear
        )
        # Final pause to fill time
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.028
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
