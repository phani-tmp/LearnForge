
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
        # 1. SETUP ARCHITECTURE (The MLA Block)
        # ---------------------------------------------------------
        # Define Colors
        COLOR_INPUT = BLUE
        COLOR_LATENT = TEAL
        COLOR_HEADS = GREEN
        COLOR_OUTPUT = YELLOW
        # Components
        # Input Layer
        input_rect = Rectangle(width=5, height=0.8, color=COLOR_INPUT, fill_opacity=0.3)
        input_label = Text("Input Tokens", font_size=20).move_to(input_rect)
        input_group = VGroup(input_rect, input_label).move_to(DOWN * 3)
        # The Compressed Latent Node (c_KV) - The core mechanism
        latent_rect = Rectangle(width=1.5, height=1.0, color=COLOR_LATENT, fill_opacity=0.6)
        latent_label = Text("c_KV", font_size=24).move_to(latent_rect)
        latent_group = VGroup(latent_rect, latent_label).move_to(DOWN * 0.5)
        # Heads (Visualizing Multi-Head Attention)
        heads_group = VGroup()
        for i in range(4):
            h = Square(side_length=0.6, color=COLOR_HEADS, fill_opacity=0.4)
            heads_group.add(h)
        heads_group.arrange(RIGHT, buff=0.4).move_to(UP * 1.5)
        # Output Layer
        output_rect = Rectangle(width=5, height=0.8, color=COLOR_OUTPUT, fill_opacity=0.3)
        output_label = Text("Output", font_size=20).move_to(output_rect)
        output_group = VGroup(output_rect, output_label).move_to(UP * 3.5)
        # Connectors (Lines)
        # Input -> Latent (Compression/Down-projection)
        lines_in = VGroup()
        for i in range(5):
            # Calculate start points along the top of input
            start = input_rect.get_top() + LEFT * (2.0 - i * 1.0)
            end = latent_rect.get_bottom()
            l = Line(start, end, color=GREY, stroke_opacity=0.5)
            lines_in.add(l)
        # Latent -> Heads (Expansion/Up-projection)
        lines_mid = VGroup()
        for h in heads_group:
            l = Line(latent_rect.get_top(), h.get_bottom(), color=GREY, stroke_opacity=0.5)
            lines_mid.add(l)
        # Heads -> Output (Combination)
        lines_out = VGroup()
        for h in heads_group:
            l = Line(h.get_top(), output_rect.get_bottom(), color=GREY, stroke_opacity=0.5)
            lines_out.add(l)
        # Full Assembly Group
        mla_block = VGroup(
            input_group, latent_group, heads_group, output_group,
            lines_in, lines_mid, lines_out
        )
        # ---------------------------------------------------------
        # 2. ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # Initial State: Zoomed in on the Latent Compression mechanism
        # We simulate camera zoom by scaling the object up and shifting position
        mla_block.scale(2.5)
        mla_block.shift(UP * 1.5) # Shift so the latent node is roughly central
        # Fade in the zoomed view
        self.play(FadeIn(mla_block), run_time=1)
        # Animation: Zoom Out to show full flow (0s -> 3s)
        # Narration: "Zoom out to show the full MLA block functioning."
        self.play(
            mla_block.animate.scale(0.4).move_to(ORIGIN),
            run_time=3,
            rate_func=smooth
        )
        # Text Overlays
        title = Text("DeepSeek-V3", font_size=32, color=BLUE).to_corner(UL)
        subtitle = Text("High Performance, Low Memory", font_size=24, color=WHITE).next_to(title, DOWN, aligned_edge=LEFT)
        self.play(
            Write(title),
            FadeIn(subtitle),
            run_time=1.5
        )
        # Helper function for data stream animation
        def get_stream_animations(n_dots, speed=2.0, delay_factor=0.2):
            anims = []
            for i in range(n_dots):
                # Choose a random head path for variety
                head_idx = i % 4
                target_head = heads_group[head_idx]
                # Create dot
                dot = Circle(radius=0.08, color=WHITE, fill_opacity=1)
                # Note: We don't add dot to scene immediately; FadeIn handles it
                # Define path points (Input -> Latent -> Head -> Output)
                p1 = input_rect.get_center()
                p2 = latent_rect.get_center()
                p3 = target_head.get_center()
                p4 = output_rect.get_center()
                # Create path object
                path = VMobject()
                path.set_points_as_corners([p1, p2, p3, p4])
                # Animation sequence: Wait -> Appear -> Move -> Disappear
                anim_seq = Succession(
                    Wait(i * delay_factor),
                    FadeIn(dot, run_time=0.1),
                    MoveAlongPath(dot, path, run_time=speed, rate_func=linear),
                    FadeOut(dot, run_time=0.1)
                )
                anims.append(anim_seq)
            return anims
        # PHASE 1: Data Flow & Output Highlight
        # Narration: "The final output combines these efficient attention scores..."
        stream_anims_1 = get_stream_animations(15, speed=2.0, delay_factor=0.15)
        self.play(
            AnimationGroup(*stream_anims_1),
            Indicate(output_group, color=YELLOW, scale_factor=1.1, run_time=2),
            run_time=4
        )
        # PHASE 2: Low Memory Highlight (The Latent Node)
        # Narration: "...minimizing the memory footprint..."
        low_mem_label = Text("Low Memory", font_size=20, color=TEAL).next_to(latent_group, RIGHT, buff=0.5)
        stream_anims_2 = get_stream_animations(10, speed=2.0, delay_factor=0.2)
        self.play(
            Write(low_mem_label),
            Indicate(latent_group, color=TEAL, scale_factor=1.2),
            AnimationGroup(*stream_anims_2),
            run_time=3
        )
        # PHASE 3: Massive Scale Highlight
        # Narration: "...enabling the massive 671-billion parameter scale."
        param_label = Text("671B Params", font_size=28, color=RED).to_corner(UR)
        stream_anims_3 = get_stream_animations(12, speed=1.8, delay_factor=0.1)
        self.play(
            Write(param_label),
            Indicate(heads_group, color=GREEN, run_time=2),
            AnimationGroup(*stream_anims_3),
            run_time=3.5
        )
        # Final Pulse
        self.play(
            Flash(latent_group, color=WHITE, line_length=0.2),
            Flash(output_group, color=WHITE, line_length=0.3),
            run_time=1.25
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.252
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
