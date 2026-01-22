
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
                # Scene 1: The Magic Wiggle (Tiny things are like ripples, not marbles) - Part 2
        # Initial Setup: Create the marble (a "solid" particle representation)
        marble = Circle(radius=1.0, color=WHITE, fill_color=GREY, fill_opacity=1.0)
        marble.set_stroke(width=4)
        # Add a simple glint to simulate a spherical surface
        glint = Ellipse(width=0.4, height=0.2, color=WHITE, fill_opacity=0.6).move_to(UR * 0.4)
        marble_group = VGroup(marble, glint)
        self.add(marble_group)
        # Animation 1: Zoom in on the marble until it disappears
        # Narration: "But the tiniest things in the universe, the building blocks of everything, are magical."
        # We scale the marble up massively to simulate the camera moving into it, fading it out.
        self.play(
            marble_group.animate.scale(40).set_opacity(0),
            run_time=3.0,
            rate_func=smooth
        )
        self.remove(marble_group)
        # Animation 2: Replace the marble with a blue water puddle
        # Narration: "They do not sit still like marbles."
        puddle = Circle(radius=3.5, color=BLUE, fill_color=BLUE, fill_opacity=0.4)
        self.play(
            FadeIn(puddle),
            run_time=1.5,
            rate_func=smooth
        )
        # Animation 3: A drop falls in
        # Narration: "They act like splashy ripples in a rain puddle."
        drop = Circle(radius=0.15, color=BLUE_E, fill_color=BLUE_E, fill_opacity=1)
        drop.move_to(UP * 4)
        self.play(
            drop.animate.move_to(ORIGIN),
            run_time=0.8,
            rate_func=linear
        )
        self.remove(drop) # The drop merges into the puddle
        # Animation 4: Circular ripples spreading outward
        # We create a VGroup of circles that will expand and fade out
        ripples = VGroup()
        for _ in range(5):
            # Start small at the center
            r = Circle(radius=0.1, color=WHITE, stroke_width=3)
            ripples.add(r)
        # Animate the ripples expanding one after another using AnimationGroup with lag_ratio
        self.play(
            AnimationGroup(
                *[
                    # Scale up and fade out stroke
                    r.animate.scale(35).set_stroke(opacity=0)
                    for r in ripples
                ],
                lag_ratio=0.4,
                run_time=5.3,
                rate_func=linear
            )
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.628
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
