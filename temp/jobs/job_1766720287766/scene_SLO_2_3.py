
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
                # Inner logic for Scene 2: The Game of Guessing Where the Particle Is - Part 3
        # 1. SETUP OBJECTS
        # -----------------------------------------
        # The Environment
        floor = Line(start=LEFT * 7, end=RIGHT * 7).shift(DOWN * 2)
        floor.set_color(GREY)
        # The Bed (Simple geometric representation)
        bed_frame = VGroup(
            Line(LEFT * 4 + DOWN * 2, LEFT * 4 + DOWN * 0.5), # Left leg
            Line(RIGHT * 4 + DOWN * 2, RIGHT * 4 + DOWN * 0.5), # Right leg
            Line(LEFT * 4.2 + DOWN * 0.5, RIGHT * 4.2 + DOWN * 0.5) # Mattress line
        ).set_color(WHITE).set_stroke(width=4)
        # The "Blanket" (A cover over the area under the bed)
        blanket = Rectangle(width=7.5, height=1.5)
        blanket.move_to(DOWN * 1.25)
        blanket.set_fill(BLUE_E, opacity=0.9)
        blanket.set_stroke(WHITE, width=2)
        # The Probability Clouds (The Wave Function)
        # We create a cluster of semi-transparent dots to represent the "cloud"
        # Concentrated in the center (Gaussian distribution visual)
        clouds = VGroup()
        for _ in range(80):
            # Random position with gaussian concentration in center
            x_pos = np.random.normal(0, 1.2)
            y_pos = np.random.normal(-1.25, 0.3)
            # Clamp values to stay under bed
            x_pos = max(min(x_pos, 3.5), -3.5)
            y_pos = max(min(y_pos, -0.6), -1.9)
            dot = Dot(point=[x_pos, y_pos, 0], radius=0.15)
            dot.set_color(TEAL)
            dot.set_opacity(0.4)
            clouds.add(dot)
        # The "Brightest" center glow (to emphasize the peak probability)
        center_glow = Dot(point=[0, -1.25, 0], radius=0.8, color=TEAL).set_opacity(0.3)
        full_cloud_system = VGroup(center_glow, clouds)
        # The Child (Stick figure)
        head = Circle(radius=0.3, color=WHITE).set_fill(BLACK, opacity=1)
        head.shift(UP * 0.5 + LEFT * 5)
        body = Line(head.get_bottom(), head.get_bottom() + DOWN * 0.8)
        arms = Line(body.get_center() + LEFT * 0.3, body.get_center() + RIGHT * 0.3)
        legs = VGroup(
            Line(body.get_end(), body.get_end() + DL * 0.4),
            Line(body.get_end(), body.get_end() + DR * 0.4)
        )
        child = VGroup(head, body, arms, legs)
        child.shift(DOWN * 0.5) # Adjust height relative to floor
        # The Marble (The Particle)
        marble = Circle(radius=0.15, color=YELLOW, fill_opacity=1)
        marble.move_to(DOWN * 1.25 + RIGHT * 0.2) # Slightly off-center to show randomness
        # The Math
        math_text = MathTex(r"|\psi(x)|^2", color=TEAL)
        math_text.next_to(bed_frame, UP)
        # 2. ANIMATION SEQUENCE (Total ~11.2s)
        # -----------------------------------------
        # Initial State: Bed, Floor, Blanket are visible. 
        # The clouds are technically "there" but hidden by the blanket or represented by it.
        # For visualization, we show the blanket, then fading in the concept of the cloud.
        self.add(floor, bed_frame, blanket)
        self.play(FadeIn(child, shift=RIGHT), run_time=1.0)
        # Narration: "This math helps us guess the best place to look."
        # Action: Show the math and x-ray view of clouds through blanket
        self.play(
            Write(math_text),
            blanket.animate.set_opacity(0.3), # Make blanket see-through
            FadeIn(full_cloud_system),
            run_time=2.0,
            rate_func=linear
        )
        # Narration: "But here is the trick..."
        # Action: Child walks toward the center (brightest cloud)
        target_x = 0
        walk_anim = child.animate.shift(RIGHT * (target_x - child.get_center()[0] - 1.0)) # Stop slightly before center
        self.play(walk_anim, run_time=2.5, rate_func=smooth)
        # Narration: "...until we actually go and peek..."
        # Action: Child "lifts" the blanket. 
        # We animate the blanket moving UP and fading out, revealing the raw clouds for a split second
        self.play(
            blanket.animate.shift(UP * 2).set_opacity(0),
            child.animate.scale(1.1).set_color(YELLOW), # Highlight child's action
            run_time=1.5,
            rate_func=smooth
        )
        # Narration: "...the marble is sort of hiding in all those places..."
        # Action: Brief pause on the clouds
        self.wait(0.5)
        # Narration: "...at the exact same time!" (The Collapse)
        # Action: Instantly all clouds disappear/transform into the single marble
        # This is the Wavefunction Collapse
        collapse_group = VGroup(full_cloud_system, math_text) # The math disappears with the wave
        self.play(
            ReplacementTransform(full_cloud_system, marble),
            FadeOut(math_text),
            run_time=0.8,
            rate_func=linear
        )
        # Final reveal emphasis
        flash = Circle(radius=0.5, color=YELLOW).move_to(marble.get_center())
        self.play(
            FadeOut(flash, scale=2),
            marble.animate.scale(1.2),
            run_time=1.0
        )
        # Hold for remaining narration time
        self.wait(1.9)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.204
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
