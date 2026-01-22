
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
        # Create the "Chaotic" Input Stream (representing x + Sublayer(x) before norm)
        # Using rectangles of varying heights to imply un-normalized data
        bar_heights = [1.2, 0.5, 1.5, 0.8, 1.3]
        input_bars = VGroup()
        for h in bar_heights:
            bar = Rectangle(width=0.4, height=h, color=BLUE)
            bar.set_fill(BLUE, opacity=0.6)
            input_bars.add(bar)
        input_bars.arrange(RIGHT, buff=0.2)
        input_bars.move_to(DOWN * 2.5)
        # Label for the input stream
        input_label = Text("x + Sublayer(x)", font_size=20, color=BLUE)
        input_label.next_to(input_bars, DOWN)
        input_group = VGroup(input_bars, input_label)
        # Create the Layer Norm Gate
        gate_box = RoundedRectangle(corner_radius=0.2, width=4.5, height=2.5, color=YELLOW)
        gate_box.set_stroke(width=2)
        gate_label = Text("Layer Norm", font_size=28, color=YELLOW)
        gate_label.next_to(gate_box, UP, buff=0.1)
        gate_group = VGroup(gate_box, gate_label)
        gate_group.move_to(ORIGIN)
        # Create the "Stabilized" Output Stream
        # Uniform heights to imply normalization
        output_bars = VGroup()
        for _ in range(5):
            # Height is average-ish, color is TEAL for "stable"
            bar = Rectangle(width=0.4, height=1.0, color=TEAL)
            bar.set_fill(TEAL, opacity=0.8)
            # Add a glow effect
            bar.set_stroke(TEAL, width=2)
            output_bars.add(bar)
        output_bars.arrange(RIGHT, buff=0.2)
        output_bars.move_to(ORIGIN) # Starts inside the gate
        # Formula Text
        formula_text = Text("Output = LayerNorm( x + Sublayer(x) )", font_size=32, color=WHITE)
        formula_text.to_edge(UP, buff=1.0)
        # ANIMATION SEQUENCE (Total ~15.5s)
        # 1. Intro: Show the combined stream (Input)
        # Narration: "Immediately after this addition..."
        self.play(
            FadeIn(input_group, shift=UP),
            run_time=2.0
        )
        # 2. Show the Gate
        # Narration: "...we apply Layer Normalization."
        self.play(
            Create(gate_group),
            run_time=2.0
        )
        # 3. Move Stream into Gate
        # Narration: "This stabilizes the hidden state dynamics."
        self.play(
            input_group.animate.move_to(ORIGIN),
            run_time=2.0
        )
        # 4. Stabilization Process (Transform inside gate)
        # Flash the gate to show processing
        self.play(
            gate_box.animate.set_fill(YELLOW, opacity=0.3),
            run_time=0.5
        )
        # Transform chaotic bars to uniform bars, remove input label
        self.play(
            ReplacementTransform(input_bars, output_bars),
            FadeOut(input_label),
            gate_box.animate.set_fill(YELLOW, opacity=0.0),
            run_time=1.5
        )
        # 5. Output moves up
        # Narration: "Mathematically, the output of this first stage..."
        self.play(
            output_bars.animate.shift(UP * 2.5),
            run_time=2.0
        )
        # 6. Show Formula
        # Narration: "...is LayerNorm(x + Sublayer(x)), preparing the data for the next phase."
        self.play(
            Write(formula_text),
            run_time=3.0
        )
        # 7. Highlight Output
        self.play(
            output_bars.animate.set_color(GREEN),
            run_time=1.0
        )
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
