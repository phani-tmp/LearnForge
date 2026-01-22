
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
                # Scene: Introduction to Acids and Bases through Taste and Touch - Part 2
        # Visuals: Top-down view of turmeric powder on a plate, soapy water added, color change to red.
        # 1. Setup Objects
        # The Plate
        plate = Circle(radius=2.5, color=WHITE, fill_opacity=0.1, stroke_width=4)
        # The Turmeric Powder (Simulated with random dots for a particle effect)
        turmeric_particles = VGroup()
        for _ in range(400):
            # Create a cluster distribution
            r = 1.2 * np.sqrt(random.random())  # Sqrt for uniform circular distribution
            theta = 2 * PI * random.random()
            point = r * np.array([np.cos(theta), np.sin(theta), 0])
            # Randomize slightly for texture
            dot = Dot(point=point, radius=0.04, color=YELLOW)
            turmeric_particles.add(dot)
        # Labels
        label_turmeric = MathTex(r"\text{Turmeric Powder}").next_to(plate, DOWN)
        label_soap = MathTex(r"\text{Soapy Water (Base)}").to_corner(UL)
        label_magic = MathTex(r"\text{Magic of Bases!}").scale(1.5).set_color(RED).to_edge(UP)
        label_explanation = MathTex(r"\text{Turmeric} + \text{Base} \rightarrow \text{Red}").scale(0.8).next_to(label_magic, DOWN)
        # The Spoon and Liquid
        spoon_bowl = Ellipse(width=1, height=0.6, color=GREY_C, fill_opacity=1).move_to(UP*2 + RIGHT*2)
        spoon_handle = Line(spoon_bowl.get_center(), spoon_bowl.get_center() + UR*2, color=GREY_C, stroke_width=8)
        spoon = VGroup(spoon_handle, spoon_bowl)
        # Liquid Stream
        stream_start = spoon_bowl.get_bottom()
        stream_end = ORIGIN # Center of the pile
        liquid_stream = Line(stream_start, stream_end, color=TEAL_A, stroke_width=6, stroke_opacity=0.6)
        # 2. Animation Sequence
        # Phase 1: Introduction (0s - 4s)
        self.play(
            Create(plate),
            FadeIn(turmeric_particles, lag_ratio=0.01),
            run_time=2.5,
            rate_func=smooth
        )
        self.play(Write(label_turmeric), run_time=1.5)
        # Phase 2: Adding Soap (4s - 8s)
        # Move spoon in
        self.play(
            FadeIn(spoon, shift=DL),
            Write(label_soap),
            run_time=1.5
        )
        # Tilt spoon slightly and pour
        self.play(
            Rotate(spoon, angle=-PI/6, about_point=spoon_bowl.get_center()),
            run_time=0.5
        )
        self.play(
            Create(liquid_stream),
            run_time=0.5
        )
        self.wait(1.5) # Let the liquid "hit" the powder
        # Phase 3: The Chemical Reaction (8s - 12s)
        # Liquid fades out, particles turn RED
        self.play(
            FadeOut(liquid_stream),
            FadeOut(spoon),
            FadeOut(label_soap),
            turmeric_particles.animate.set_color(RED_E), # Deep red/maroon
            run_time=2.5,
            rate_func=linear
        )
        self.wait(0.5)
        # Phase 4: Conclusion/Explanation (12s - 16s)
        self.play(
            ReplacementTransform(label_turmeric, label_magic),
            run_time=1.5
        )
        # Highlight the change with a box or arrow if needed, but text is clear
        self.play(
            Write(label_explanation),
            run_time=1.5
        )
        self.wait(1.052) # Padding to reach ~16.052s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.052
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
