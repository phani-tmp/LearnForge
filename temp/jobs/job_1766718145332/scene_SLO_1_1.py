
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
                # Scene 1: Tiny Things Move Like Wobbly Waves - Part 1
        # Duration: ~10.652 seconds
        # 1. MACRO WORLD SETUP
        # Create a wooden floor representation using GOLD color
        floor = Line(start=LEFT * 7, end=RIGHT * 7).shift(DOWN * 2).set_color(GOLD).set_stroke(width=5)
        # Create the red toy ball
        ball = Circle(radius=0.8).set_fill(RED, opacity=1).set_stroke(MAROON, width=4)
        ball.next_to(floor, UP, buff=0)
        # Create a simple shadow for geometric depth
        shadow = Ellipse(width=1.2, height=0.2).set_fill(BLACK, opacity=0.3).set_stroke(width=0)
        shadow.next_to(ball, DOWN, buff=-0.1) # Place slightly under the ball
        # Group the macro objects
        macro_group = VGroup(floor, shadow, ball)
        # ANIMATION 1: ESTABLISH SCENE (0s - 3.5s)
        # "Imagine you have a little toy ball. When you put it on the floor, it stays right there."
        self.play(
            Create(floor),
            FadeIn(shadow),
            DrawBorderThenFill(ball),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1.5)
        # ANIMATION 2: THE ZOOM (3.5s - 6.5s)
        # Zoom in extremely close until the ball disappears/consumes the screen
        # We simulate zoom by scaling the group up significantly and fading it out
        self.play(
            macro_group.animate.scale(40).set_opacity(0),
            run_time=3,
            rate_func=smooth
        )
        # 2. MICRO WORLD SETUP
        # "But super tiny things, smaller than dust, do not act like balls at all."
        particles = VGroup()
        for _ in range(40):
            # Random positions within the frame
            x_pos = np.random.uniform(-6, 6)
            y_pos = np.random.uniform(-3.5, 3.5)
            # Create glowing specks: A solid core with a translucent glow
            core = Dot(radius=0.04, color=WHITE).move_to([x_pos, y_pos, 0])
            glow = Dot(radius=0.12, color=BLUE).move_to([x_pos, y_pos, 0]).set_opacity(0.5)
            # Group individual particle components
            particle = VGroup(glow, core)
            particles.add(particle)
        # ANIMATION 3: REVEAL MICRO WORLD (6.5s - 8.0s)
        self.play(FadeIn(particles, lag_ratio=0.05), run_time=1.5)
        # ANIMATION 4: WOBBLY MOTION (8.0s - 10.652s)
        # Define a jitter function for Brownian-like motion
        def wobbly_motion(mobj, dt):
            # Random small displacement
            dx = np.random.uniform(-0.08, 0.08)
            dy = np.random.uniform(-0.08, 0.08)
            mobj.shift(RIGHT * dx + UP * dy)
        # Apply updater to all particles
        for p in particles:
            p.add_updater(wobbly_motion)
        # Let the chaotic motion play out
        self.wait(2.652)
        # Cleanup updaters to prevent memory issues in future scenes
        for p in particles:
            p.remove_updater(wobbly_motion)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.652
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
