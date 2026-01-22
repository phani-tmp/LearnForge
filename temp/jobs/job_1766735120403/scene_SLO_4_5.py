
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
                # Scene 4: Predicting the Future - Multi-Token Prediction - Part 5
        # Duration: ~22.436 seconds
        # 1. Setup Objects
        # ----------------
        # Colors
        main_color = TEAL
        mtp_color = BLUE_D
        shared_color = GOLD
        text_color = WHITE
        # Schematic: Main Model Stack
        # Positioned to the left
        stack_x = -3.5
        layer_width = 2.5
        layer_height = 0.6
        # Embedding Layer (DOWN)
        embedding_layer = Rectangle(width=layer_width, height=layer_height, color=shared_color, fill_opacity=0.5)
        embedding_layer.move_to(np.array([stack_x, -2.5, 0]))
        embedding_label = MathTex(r"\text{Embedding}", font_size=24, color=WHITE).move_to(embedding_layer)
        embedding_group = VGroup(embedding_layer, embedding_label)
        # Main Transformer Body (Middle)
        body_layer = Rectangle(width=layer_width, height=3.5, color=main_color, fill_opacity=0.3)
        body_layer.next_to(embedding_layer, UP, buff=0.2)
        body_label = MathTex(r"\text{DeepSeek-V3}", r"\\", r"\text{Main Body}", font_size=28, color=WHITE).move_to(body_layer)
        body_group = VGroup(body_layer, body_label)
        # Output Head (UP)
        output_layer = Rectangle(width=layer_width, height=layer_height, color=shared_color, fill_opacity=0.5)
        output_layer.next_to(body_layer, UP, buff=0.2)
        output_label = MathTex(r"\text{Output Head}", font_size=24, color=WHITE).move_to(output_layer)
        output_group = VGroup(output_layer, output_label)
        full_stack = VGroup(embedding_group, body_group, output_group)
        # MTP Modules (Side branches)
        # Represented as smaller blocks to the right of the main body
        mtp_blocks = VGroup()
        for i in range(2):
            block = Rectangle(width=1.5, height=0.8, color=mtp_color, fill_opacity=0.5)
            # Position them alongside the main body
            y_pos = -0.5 + (i * 1.5)
            block.move_to(np.array([stack_x + 2.5, y_pos, 0]))
            label = MathTex(r"\text{MTP}_" + str(i+1), font_size=24).move_to(block)
            mtp_blocks.add(VGroup(block, label))
        # Connections from Main Body to MTPs
        body_to_mtp_arrows = VGroup()
        for mtp in mtp_blocks:
            arrow = Arrow(
                start=body_layer.get_right(),
                end=mtp.get_left(),
                buff=0.1,
                color=GREY,
                stroke_width=2,
                max_tip_length_to_length_ratio=0.15
            )
            body_to_mtp_arrows.add(arrow)
        # Shared Parameter Lines (Curved lines from Embedding/Head to MTPs)
        shared_lines = VGroup()
        for mtp in mtp_blocks:
            # Line from Embedding (DOWN Shared)
            p1 = embedding_layer.get_right()
            p2 = mtp.get_bottom() + np.array([0, -0.1, 0])
            line_up = CurvedArrow(p1, p2, angle=-TAU/4, color=shared_color, stroke_width=3)
            # Line from Output Head (UP Shared)
            p3 = output_layer.get_right()
            p4 = mtp.get_top() + np.array([0, 0.1, 0])
            line_down = CurvedArrow(p3, p4, angle=TAU/4, color=shared_color, stroke_width=3)
            shared_lines.add(line_up, line_down)
        # Right Side: Memory Chip Icon
        chip_center = np.array([3.5, 0, 0])
        chip_body = RoundedRectangle(corner_radius=0.2, width=3, height=3, color=GREY_C, fill_opacity=0.2).move_to(chip_center)
        chip_pins = VGroup()
        for i in range(4):
            # Left pins
            pin_l = Line(start=ORIGIN, end=LEFT*0.3, color=GREY).next_to(chip_body, LEFT, buff=0).shift(UP*(1-i*0.66))
            # Right pins
            pin_r = Line(start=ORIGIN, end=RIGHT*0.3, color=GREY).next_to(chip_body, RIGHT, buff=0).shift(UP*(1-i*0.66))
            chip_pins.add(pin_l, pin_r)
        # Memory Bar inside Chip
        bar_bg = Rectangle(width=0.8, height=2, color=WHITE, stroke_width=1).move_to(chip_center + LEFT*0.5)
        bar_fill = Rectangle(width=0.8, height=0.4, color=GREEN, fill_opacity=0.8, stroke_width=0)
        bar_fill.align_to(bar_bg, DOWN) # Start low
        bar_label = MathTex(r"\text{RAM}", font_size=24).next_to(bar_bg, DOWN, buff=0.1)
        # Efficiency Text
        eff_text = MathTex(r"\text{Efficiency}", font_size=32, color=GREEN).move_to(chip_center + RIGHT*0.8 + UP*0.5)
        low_mem_text = MathTex(r"\downarrow \text{Low Footprint}", font_size=24, color=GREEN).next_to(eff_text, DOWN)
        chip_group = VGroup(chip_body, chip_pins, bar_bg, bar_fill, bar_label, eff_text, low_mem_text)
        # Final Slogan
        slogan = MathTex(r"\textbf{Shared Parameters} = \textbf{Memory Efficiency}", color=YELLOW, font_size=36)
        slogan.to_edge(UP, buff=0.5)
        # 2. Animation Sequence
        # ---------------------
        # 0s - 4s: Build the Main Model Stack
        self.play(
            FadeIn(full_stack, shift=UP),
            run_time=2,
            rate_func=smooth
        )
        self.wait(2)
        # 4s - 8s: Reveal MTP Modules and basic connection
        self.play(
            FadeIn(mtp_blocks, shift=LEFT),
            Create(body_to_mtp_arrows),
            run_time=2,
            rate_func=linear
        )
        self.wait(2)
        # 8s - 14s: Highlight Shared Resources (The "Clever Trick")
        # Pulse the shared layers
        self.play(
            embedding_layer.animate.set_fill(shared_color, opacity=0.8),
            output_layer.animate.set_fill(shared_color, opacity=0.8),
            run_time=1
        )
        # Draw connections showing sharing
        self.play(
            Create(shared_lines),
            run_time=3,
            rate_func=smooth
        )
        self.wait(2)
        # 14s - 18s: Memory Chip Visualization
        self.play(
            FadeIn(chip_body),
            Create(chip_pins),
            Create(bar_bg),
            run_time=1.5
        )
        # Animate the bar filling slightly but staying low (Green)
        self.play(
            GrowFromEdge(bar_fill, DOWN),
            Write(bar_label),
            Write(eff_text),
            Write(low_mem_text),
            run_time=2.5,
            rate_func=smooth
        )
        # 18s - 22.4s: Final Conclusion Text
        self.play(
            Write(slogan),
            run_time=2
        )
        self.wait(2.436)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 22.436
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
