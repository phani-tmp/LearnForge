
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # ---------------------------------------------------------
        # SETUP: Define Objects & Positions
        # ---------------------------------------------------------
        # Positions
        human_pos = UP * 2
        chimp_pos = DL * 2.5
        bonobo_pos = DR * 2.5
        # 1. Create Figures (Stylized Nodes)
        # Human Node
        human_circle = Circle(radius=0.7, color=BLUE, fill_opacity=0.3)
        human_label = Text("Human", font_size=24).next_to(human_circle, UP)
        human_group = VGroup(human_circle, human_label).move_to(human_pos)
        # Chimp Node
        chimp_circle = Circle(radius=0.7, color=GREEN, fill_opacity=0.3)
        chimp_label = Text("Chimp", font_size=24).next_to(chimp_circle, DOWN)
        chimp_group = VGroup(chimp_circle, chimp_label).move_to(chimp_pos)
        # Bonobo Node
        bonobo_circle = Circle(radius=0.7, color=TEAL, fill_opacity=0.3)
        bonobo_label = Text("Bonobo", font_size=24).next_to(bonobo_circle, DOWN)
        bonobo_group = VGroup(bonobo_circle, bonobo_label).move_to(bonobo_pos)
        # ---------------------------------------------------------
        # ANIMATION SECTION
        # ---------------------------------------------------------
        # Phase 1: Intro Figures (0s - 4s)
        # Narration: "Among the Great Apes, our closest living relatives..."
        self.play(
            FadeIn(human_group, shift=DOWN),
            run_time=1.5
        )
        self.play(
            FadeIn(chimp_group, shift=RIGHT),
            FadeIn(bonobo_group, shift=LEFT),
            run_time=1.5
        )
        self.wait(1.0)
        # Phase 2: DNA Connections (4s - 9s)
        # Narration: "...we share approximately ninety-eight to ninety-nine percent..."
        # Helper function to create a stylized DNA segment
        def create_dna_bridge(start_point, end_point, length_scale=1.0):
            # Calculate angle and midpoint
            vector = end_point - start_point
            midpoint = (start_point + end_point) / 2
            angle = np.arctan2(vector[1], vector[0])
            length = np.linalg.norm(vector)
            # Create the DNA VGroup horizontally first
            # Two sine waves + rungs
            dna_group = VGroup()
            # Parameters
            freq = 2 * PI  # One full twist per unit
            amp = 0.2
            num_rungs = 15
            # Create points for waves
            x_values = np.linspace(-length/2 + 0.8, length/2 - 0.8, 50) # Padding for circles
            # Strand 1
            points1 = [
                [x, amp * np.sin(freq * x), 0] for x in x_values
            ]
            strand1 = VMobject().set_points_smoothly(points1).set_color(RED)
            # Strand 2 (Phase shifted)
            points2 = [
                [x, amp * np.sin(freq * x + PI), 0] for x in x_values
            ]
            strand2 = VMobject().set_points_smoothly(points2).set_color(YELLOW)
            # Rungs
            rungs = VGroup()
            rung_x = np.linspace(-length/2 + 0.8, length/2 - 0.8, num_rungs)
            for x in rung_x:
                y1 = amp * np.sin(freq * x)
                y2 = amp * np.sin(freq * x + PI)
                rungs.add(Line(
                    start=[x, y1, 0], 
                    end=[x, y2, 0], 
                    color=WHITE, 
                    stroke_width=2,
                    stroke_opacity=0.6
                ))
            dna_group.add(strand1, strand2, rungs)
            # Rotate and Move
            dna_group.rotate(angle)
            dna_group.move_to(midpoint)
            return dna_group
        # Create the DNA objects
        dna_human_chimp = create_dna_bridge(human_circle.get_center(), chimp_circle.get_center())
        dna_human_bonobo = create_dna_bridge(human_circle.get_center(), bonobo_circle.get_center())
        # Animate creation
        self.play(
            Create(dna_human_chimp),
            Create(dna_human_bonobo),
            run_time=3.0,
            rate_func=smooth
        )
        self.wait(2.0)
        # Phase 3: Text Statistics (9s - 12.7s)
        # Narration: "...highlighting a profound genetic link."
        # Create Text
        percentage_text = Text("98-99%", font_size=48, color=YELLOW)
        shared_text = Text("Shared DNA", font_size=32, color=WHITE)
        text_group = VGroup(percentage_text, shared_text).arrange(DOWN)
        # Position in the center of the triangle
        triangle_center = (human_pos + chimp_pos + bonobo_pos) / 3
        text_group.move_to(triangle_center)
        # Background for text to make it pop
        bg_rect = Rectangle(
            width=text_group.width + 0.5, 
            height=text_group.height + 0.5, 
            color=BLACK, 
            fill_opacity=0.8,
            stroke_width=0
        ).move_to(text_group.get_center())
        self.play(
            FadeIn(bg_rect),
            Write(text_group),
            run_time=1.5
        )
        # Pulse animation for emphasis
        self.play(
            text_group.animate.scale(1.1),
            run_time=1.0,
            rate_func=there_and_back
        )
        # Final wait to reach ~12.764s
        self.wait(1.264)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.764
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
