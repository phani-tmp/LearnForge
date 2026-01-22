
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
        # Colors
        HEAD_COLORS = [BLUE_D, TEAL_D, PURPLE_D, MAROON_D]
        ACCENT_COLORS = [BLUE_A, TEAL_A, PURPLE_A, MAROON_A]
        # 1. Create Attention Head Boxes
        heads_group = VGroup()
        head_width = 2.5
        head_height = 1.5
        spacing = 0.5
        # Create 4 heads side-by-side
        for i in range(4):
            box = Rectangle(
                width=head_width, 
                height=head_height, 
                color=WHITE, 
                fill_color=HEAD_COLORS[i], 
                fill_opacity=0.2,
                stroke_width=2
            )
            label = Text(f"Head {i+1}", font_size=24, color=WHITE)
            head = VGroup(box, label)
            heads_group.add(head)
        heads_group.arrange(RIGHT, buff=spacing)
        heads_group.move_to(ORIGIN)
        # 2. Create Input Streams (Q, K, V)
        # These will animate flowing into the boxes
        inputs_group = VGroup()
        input_start_offset = UP * 2.5
        for i in range(4):
            head_center = heads_group[i].get_center()
            top_edge = heads_group[i].get_top()
            # Create 3 small squares representing Q, K, V vectors entering
            q_vec = Square(side_length=0.3, color=ACCENT_COLORS[i], fill_opacity=0.8)
            k_vec = Square(side_length=0.3, color=ACCENT_COLORS[i], fill_opacity=0.8)
            v_vec = Square(side_length=0.3, color=ACCENT_COLORS[i], fill_opacity=0.8)
            # Label them using Text (No Text allowed)
            q_txt = Text("Q", font_size=12, color=BLACK).move_to(q_vec)
            k_txt = Text("K", font_size=12, color=BLACK).move_to(k_vec)
            v_txt = Text("V", font_size=12, color=BLACK).move_to(v_vec)
            q_grp = VGroup(q_vec, q_txt)
            k_grp = VGroup(k_vec, k_txt)
            v_grp = VGroup(v_vec, v_txt)
            # Arrange them horizontally above the head
            head_inputs = VGroup(q_grp, k_grp, v_grp).arrange(RIGHT, buff=0.2)
            head_inputs.move_to(head_center + input_start_offset)
            inputs_group.add(head_inputs)
        # 3. Create Output Vectors
        # These will animate flowing out of the boxes
        outputs_group = VGroup()
        output_end_offset = DOWN * 2.5
        for i in range(4):
            head_center = heads_group[i].get_center()
            bottom_edge = heads_group[i].get_bottom()
            # Create a vertical "vector" representation
            vec_rect = Rectangle(width=0.4, height=1.2, color=ACCENT_COLORS[i], fill_opacity=0.9)
            # Add grid lines to make it look like a vector
            line1 = Line(vec_rect.get_left() + UP*0.3, vec_rect.get_right() + UP*0.3, color=BLACK, stroke_width=1)
            line2 = Line(vec_rect.get_left() + DOWN*0.3, vec_rect.get_right() + DOWN*0.3, color=BLACK, stroke_width=1)
            z_label = Text("Z", font_size=20, color=WHITE).next_to(vec_rect, DOWN, buff=0.1)
            # Initially position inside the box (hidden or small) to emerge later
            out_vec = VGroup(vec_rect, line1, line2, z_label)
            out_vec.move_to(head_center) # Start inside
            out_vec.set_opacity(0) # Start invisible
            outputs_group.add(out_vec)
        # --- ANIMATION SEQUENCE ---
        # Narration: "We then perform Scaled Dot-Product Attention in parallel..."
        # Action: Fade in the structure
        self.play(
            FadeIn(heads_group, shift=UP, lag_ratio=0.1),
            run_time=2.0
        )
        # Narration: "...on these projected versions."
        # Action: Inputs flow down into the heads
        self.play(
            FadeIn(inputs_group, shift=DOWN),
            inputs_group.animate.shift(DOWN * 2.5),
            run_time=2.5
        )
        # Hide inputs as they "enter" the box
        self.play(
            FadeOut(inputs_group, scale=0.5),
            # Make heads glow to indicate processing
            *[head[0].animate.set_fill(opacity=0.6) for head in heads_group],
            run_time=1.5
        )
        # Narration: "Each head produces its own independent output vector..."
        # Action: Heads dim back, Outputs emerge
        self.play(
            *[head[0].animate.set_fill(opacity=0.2) for head in heads_group],
            *[out.animate.set_opacity(1).shift(DOWN * 2.5) for out in outputs_group],
            run_time=3.0
        )
        # Narration: "...based on its unique view of the sequence."
        # Action: Emphasize the distinct nature (subtle wiggle or scale)
        self.play(
            outputs_group.animate.arrange(RIGHT, buff=spacing).move_to(DOWN * 2.5), # Ensure alignment
            run_time=1.0
        )
        # Final pause to fill time
        self.wait(1.8)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.804
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
