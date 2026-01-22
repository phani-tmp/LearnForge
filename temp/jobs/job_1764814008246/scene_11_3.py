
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
        # Setup geometric objects
        # Colors
        attention_color = BLUE
        residual_color = YELLOW
        data_color = GREEN
        # 1. The Attention Sub-layer Box
        att_box = Rectangle(width=4.0, height=2.0, color=attention_color, fill_opacity=0.2)
        att_label = Text("Self-Attention", font_size=24, color=WHITE).move_to(att_box.get_center())
        att_group = VGroup(att_box, att_label)
        # 2. Key Coordinates
        input_start = DOWN * 3.5
        split_point = DOWN * 1.5
        merge_point = UP * 1.5
        output_end = UP * 3.5
        # 3. Path Definitions
        # Main path (straight through)
        line_in = Line(input_start, split_point, color=WHITE, stroke_width=4)
        line_main = Line(split_point, merge_point, color=WHITE, stroke_width=4) # Behind box visually
        line_out = Line(merge_point, output_end, color=WHITE, stroke_width=4)
        # Residual path (curving around left)
        # Using CubicBezier for a smooth "C" shape
        p0 = split_point
        p1 = split_point + LEFT * 3.0
        p2 = merge_point + LEFT * 3.0
        p3 = merge_point
        residual_path = CubicBezier(p0, p1, p2, p3, color=residual_color, stroke_width=4)
        # 4. The Addition Operator
        add_circle = Circle(radius=0.25, color=WHITE, fill_color=BLACK, fill_opacity=1).move_to(merge_point)
        add_sign = Text("+", font_size=32, color=WHITE).move_to(add_circle.get_center())
        add_group = VGroup(add_circle, add_sign)
        add_group.z_index = 10 # Ensure it sits on top
        # 5. Data Packets (for flow animation)
        # Representing the vector x
        packet_in = Square(side_length=0.2, color=data_color, fill_opacity=1).move_to(input_start)
        packet_main = packet_in.copy() # Will go through attention
        packet_skip = packet_in.copy().set_color(residual_color) # Will go around
        packet_out = packet_in.copy().set_color(TEAL) # Result
        # ANIMATION SEQUENCE ---------------------------------------------------------
        # Phase 1: Setup and Input (approx 3s)
        self.play(
            FadeIn(att_group),
            Create(line_in),
            run_time=1.5
        )
        self.play(
            MoveAlongPath(packet_in, line_in, rate_func=linear),
            run_time=1.5
        )
        # Phase 2: The Split and Residual Path Creation (approx 4s)
        # Narration: "Crucially, we employ a residual connection..."
        self.play(
            Create(residual_path),
            Create(line_main),
            FadeIn(add_group),
            run_time=2.0
        )
        self.wait(2.0)
        # Phase 3: Data Flow (Bypass and Merge) (approx 5s)
        # Narration: "...adding it directly to the attention output."
        # Prepare packets at split point
        packet_main.move_to(split_point)
        packet_skip.move_to(split_point)
        self.add(packet_main, packet_skip)
        self.remove(packet_in)
        self.play(
            MoveAlongPath(packet_main, line_main), # Goes through attention
            MoveAlongPath(packet_skip, residual_path), # Goes around
            run_time=3.0,
            rate_func=smooth
        )
        # Merge effect
        self.remove(packet_main, packet_skip)
        packet_out.move_to(merge_point)
        self.add(packet_out)
        self.play(
            Transform(add_circle, Circle(radius=0.35, color=YELLOW).move_to(merge_point)),
            run_time=0.2
        )
        self.play(
            Transform(add_circle, Circle(radius=0.25, color=WHITE).move_to(merge_point)),
            run_time=0.2
        )
        # Phase 4: Output and Gradient Flow Highlight (approx 4.292s)
        # Narration: "This 'skip connection' is vital for allowing gradients to flow..."
        self.play(
            Create(line_out),
            MoveAlongPath(packet_out, line_out),
            run_time=1.5
        )
        # Highlight the residual path to emphasize gradient flow
        gradient_flash = residual_path.copy().set_color(RED).set_stroke(width=6)
        self.play(
            ShowPassingFlash(gradient_flash, time_width=0.5),
            run_time=1.5
        )
        self.wait(1.292)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.292
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
