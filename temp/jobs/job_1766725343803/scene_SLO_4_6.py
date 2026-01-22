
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
                # --- SETUP ---
        # Colors
        MAIN_COLOR = BLUE
        MTP_COLOR = TEAL
        SHARED_COLOR = GOLD
        TEXT_COLOR = WHITE
        # Timing constants (Total ~26s)
        T_BUILD = 4
        T_HIGHLIGHT = 4
        T_CONNECT = 8
        T_MEMORY = 10
        # --- PART 1: NETWORK ARCHITECTURE (0-5s) ---
        # Main Model Stack
        block_height = 0.6
        block_width = 2.5
        num_layers = 5
        # Embedding Layer (Bottom)
        emb_layer = Rectangle(width=block_width, height=block_height, fill_color=MAIN_COLOR, fill_opacity=0.5, stroke_color=WHITE)
        emb_txt = MathTex(r"\text{Embedding}", font_size=20).move_to(emb_layer)
        emb_group = VGroup(emb_layer, emb_txt).move_to(DOWN * 2.5)
        # Output Head (Top)
        head_layer = Rectangle(width=block_width, height=block_height, fill_color=MAIN_COLOR, fill_opacity=0.5, stroke_color=WHITE)
        head_txt = MathTex(r"\text{Output Head}", font_size=20).move_to(head_layer)
        head_group = VGroup(head_layer, head_txt).move_to(UP * 2.5)
        # Transformer Blocks (Middle)
        layers = VGroup()
        for i in range(num_layers):
            rect = Rectangle(width=block_width, height=block_height, fill_color=MAIN_COLOR, fill_opacity=0.3, stroke_color=GREY)
            layers.add(rect)
        layers.arrange(UP, buff=0.1)
        layers.move_to(ORIGIN) # Center the stack
        # Connect stack
        main_network = VGroup(emb_group, layers, head_group)
        # MTP Modules (Branching off specific layers)
        # Let's say MTPs branch off layers 1, 3, and 5 (indices 0, 2, 4)
        mtp_indices = [0, 2, 4]
        mtp_modules = VGroup()
        mtp_connectors = VGroup()
        for i in mtp_indices:
            target_layer = layers[i]
            # MTP Block
            mtp_rect = Rectangle(width=1.5, height=0.5, fill_color=MTP_COLOR, fill_opacity=0.5, stroke_color=WHITE)
            mtp_rect.next_to(target_layer, RIGHT, buff=1.5)
            mtp_label = MathTex(r"\text{MTP}", font_size=18).move_to(mtp_rect)
            mtp_grp = VGroup(mtp_rect, mtp_label)
            mtp_modules.add(mtp_grp)
            # Connector Line
            line = Line(target_layer.get_right(), mtp_rect.get_left(), color=GREY)
            mtp_connectors.add(line)
        full_schematic = VGroup(main_network, mtp_modules, mtp_connectors)
        # Animate Construction
        self.play(
            FadeIn(main_network, shift=UP),
            run_time=2,
            rate_func=smooth
        )
        self.play(
            Create(mtp_connectors),
            FadeIn(mtp_modules, shift=LEFT),
            run_time=2,
            rate_func=smooth
        )
        # --- PART 2: HIGHLIGHT SHARED LAYERS (5-10s) ---
        # Transform Embedding and Head to GOLD
        self.play(
            emb_layer.animate.set_fill(SHARED_COLOR).set_stroke(YELLOW),
            head_layer.animate.set_fill(SHARED_COLOR).set_stroke(YELLOW),
            emb_txt.animate.set_color(BLACK),
            head_txt.animate.set_color(BLACK),
            run_time=2
        )
        # Add "Shared" Labels
        shared_label_bottom = MathTex(r"\text{Shared Matrix } W_E", color=SHARED_COLOR, font_size=24)
        shared_label_bottom.next_to(emb_group, LEFT)
        shared_label_top = MathTex(r"\text{Shared Matrix } W_U", color=SHARED_COLOR, font_size=24)
        shared_label_top.next_to(head_group, LEFT)
        self.play(
            Write(shared_label_bottom),
            Write(shared_label_top),
            run_time=2
        )
        # --- PART 3: CONNECTING SHARED PARAMS TO MTP (10-18s) ---
        # Show connection lines from Gold blocks to MTP modules
        # This represents parameter reuse
        param_lines = VGroup()
        for mtp in mtp_modules:
            # Line from Output Head to MTP
            l1 = DashedLine(
                start=head_layer.get_right(),
                end=mtp.get_top(),
                color=SHARED_COLOR,
                stroke_width=2
            )
            # Curve it slightly
            path1 = CubicBezier(
                head_layer.get_right(),
                head_layer.get_right() + RIGHT * 2,
                mtp.get_top() + UP * 1,
                mtp.get_top()
            ).set_color(SHARED_COLOR).set_stroke(width=2, opacity=0.8)
            # Line from Embedding to MTP (conceptually reuse)
            path2 = CubicBezier(
                emb_layer.get_right(),
                emb_layer.get_right() + RIGHT * 2,
                mtp.get_bottom() + DOWN * 1,
                mtp.get_bottom()
            ).set_color(SHARED_COLOR).set_stroke(width=2, opacity=0.8)
            param_lines.add(path1, path2)
        self.play(
            Create(param_lines),
            run_time=3,
            rate_func=smooth
        )
        # Flash the MTP modules to show they are "powered" by these shared params
        self.play(
            [m[0].animate.set_stroke(SHARED_COLOR, width=4) for m in mtp_modules],
            run_time=1
        )
        self.play(
            [m[0].animate.set_stroke(WHITE, width=1) for m in mtp_modules],
            run_time=1
        )
        # Cleanup for next scene
        self.play(
            FadeOut(shared_label_bottom),
            FadeOut(shared_label_top),
            FadeOut(param_lines),
            full_schematic.animate.scale(0.7).to_edge(LEFT),
            run_time=2
        )
        # --- PART 4: MEMORY EFFICIENCY VISUALIZATION (18-26s) ---
        # Create Memory Blocks visualization on the RIGHT
        # Scenario A: Naive (Red) - Separate Parameters
        naive_stack = VGroup()
        box_main = Rectangle(width=1, height=2, fill_color=BLUE, fill_opacity=0.8, stroke_color=WHITE)
        box_mtp1 = Rectangle(width=1, height=1, fill_color=RED, fill_opacity=0.8, stroke_color=WHITE)
        box_mtp2 = Rectangle(width=1, height=1, fill_color=RED, fill_opacity=0.8, stroke_color=WHITE)
        naive_stack.add(box_main, box_mtp1, box_mtp2)
        naive_stack.arrange(UP, buff=0.1)
        naive_stack.move_to(RIGHT * 3.5 + UP * 0.5)
        naive_label = MathTex(r"\text{Separate Params}", font_size=24).next_to(naive_stack, DOWN)
        naive_group = VGroup(naive_stack, naive_label)
        # Scenario B: Shared (Green/Gold) - Merged
        shared_stack = VGroup()
        box_main_shared = Rectangle(width=1, height=2, fill_color=BLUE, fill_opacity=0.8, stroke_color=WHITE)
        # The MTP params are just pointers, so no extra height
        box_mtp_shared = Rectangle(width=1, height=0.2, fill_color=GOLD, fill_opacity=0.8, stroke_color=WHITE)
        shared_stack.add(box_main_shared, box_mtp_shared)
        shared_stack.arrange(UP, buff=0) # Merged
        shared_stack.move_to(RIGHT * 3.5 + UP * 0.5) # Same position
        # Text Overlay
        efficiency_text = MathTex(r"\text{Shared Parameters = Memory Efficiency}", color=GOLD, font_size=36)
        efficiency_text.to_edge(UP)
        # Animation
        self.play(Write(efficiency_text))
        # Show Naive first
        self.play(FadeIn(naive_group), run_time=1)
        # Transformation: Red blocks merge into the blue block and turn Gold (representing pointers/reuse)
        self.play(
            ReplacementTransform(naive_stack, shared_stack),
            Transform(naive_label, MathTex(r"\text{Recycled Params}", font_size=24).next_to(shared_stack, DOWN)),
            run_time=3,
            rate_func=smooth
        )
        # Final highlight
        self.play(
            Indicate(shared_stack, color=GOLD),
            run_time=2
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.348
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
