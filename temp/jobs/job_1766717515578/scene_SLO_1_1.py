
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
                # Scene 1: The Magic Wiggle (Tiny things are like ripples, not marbles) - Part 1
        # Duration: ~11.42 seconds
        # 1. Setup Objects
        # The Floor
        floor = Line(start=LEFT * 7 + DOWN * 2, end=RIGHT * 7 + DOWN * 2, color=GREY)
        # The Marble
        # A blue circle with a white sheen to look spherical
        marble_body = Circle(radius=0.4, color=BLUE, fill_opacity=1, fill_color=BLUE)
        # Add a reflection (sheen) to the top-left
        marble_sheen = Ellipse(width=0.2, height=0.1, color=WHITE, fill_opacity=0.6)
        marble_sheen.move_to(marble_body.get_center() + UL * 0.2)
        # Add a subtle internal line so we can see the rotation
        marble_marker = Line(ORIGIN, UP * 0.4, color=BLUE_E).set_stroke(width=2)
        marble = VGroup(marble_body, marble_sheen, marble_marker)
        # Position marble on the floor, to the left
        marble.move_to(LEFT * 4 + DOWN * 2 + UP * 0.4)
        # The Hand/Finger (Abstracted as a rounded teal shape)
        finger = RoundedRectangle(corner_radius=0.2, height=0.5, width=1.5, color=TEAL, fill_opacity=1)
        finger.next_to(marble, LEFT, buff=0.5)
        # The Path (Dashed Line)
        # Define start and end points for the roll
        start_point = marble.get_bottom()
        end_point = start_point + RIGHT * 7
        path_trace = DashedLine(start=start_point, end=end_point, color=YELLOW, dashed_ratio=0.6)
        # The Label
        arrow = Arrow(start=end_point + UP * 2, end=end_point + UP * 0.4, color=WHITE, buff=0.1)
        label = Text("Exactly here!", font_size=36, color=WHITE).next_to(arrow, UP)
        # 2. Animations
        # Narration: "Imagine you have a shiny blue marble in your room."
        # Action: Fade in floor and marble.
        self.play(
            Create(floor),
            FadeIn(marble, shift=DOWN),
            run_time=1.5
        )
        # Narration: "When you put it on the floor, it stays right there."
        # Action: Marble sits still.
        self.wait(1.5)
        # Narration: "If you roll it..."
        # Action: Finger enters and touches marble.
        self.play(
            FadeIn(finger, shift=RIGHT),
            finger.animate.next_to(marble, LEFT, buff=0),
            run_time=1.0,
            rate_func=smooth
        )
        # Action: Rolling Sequence
        # Calculate rotation angle: Distance / Radius = Radians
        distance = 7
        radius = 0.4
        angle = -distance / radius # Negative for clockwise
        # Group animation: Marble moves/rotates, Finger pushes then fades, Trace appears
        self.play(
            marble.animate.shift(RIGHT * distance).rotate(angle),
            # Finger pushes for a bit then fades out (simulating a push off)
            AnimationGroup(
                finger.animate(run_time=1.5).shift(RIGHT * 2).set_opacity(0),
            ),
            Create(path_trace),
            run_time=4.0,
            rate_func=linear # Constant speed for the rolling physics
        )
        # Narration: "...you can point your finger and say, 'Look, exactly there it is!'"
        # Action: Show arrow and label pointing to the final position.
        self.play(
            GrowArrow(arrow),
            Write(label),
            run_time=1.5
        )
        # Hold for narration to finish
        self.wait(2.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.42
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
