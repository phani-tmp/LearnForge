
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
        # VISUAL PLAN:
                # 1. Background: A stylized nursery room (Wall, Floor, Toys).
                # 2. Subject: A glowing particle ball (Yellow Dot with Glow).
                # 3. Action: The ball enters, bounces playfully in arcs, then stops at the center.
                # 4. Effect: The ball pulses softly to indicate energy/magic.
                # --- Scene Setup ---
                # 1. Background (Nursery)
                # Using a dark teal for the wall to keep it comfortable for the eyes (3b1b style)
                # but suggestive of a room.
                wall = Rectangle(width=16, height=9)
                wall.set_fill(color=TEAL_E, opacity=1)
                wall.set_stroke(width=0)
                # Floor
                floor = Rectangle(width=16, height=3)
                floor.set_fill(color=GREY_D, opacity=1)
                floor.set_stroke(width=0)
                floor.align_to(wall, DOWN)
                background_group = VGroup(wall, floor)
                # 2. Toys (Geometric shapes in background)
                # A square block
                block = Square(side_length=1.2)
                block.set_fill(BLUE_D, 0.7).set_stroke(WHITE, 2)
                block.move_to(DL * 3 + UP * 0.6 + RIGHT * 1) # Position on floor
                # A triangular roof/block on top
                roof = Triangle()
                roof.match_width(block).scale(1.1)
                roof.set_fill(RED_D, 0.7).set_stroke(WHITE, 2)
                roof.next_to(block, UP, buff=0)
                # A ball toy
                toy_ball = Circle(radius=0.4)
                toy_ball.set_fill(GREEN_D, 0.7).set_stroke(WHITE, 2)
                toy_ball.next_to(block, RIGHT, buff=0.2).align_to(block, DOWN)
                toys = VGroup(block, roof, toy_ball)
                # 3. The Magic Particle
                # Core dot
                core = Dot(radius=0.15, color=YELLOW)
                # Inner glow
                glow_inner = Circle(radius=0.3, color=YELLOW)
                glow_inner.set_fill(YELLOW, 0.4).set_stroke(width=0)
                # Outer glow
                glow_outer = Circle(radius=0.6, color=YELLOW)
                glow_outer.set_fill(YELLOW, 0.2).set_stroke(width=0)
                particle = VGroup(glow_outer, glow_inner, core)
                particle.move_to(LEFT * 5 + UP * 2) # Start off-center
                # --- Animation Sequence ---
                # Segment 1: Intro (approx 1.5s)
                # Fade in the room elements
                self.play(
                    FadeIn(background_group),
                    FadeIn(toys),
                    run_time=1.5
                )
                # Segment 2: Playful Bouncing (approx 5.5s)
                # "Imagine a tiny, magical ball."
                self.play(FadeIn(particle), run_time=1.0)
                # Bounce 1: Arc to the right
                self.play(
                    particle.animate.move_to(UR * 2 + RIGHT),
                    path_arc=-1.0, # Negative arc for a 'hop' effect
                    run_time=1.5,
                    rate_func=smooth
                )
                # Bounce 2: Dip down towards the floor
                self.play(
                    particle.animate.move_to(DOWN * 1.5),
                    path_arc=0.5,
                    run_time=1.5,
                    rate_func=smooth
                )
                # Bounce 3: Move towards center with energy
                self.play(
                    particle.animate.move_to(ORIGIN),
                    path_arc=-0.5,
                    run_time=1.5,
                    rate_func=ease_out_back # Overshoot slightly to look playful
                )
                # Segment 3: Pause and Glow (approx 5.4s)
                # "The ball pauses in the center, glowing softly."
                # Create a breathing/pulsing effect
                self.play(
                    glow_outer.animate.scale(1.2).set_opacity(0.3),
                    glow_inner.animate.scale(1.1).set_opacity(0.5),
                    run_time=2.0,
                    rate_func=there_and_back
                )
                # Second pulse, slightly different to feel organic
                self.play(
                    glow_outer.animate.scale(1.15).set_opacity(0.25),
                    core.animate.set_color(WHITE), # Core gets brighter
                    run_time=2.0,
                    rate_func=there_and_back
                )
                # Final gentle drift to keep scene alive
                self.play(
                    particle.animate.shift(UP * 0.1),
                    run_time=1.4,
                    rate_func=sine_io
                )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.428
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
