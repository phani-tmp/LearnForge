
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
                # Scene 3: Efficient Thinking: Multi-Head Latent Attention (MLA) - Part 2
        # 1. SETUP TITLES AND LAYOUT
        title = MathTex(r"\textbf{Multi-Head Latent Attention (MLA)}", font_size=42, color=TEAL).to_edge(UP)
        separator = Line(UP * 3, DOWN * 3).set_color(GREY).set_opacity(0.5)
        # Left Side: Standard KV Cache
        left_title = MathTex(r"\text{Standard KV Cache}", font_size=36, color=BLUE).move_to(LEFT * 3.5 + UP * 2.5)
        # Right Side: MLA
        right_title = MathTex(r"\text{MLA (Compressed)}", font_size=36, color=GOLD).move_to(RIGHT * 3.5 + UP * 2.5)
        # 2. DEFINE OBJECTS
        # The "Heavy" Cards (Standard)
        card_width = 2.5
        card_height = 0.6
        standard_card_template = Rectangle(width=card_width, height=card_height, color=BLUE, fill_opacity=0.4, stroke_width=2)
        kv_text = MathTex(r"K,V", font_size=24, color=WHITE)
        standard_card_group = VGroup(standard_card_template, kv_text)
        # The "Machine" (Compressor)
        # A funnel shape or processing box in the middle/right
        compressor_box = Rectangle(width=3, height=1.5, color=TEAL, fill_opacity=0.2).move_to(RIGHT * 3.5 + UP * 0.5)
        compressor_label = MathTex(r"\text{Low-Rank Compression}", font_size=20, color=TEAL).next_to(compressor_box, UP, buff=0.1)
        down_arrow = Arrow(start=UP, end=DOWN, color=TEAL).scale(0.5).move_to(compressor_box.get_center())
        # The "Wafer" (Compressed Latent Vector)
        wafer_height = 0.15 # Much thinner
        wafer_template = Rectangle(width=card_width, height=wafer_height, color=GOLD, fill_opacity=0.9, stroke_width=0)
        wafer_glow = wafer_template.copy().set_stroke(GOLD, width=4, opacity=0.5).set_fill(opacity=0)
        wafer_group = VGroup(wafer_template, wafer_glow)
        # Stacks
        left_stack_pos = LEFT * 3.5 + DOWN * 2.5
        right_stack_pos = RIGHT * 3.5 + DOWN * 2.5
        left_cards = VGroup()
        right_wafers = VGroup()
        # 3. ANIMATION SEQUENCE
        # Intro
        self.play(Write(title), run_time=1.5, rate_func=smooth)
        self.play(
            Create(separator),
            Write(left_title),
            Write(right_title),
            run_time=1.5,
            rate_func=smooth
        )
        # Build the heavy stack on the left (The Problem)
        for i in range(4):
            new_card = standard_card_group.copy()
            # Position: Stacked from DOWN up
            target_pos = left_stack_pos + UP * (i * (card_height + 0.1))
            new_card.move_to(target_pos)
            left_cards.add(new_card)
            self.play(
                FadeIn(new_card, shift=DOWN),
                run_time=0.3, 
                rate_func=smooth
            )
        self.wait(0.5)
        # Introduce the Compressor
        self.play(
            Create(compressor_box),
            Write(compressor_label),
            GrowArrow(down_arrow),
            run_time=1.5,
            rate_func=smooth
        )
        # The Compression Process (Loop)
        # We will animate taking a card, compressing it, and stacking the wafer
        for i in range(4):
            # 1. Spawn a card moving to compressor
            processing_card = standard_card_group.copy()
            processing_card.move_to(left_stack_pos + UP * (i * (card_height + 0.1))) # Start at corresponding left card
            # Move to compressor
            self.play(
                processing_card.animate.move_to(compressor_box.get_center()),
                run_time=0.8,
                rate_func=smooth
            )
            # 2. Transform into wafer inside compressor
            # Create the target wafer at compressor ORIGIN first
            temp_wafer = wafer_group.copy().move_to(compressor_box.get_center())
            # Flash effect for compression
            flash = Circle(color=WHITE, radius=0.1).move_to(compressor_box.get_center())
            self.play(
                ReplacementTransform(processing_card, temp_wafer),
                flash.animate.scale(5).set_opacity(0),
                run_time=0.6,
                rate_func=smooth
            )
            # 3. Move wafer to stack
            target_wafer_pos = right_stack_pos + UP * (i * (wafer_height + 0.05))
            self.play(
                temp_wafer.animate.move_to(target_wafer_pos),
                run_time=0.6,
                rate_func=smooth
            )
            right_wafers.add(temp_wafer)
        # Final Comparison Visual
        # Show the height difference clearly with braces
        brace_left = Brace(left_cards, LEFT, color=BLUE)
        brace_right = Brace(right_wafers, RIGHT, color=GOLD)
        text_heavy = MathTex(r"\text{Heavy Memory}", font_size=24, color=BLUE).next_to(brace_left, LEFT)
        text_light = MathTex(r"\text{Efficient}", font_size=24, color=GOLD).next_to(brace_right, RIGHT)
        # Add a math equation for the compression logic
        compression_eq = MathTex(
            r"\mathbf{c}_{KV} = W_{down}(\mathbf{k}, \mathbf{v})", 
            font_size=28
        ).next_to(compressor_box, UP, buff=0.5)
        self.play(
            Create(brace_left),
            Write(text_heavy),
            Create(brace_right),
            Write(text_light),
            ReplacementTransform(compressor_label, compression_eq),
            run_time=2.0,
            rate_func=smooth
        )
        # Highlight efficiency
        self.play(
            right_wafers.animate.set_color(YELLOW),
            Indicate(text_light, color=YELLOW),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 25.364
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
