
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
        # SETUP & ASSETS
        # ---------------------------------------------------------
        # Colors
        col_latent = BLUE
        col_rope = YELLOW
        col_text = WHITE
        # 1. The Latent Vector (Abstract Representation)
        # Represents the compressed meaning
        latent_rect = Rectangle(height=3.5, width=0.4, fill_color=col_latent, fill_opacity=0.8, color=col_latent)
        latent_label = MathTex(r"\mathbf{c}", color=WHITE).scale(0.7).next_to(latent_rect, UP, buff=0.2)
        latent_group = VGroup(latent_rect, latent_label)
        # 2. The RoPE Vector (Abstract Representation)
        # Represents positional information (Rotary)
        # A circle with a phasor vector to imply rotation
        rope_circle = Circle(radius=0.5, color=col_rope, stroke_width=4)
        rope_arrow = Arrow(start=ORIGIN, end=UP*0.5, color=col_rope, buff=0)
        rope_label = MathTex(r"\theta", color=col_rope).scale(0.6).next_to(rope_circle, UR, buff=0.1)
        rope_group = VGroup(rope_circle, rope_arrow, rope_label)
        # 3. The Metaphor Objects (File + Tag)
        # File Icon
        file_body = Rectangle(height=2.0, width=1.5, fill_color=col_latent, fill_opacity=0.5, color=col_latent)
        file_corner = Triangle(fill_color=BLACK, fill_opacity=1, color=col_latent).scale(0.2).align_to(file_body, UR)
        file_lines = VGroup(*[
            Line(start=LEFT*0.4, end=RIGHT*0.4, color=WHITE, stroke_width=2).shift(UP*0.4 - i*0.3)
            for i in range(4)
        ])
        file_lines.move_to(file_body.get_center())
        file_icon = VGroup(file_body, file_lines)
        # Tag Icon
        tag_circle = Circle(radius=0.4, fill_color=col_rope, fill_opacity=0.2, color=col_rope)
        tag_text = MathTex(r"5", color=WHITE).scale(0.8).move_to(tag_circle)
        tag_string = Line(start=file_body.get_right(), end=tag_circle.get_left(), color=WHITE, stroke_width=2)
        tag_group = VGroup(tag_string, tag_circle, tag_text) # Group string and tag
        # Text Overlays
        title_text = Text("Decoupled RoPE", font_size=36, color=col_rope).to_edge(UP)
        subtitle_text = Text("Position Preserved", font_size=28, color=WHITE).next_to(title_text, DOWN)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (~27 Seconds)
        # ---------------------------------------------------------
        # --- Phase 1: The Risk (0-7s) ---
        # The latent vector enters, looking isolated.
        latent_group.move_to(LEFT * 4)
        self.play(
            latent_group.animate.move_to(LEFT * 2),
            rate_func=smooth,
            run_time=3
        )
        # Visualizing "Loss of Order": The vector wobbles/blurs
        question_mark = MathTex(r"?", color=RED).scale(1.5).next_to(latent_group, RIGHT)
        self.play(
            latent_group.animate.rotate(0.1).set_opacity(0.5),
            FadeIn(question_mark, shift=UP),
            rate_func=linear,
            run_time=1.5
        )
        self.play(
            latent_group.animate.rotate(-0.2).set_opacity(0.8), # Wiggle back
            rate_func=linear,
            run_time=1.5
        )
        self.play(
            latent_group.animate.rotate(0.1), # Reset rotation
            FadeOut(question_mark),
            run_time=1
        )
        # --- Phase 2: The Solution (7-15s) ---
        # RoPE enters as a separate entity (Decoupled)
        rope_group.move_to(UP * 2 + RIGHT * 2)
        # Animate RoPE spinning while moving into place
        # We use an updater for the spin to keep it continuous
        rope_arrow.add_updater(lambda m, dt: m.rotate(2*dt, about_point=rope_circle.get_center()))
        self.play(
            Write(title_text),
            rope_group.animate.next_to(latent_group, RIGHT, buff=1.0),
            rate_func=smooth,
            run_time=4
        )
        # Add a bracket or line showing they are paired but separate
        brace = Brace(VGroup(latent_group, rope_group), DOWN, color=GREY)
        brace_text = brace.get_text("Content + Position").scale(0.6)
        self.play(
            Create(brace),
            Write(brace_text),
            run_time=3
        )
        rope_arrow.clear_updaters() # Stop spin for transform
        # --- Phase 3: The Metaphor (15-22s) ---
        # Transform Abstract Math -> Concrete Metaphor (File + Tag)
        # Prepare target positions
        center_group = VGroup(file_icon, tag_group).arrange(RIGHT, buff=0.5).move_to(ORIGIN)
        tag_group.next_to(file_icon, RIGHT, buff=0.2)
        # We need to group the abstract objects to transform them cleanly
        abstract_group = VGroup(latent_group, rope_group, brace, brace_text)
        # Text update
        self.play(
            Write(subtitle_text),
            run_time=1
        )
        # The Transformation
        self.play(
            ReplacementTransform(latent_group, file_icon),
            ReplacementTransform(rope_group, tag_group),
            FadeOut(brace),
            FadeOut(brace_text),
            run_time=3,
            rate_func=smooth
        )
        # Emphasize the tag functionality
        self.play(
            Indicate(tag_group, color=col_rope, scale_factor=1.2),
            run_time=2
        )
        # --- Phase 4: Forward Pass (22-27s) ---
        # The coupled system moves forward (Right)
        final_group = VGroup(file_icon, tag_group)
        # Create a "Sentence" line to show where it sits
        sentence_line = NumberLine(
            x_range=[0, 10, 1],
            length=10, 
            color=GREY, 
            include_numbers=True,
            font_size=24
        ).shift(DOWN * 2)
        self.play(
            Create(sentence_line),
            run_time=2
        )
        # Move the file/tag to position 5 on the number line
        target_pos = sentence_line.number_to_point(5) + UP * 1.5
        self.play(
            final_group.animate.move_to(target_pos),
            # Create a dashed line connecting tag to number line
            Create(DashedLine(start=target_pos + DOWN*0.8, end=sentence_line.number_to_point(5), color=col_rope)),
            run_time=3,
            rate_func=smooth
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 27.02
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
