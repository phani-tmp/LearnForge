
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
        # SCENE SETUP: Introduction to DeepSeek-V3 (MLA)
        # Narrative: "DeepSeek-V3 uses Multi-head Latent Attention..."
        # ---------------------------------------------------------
        # 1. Title
        title = Text("Multi-head Latent Attention (MLA)", font_size=42, color=BLUE_B)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.5)
        # 2. Funnel Architecture Visualization
        # Narrative: "Think of this as a super-efficient compression algorithm..."
        # Coordinates for the funnel shape
        x_left, x_neck_l, x_neck_r, x_right = -6, -1.5, 1.5, 6
        y_wide, y_narrow = 2.5, 0.5
        # Define the geometric boundaries
        # Use VGroup for the structure
        funnel_structure = VGroup()
        # UP boundary
        funnel_structure.add(Line([x_left, y_wide, 0], [x_neck_l, y_narrow, 0], color=GREY_B))
        funnel_structure.add(Line([x_neck_l, y_narrow, 0], [x_neck_r, y_narrow, 0], color=GREY_B))
        funnel_structure.add(Line([x_neck_r, y_narrow, 0], [x_right, y_wide, 0], color=GREY_B))
        # DOWN boundary
        funnel_structure.add(Line([x_left, -y_wide, 0], [x_neck_l, -y_narrow, 0], color=GREY_B))
        funnel_structure.add(Line([x_neck_l, -y_narrow, 0], [x_neck_r, -y_narrow, 0], color=GREY_B))
        funnel_structure.add(Line([x_neck_r, -y_narrow, 0], [x_right, -y_wide, 0], color=GREY_B))
        self.play(Create(funnel_structure), run_time=2, rate_func=smooth)
        # 3. Input Data Streams (Wide)
        # Narrative: "Data streams flowing into a funnel..."
        input_lines = VGroup()
        num_streams = 8
        colors = [TEAL, BLUE, BLUE_A, TEAL_A]
        for i in range(num_streams):
            # Calculate y positions
            alpha = i / (num_streams - 1)
            y_start = -2.0 + (4.0 * alpha) # Range -2 to 2
            y_end = -0.4 + (0.8 * alpha)   # Range -0.4 to 0.4
            line = Line(
                start=[x_left, y_start, 0], 
                end=[x_neck_l, y_end, 0], 
                color=colors[i % len(colors)],
                stroke_width=3
            )
            input_lines.add(line)
        label_input = Text("Context Stream", font_size=24, color=TEAL).next_to(input_lines, UP, buff=0.2).shift(LEFT*2)
        self.play(
            LaggedStart(*[Create(l) for l in input_lines], lag_ratio=0.1),
            FadeIn(label_input),
            run_time=3,
            rate_func=linear
        )
        # 4. Compression / Latent Vector
        # Narrative: "The funnel compresses the wide streams into a tight, single beam..."
        # The compressed beam in the ORIGIN
        latent_beam = Rectangle(
            width=(x_neck_r - x_neck_l), 
            height=0.8, 
            color=YELLOW, 
            fill_color=YELLOW, 
            fill_opacity=0.3
        ).move_to(ORIGIN)
        latent_core_line = Line([x_neck_l, 0, 0], [x_neck_r, 0, 0], color=WHITE, stroke_width=6)
        label_latent = Text("Latent Vector", font_size=24, color=YELLOW).next_to(latent_beam, UP, buff=0.2)
        # Math for compression
        # MLA compresses Key-Value (KV) cache
        math_compression = MathTex(
            r"\mathbf{c}_t = \text{Compress}(\mathbf{K}_t, \mathbf{V}_t)",
            font_size=32,
            color=YELLOW_A
        ).next_to(latent_beam, DOWN, buff=0.5)
        self.play(
            ReplacementTransform(input_lines.copy(), latent_beam), # Visual morph
            FadeIn(latent_core_line),
            Write(label_latent),
            run_time=2
        )
        self.play(Write(math_compression), run_time=1.5)
        # 5. Expansion / Efficient Retrieval
        # Narrative: "Expands back out... efficient memory retrieval."
        output_lines = VGroup()
        for i in range(num_streams):
            alpha = i / (num_streams - 1)
            y_start = -0.4 + (0.8 * alpha)
            y_end = -2.0 + (4.0 * alpha)
            line = Line(
                start=[x_neck_r, y_start, 0], 
                end=[x_right, y_end, 0], 
                color=GREEN,
                stroke_width=3
            )
            output_lines.add(line)
        label_output = Text("Retrieval", font_size=24, color=GREEN).next_to(output_lines, UP, buff=0.2).shift(RIGHT*2)
        # Math for Memory Efficiency
        math_memory = MathTex(
            r"\text{Cache Size} \ll \text{Standard}",
            font_size=32,
            color=RED
        ).next_to(math_compression, DOWN, buff=0.2)
        self.play(
            Create(output_lines, run_time=2, rate_func=linear),
            FadeIn(label_output),
            latent_beam.animate.set_fill(opacity=0.6) # Pulse effect
        )
        self.play(Write(math_memory), run_time=1.5)
        # 6. Continuous Flow Visualization (The "Super-efficient" part)
        # Narrative: "Process information faster... handle longer conversations."
        # Create tracers that move through the whole pipeline
        tracers = []
        for i in range(5):
            # Define a path for each tracer
            alpha = i / 4.0
            y_in = -2.0 + 4.0 * alpha
            y_neck = -0.2 + 0.4 * alpha # Tighter neck for tracers
            y_out = -2.0 + 4.0 * alpha
            # Path points
            p1 = [x_left, y_in, 0]
            p2 = [x_neck_l, y_neck, 0]
            p3 = [x_neck_r, y_neck, 0]
            p4 = [x_right, y_out, 0]
            path = VMobject()
            path.set_points_as_corners([p1, p2, p3, p4])
            dot = Dot(radius=0.08, color=WHITE)
            # Add a glowing tail (optional, but keeping it simple for stability)
            tracers.append(MoveAlongPath(dot, path, run_time=4, rate_func=linear))
        # Play tracers with a lag
        self.play(
            AnimationGroup(*tracers, lag_ratio=0.3),
            run_time=5
        )
        # 7. Conclusion and Fade Out
        self.wait(2)
        # Group everything for clean fadeout
        full_scene = VGroup(
            title, funnel_structure, input_lines, label_input,
            latent_beam, latent_core_line, label_latent, math_compression,
            output_lines, label_output, math_memory
        )
        self.play(FadeOut(full_scene), run_time=2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.996
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
