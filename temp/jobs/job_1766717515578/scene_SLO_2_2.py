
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
                # Scene 2: The Hide and Seek Game - Part 2
        # Narration: "You cannot see the marble right now, so you have to guess. 
        # It might be behind the big sofa, or it might be under the rug. 
        # It is like a giant cloud of 'maybe' covers the whole floor."
        # Setup the room elements (Top-down view)
        # Sofa: Composite shape
        sofa_body = Rectangle(width=4.5, height=1.5, color=BLUE_E, fill_opacity=0.8)
        sofa_back = Rectangle(width=4.5, height=0.4, color=BLUE_D, fill_opacity=0.9).align_to(sofa_body, UP)
        sofa_left_arm = Rectangle(width=0.4, height=1.5, color=BLUE_D, fill_opacity=0.9).align_to(sofa_body, LEFT)
        sofa_right_arm = Rectangle(width=0.4, height=1.5, color=BLUE_D, fill_opacity=0.9).align_to(sofa_body, RIGHT)
        sofa_group = VGroup(sofa_body, sofa_back, sofa_left_arm, sofa_right_arm).shift(UP * 2)
        # Rug: Simple rounded rectangle
        rug = RoundedRectangle(corner_radius=0.5, width=6, height=3.5, color=TEAL_E, fill_opacity=0.6).shift(DOWN * 1)
        # Group room elements
        room_elements = VGroup(rug, sofa_group)
        # Create the "Cloud of Maybe"
        # We use many semi-transparent circles to simulate fog
        cloud_particles = VGroup()
        for _ in range(40):
            radius = random.uniform(0.8, 1.5)
            # Random positions covering the rug and sofa area
            x_pos = random.uniform(-3.5, 3.5)
            y_pos = random.uniform(-3, 3)
            opacity = random.uniform(0.1, 0.2)
            particle = Circle(radius=radius, color=GREY_A, fill_opacity=opacity, stroke_width=0)
            particle.move_to([x_pos, y_pos, 0])
            cloud_particles.add(particle)
        # Create floating question marks (using Text as required)
        question_marks = VGroup()
        positions = [
            UP * 2.5, UP * 1.5 + LEFT * 1, UP * 2 + RIGHT * 1.5, # Near Sofa
            DOWN * 1, DOWN * 0.5 + LEFT * 2, DOWN * 1.5 + RIGHT * 2, # Near Rug
            ORIGIN, DOWN * 2
        ]
        for pos in positions:
            qm = Text("?", color=YELLOW).scale(1.5)
            qm.move_to(pos)
            # Randomize initial rotation slightly for organic feel
            qm.rotate(random.uniform(-0.2, 0.2))
            question_marks.add(qm)
        # Text label
        maybe_text = Text("MAYBE", font_size=60, weight="BOLD", color=WHITE).set_opacity(0.8)
        maybe_text.set_z_index(2) # Ensure it sits on top of fog but below question marks
        # ANIMATION SEQUENCE (Total approx 11.5s)
        # 1. Reveal the room (0s - 2s)
        self.play(FadeIn(room_elements), run_time=2, rate_func=smooth)
        # 2. The Fog rolls in (2s - 6s)
        # "You cannot see the marble... guess... behind sofa... under rug..."
        # We animate the cloud fading in and scaling slightly to look like it's expanding
        self.play(
            FadeIn(cloud_particles, lag_ratio=0.1),
            cloud_particles.animate.scale(1.1),
            run_time=4,
            rate_func=linear
        )
        # 3. The "Maybe" Concept (6s - 8s)
        # "It is like a giant cloud of 'maybe'..."
        self.play(
            Write(maybe_text),
            cloud_particles.animate.set_color(GREY_B), # Slight color shift to indicate density
            run_time=2,
            rate_func=smooth
        )
        # 4. Question Marks and Shimmer (8s - 11.5s)
        # "...covers the whole floor."
        # Fade out the text "MAYBE" into scattered question marks
        self.play(
            ReplacementTransform(maybe_text, question_marks),
            # Subtle breathing effect for the cloud to make it "shimmer"
            cloud_particles.animate.scale(0.95).rotate(0.05),
            run_time=3.5,
            rate_func=smooth
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.444
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
