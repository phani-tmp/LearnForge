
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
        # 1. Setup Objects
        # ---------------------------------------------------------
        # Content Key Vector (Visualized as a column)
        # Represents the semantic content part (Up-Projected)
        k_c_rect = Rectangle(width=1.2, height=3.0, color=BLUE, fill_opacity=0.6)
        k_c_text = Text("k_C", font_size=36, color=WHITE).move_to(k_c_rect.get_center())
        # Label above
        k_c_desc = Text("Content", font_size=24, color=BLUE_A).next_to(k_c_rect, UP, buff=0.1)
        k_c_group = VGroup(k_c_rect, k_c_text, k_c_desc)
        # RoPE Key Vector (Visualized as a smaller column)
        # Represents the positional part
        k_r_rect = Rectangle(width=1.2, height=1.5, color=GREEN, fill_opacity=0.6)
        k_r_text = Text("k_R", font_size=36, color=WHITE).move_to(k_r_rect.get_center())
        # Label below
        k_r_desc = Text("RoPE", font_size=24, color=GREEN_A).next_to(k_r_rect, DOWN, buff=0.1)
        k_r_group = VGroup(k_r_rect, k_r_text, k_r_desc)
        # Initial Positions: Separated horizontally
        k_c_group.move_to(LEFT * 3)
        k_r_group.move_to(RIGHT * 3)
        # 2. Animations
        # ---------------------------------------------------------
        # Phase 1: Introduce the parts (0s - 3.5s)
        self.wait(0.5)
        self.play(FadeIn(k_c_group, shift=RIGHT), run_time=1.5)
        self.play(FadeIn(k_r_group, shift=LEFT), run_time=1.5)
        # Phase 2: Concatenation (3.5s - 5.5s)
        # Move them to the center to form a single vertical stack
        # Math for alignment:
        # k_c (h=3.0) sits on top of k_r (h=1.5). Total H = 4.5.
        # Center of stack should be near ORIGIN.
        # Top Y = 2.25, Bottom Y = -2.25.
        # k_c center = 2.25 - 1.5 = 0.75
        # k_r center = -2.25 + 0.75 = -1.5
        target_c_pos = UP * 0.75
        target_r_pos = DOWN * 1.5
        self.play(
            k_c_group.animate.move_to(target_c_pos),
            k_r_group.animate.move_to(target_r_pos),
            run_time=2.0
        )
        # Phase 3: Brace and Label (5.5s - 7.5s)
        # Create a brace to show they are now one vector
        full_stack = VGroup(k_c_rect, k_r_rect)
        brace = Brace(full_stack, direction=RIGHT, color=YELLOW, buff=0.2)
        brace_text = Text("Final Key Vector", font_size=24, color=YELLOW).next_to(brace, RIGHT)
        self.play(
            Create(brace),
            Write(brace_text),
            run_time=2.0
        )
        # Phase 4: The Equation (7.5s - 11.5s)
        # Using MarkupText for subscripts/superscripts to avoid LaTeX
        # k_{t,i} = [ k_{t,i}^C ; k_t^R ]
        # Note: Using standard unicode characters or simple markup
        equation_text = MarkupText(
            "k<sub>t,i</sub> = [ k<sub>t,i</sub><sup>C</sup> ; k<sub>t</sub><sup>R</sup> ]",
            font_size=36
        )
        equation_text.to_edge(DOWN, buff=1.0)
        self.play(Write(equation_text), run_time=2.0)
        self.wait(2.0)
        # Phase 5: Highlight/Glow (11.5s - 15.884s)
        # Highlight the semantic vs positional nature
        # Glow effect using a surrounding rectangle that pulses
        glow_rect = SurroundingRectangle(full_stack, color=WHITE, buff=0.05, corner_radius=0.1)
        glow_rect.set_stroke(width=4)
        self.play(Create(glow_rect), run_time=1.0)
        # Flash the content part then the rope part to emphasize the narration
        # "semantic depth" -> Content
        # "positional understanding" -> RoPE
        c_highlight = SurroundingRectangle(k_c_rect, color=BLUE_E, buff=0.0)
        r_highlight = SurroundingRectangle(k_r_rect, color=GREEN_E, buff=0.0)
        self.play(FadeOut(glow_rect), run_time=0.5)
        self.play(Create(c_highlight), run_time=0.5)
        self.play(ReplacementTransform(c_highlight, r_highlight), run_time=0.5)
        self.play(FadeOut(r_highlight), run_time=0.5)
        # Final lingering wait to fill time
        self.wait(1.384)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.884
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
