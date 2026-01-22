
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
                # --- 1. SETUP OBJECTS ---
        # Colors
        PAPER_COLOR = BLUE_E
        PAPER_STROKE = WHITE
        PRESS_COLOR = TEAL
        COMPRESSED_COLOR = GOLD
        GPU_COLOR = GREEN
        TEXT_COLOR = WHITE
        # The Stack of Papers (KV Cache)
        # Create a VGroup of rectangles to represent layers of memory
        stack_height = 12
        paper_width = 3.0
        paper_height = 0.25
        kv_stack = VGroup()
        for i in range(stack_height):
            paper = Rectangle(
                width=paper_width, 
                height=paper_height, 
                fill_color=PAPER_COLOR, 
                fill_opacity=0.8, 
                stroke_color=PAPER_STROKE, 
                stroke_width=1
            )
            # Stack them upwards
            paper.shift(UP * i * (paper_height * 0.8) + DOWN * 2)
            kv_stack.add(paper)
        # ORIGIN the stack initially
        kv_stack.move_to(ORIGIN + DOWN * 1)
        kv_label = MathTex(r"\text{KV Cache (Memory)}", font_size=36)
        kv_label.next_to(kv_stack, DOWN, buff=0.5)
        # The Hydraulic Press (MLA)
        # A heavy block above the stack
        press_block = Rectangle(
            width=3.5, 
            height=1.0, 
            fill_color=PRESS_COLOR, 
            fill_opacity=1.0, 
            stroke_color=WHITE
        )
        press_block.next_to(kv_stack, UP, buff=2.0)
        mla_label = MathTex(r"\text{MLA}", font_size=40, color=WHITE)
        mla_label.move_to(press_block.get_center())
        press_arrow = Arrow(
            start=press_block.get_bottom() + UP*0.5, 
            end=press_block.get_bottom() + DOWN*1.0, 
            color=PRESS_COLOR,
            buff=0
        )
        press_group = VGroup(press_block, mla_label)
        # The Compressed Folder/Vector
        compressed_folder = Rectangle(
            width=3.0, 
            height=0.5, 
            fill_color=COMPRESSED_COLOR, 
            fill_opacity=1.0, 
            stroke_color=WHITE
        )
        # It will end up where the DOWN of the stack is
        compressed_folder.move_to(kv_stack.get_bottom() + UP * 0.25)
        folder_label = MathTex(r"\text{Compressed Latent}", font_size=24, color=BLACK)
        folder_label.move_to(compressed_folder.get_center())
        folder_group = VGroup(compressed_folder, folder_label)
        # The GPU Chip
        gpu_frame = Square(side_length=3.5, color=GPU_COLOR, stroke_width=4)
        gpu_inner = Square(side_length=2.5, color=GPU_COLOR, fill_opacity=0.1)
        gpu_circuitry = VGroup()
        # Simple grid lines to look like a chip
        for i in range(3):
            h_line = Line(LEFT*1.25, RIGHT*1.25, color=GPU_COLOR).shift(UP * (i-1)*0.8)
            v_line = Line(UP*1.25, DOWN*1.25, color=GPU_COLOR).shift(RIGHT * (i-1)*0.8)
            gpu_circuitry.add(h_line, v_line)
        gpu_text = MathTex(r"\text{DeepSeek-V3 GPU}", color=GPU_COLOR, font_size=32)
        gpu_text.next_to(gpu_frame, UP)
        gpu_group = VGroup(gpu_frame, gpu_inner, gpu_circuitry, gpu_text)
        gpu_group.move_to(RIGHT * 3.5)
        # Efficiency Text
        eff_text_1 = MathTex(r"\text{Reduced KV Cache}", color=GOLD)
        eff_text_2 = MathTex(r"\text{Higher Efficiency}", color=GREEN)
        eff_group = VGroup(eff_text_1, eff_text_2).arrange(DOWN, buff=0.3)
        eff_group.to_corner(UL)
        # --- 2. ANIMATIONS ---
        # Sequence Time: ~25 seconds total
        # 1. Show the Massive Stack (Memory Load)
        # Duration: 3s
        self.play(
            LaggedStart(*[FadeIn(p, shift=UP*0.2) for p in kv_stack], lag_ratio=0.1),
            Write(kv_label),
            run_time=3,
            rate_func=smooth
        )
        self.wait(1)
        # 2. Introduce MLA Press
        # Duration: 2s
        self.play(
            FadeIn(press_group, shift=DOWN),
            run_time=2
        )
        # 3. Compression Action
        # The press moves down, the stack squishes into the compressed folder
        # Duration: 4s
        # Calculate target position for press (UP of compressed folder)
        press_target_point = compressed_folder.get_top() + UP * 0.5 # ORIGIN of press block (height 1)
        self.play(
            # Move press down
            press_group.animate.move_to(press_target_point),
            # Transform stack into the folder
            ReplacementTransform(kv_stack, compressed_folder),
            # Fade in the label for the folder
            FadeIn(folder_label),
            # Fade out the old label
            FadeOut(kv_label),
            run_time=4,
            rate_func=linear
        )
        # 4. Remove Press, Show Result
        # Duration: 2s
        self.play(
            FadeOut(press_group, shift=UP),
            Flash(folder_group, color=GOLD, line_length=0.2),
            run_time=2
        )
        # 5. Bring in GPU and Efficiency Text
        # Duration: 3s
        # Move folder to left to make room
        self.play(
            folder_group.animate.move_to(LEFT * 3),
            FadeIn(gpu_group, shift=LEFT),
            Write(eff_text_1),
            run_time=3,
            rate_func=smooth
        )
        # 6. Slot into GPU
        # Duration: 4s
        # Create a slot in the GPU visually
        slot_rect = Rectangle(width=3.1, height=0.6, stroke_color=GPU_COLOR, stroke_width=2)
        slot_rect.move_to(gpu_frame.get_center())
        self.play(
            Create(slot_rect),
            folder_group.animate.move_to(gpu_frame.get_center()),
            run_time=3,
            rate_func=smooth
        )
        self.play(
            Indicate(gpu_group, color=GREEN),
            Write(eff_text_2),
            run_time=2
        )
        # 7. Final Hold
        # Duration: ~4s
        self.wait(4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 24.884
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
