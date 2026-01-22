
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
                # Create the Playroom Background
        # Using standard shapes to create a stylized vector room
        wall_color = "#E0F7FA" # Very light cyan/white
        floor_color = "#B0BEC5" # Light blue-grey
        wall = Rectangle(width=16, height=9).set_fill(color=wall_color, opacity=1).set_stroke(width=0).set_z_index(-10)
        floor = Rectangle(width=16, height=3).set_fill(color=floor_color, opacity=1).set_stroke(width=0).to_edge(DOWN).set_z_index(-9)
        # Create Toy Blocks (Obstacles)
        # Using VGroup for grouping
        block_red = Square(side_length=1.5).set_fill(RED, opacity=1).set_stroke(WHITE, width=2)
        block_blue = Rectangle(width=2, height=1).set_fill(BLUE, opacity=1).set_stroke(WHITE, width=2)
        block_yellow = Square(side_length=1).set_fill(YELLOW, opacity=1).set_stroke(WHITE, width=2)
        block_green = Rectangle(width=1.2, height=2).set_fill(GREEN, opacity=1).set_stroke(WHITE, width=2)
        # Positioning blocks to create depth and hiding spots
        block_red.move_to(DL * 2 + UP * 0.75)
        block_blue.next_to(block_red, RIGHT, buff=0.2).align_to(floor, DOWN).shift(UP*1.5) # Floating slightly or stacked? Let's stack on floor.
        block_blue.move_to(DOWN * 2 + LEFT * 1) # Manually adjust to sit on floor roughly
        block_yellow.next_to(block_blue, UP, buff=0)
        block_green.move_to(DR * 3 + UP * 1)
        blocks = VGroup(block_red, block_blue, block_yellow, block_green)
        blocks.set_z_index(10) # Blocks are in front of the marble
        # Create the Magic Marble
        # Inner core and outer glow
        core = Circle(radius=0.12).set_fill(WHITE, opacity=1).set_stroke(width=0)
        glow = Circle(radius=0.3).set_fill(TEAL, opacity=0.4).set_stroke(TEAL, width=0, opacity=0.5)
        marble = VGroup(glow, core)
        marble.set_z_index(0) # Marble is behind blocks by default z-index logic
        # Narration Text (Subtitle style)
        # "Imagine you are playing a game of hide-and-seek with a tiny, magical marble."
        text_1 = Text("Imagine you are playing a game of hide-and-seek...", font_size=24, color=BLACK).to_edge(UP)
        text_2 = Text("...with a tiny, magical marble.", font_size=24, color=BLACK).to_edge(UP)
        # "The problem is, this marble is invisible and never stays in just one spot at a time."
        text_3 = Text("The marble is invisible and never stays in one spot.", font_size=24, color=BLACK).to_edge(UP)
        # --- ANIMATION SEQUENCE (approx 11s) ---
        # 1. Setup Scene (0s - 1s)
        self.add(wall, floor, blocks)
        self.play(Write(text_1), run_time=1.5)
        # 2. Marble Enters (1.5s - 2.5s)
        # Starts high up
        marble.move_to(UP * 2 + LEFT * 4)
        self.play(
            FadeIn(marble, scale=0.5),
            ReplacementTransform(text_1, text_2),
            run_time=1
        )
        # 3. Zipping Around (2.5s - 4.5s)
        # Move fast to the right, then down
        self.play(
            marble.animate.move_to(UR * 2),
            run_time=0.8,
            rate_func=smooth
        )
        self.play(
            marble.animate.move_to(ORIGIN),
            run_time=0.8,
            rate_func=smooth
        )
        # 4. Hiding Behind Blocks (4.5s - 7.0s)
        # Move behind the red block (occlusion due to z-index)
        self.play(
            ReplacementTransform(text_2, text_3),
            marble.animate.move_to(block_red.get_center()),
            run_time=1.0,
            rate_func=linear
        )
        # While behind, it moves to blue block unseen, then pops out
        marble.move_to(block_blue.get_center()) # Instant teleport behind obstacles
        self.wait(0.5) # Suspense
        # Pop out and fade (Invisible nature)
        self.play(
            marble.animate.move_to(UP * 1 + RIGHT * 1),
            run_time=0.8,
            rate_func=smooth
        )
        # 5. Quantum Jumping / Invisibility (7.0s - 9.5s)
        # Fade out (invisible)
        self.play(marble.animate.set_opacity(0), run_time=0.4)
        # Move while invisible
        marble.move_to(LEFT * 3 + UP * 1)
        # Fade in (reappear)
        self.play(marble.animate.set_opacity(1), run_time=0.4)
        # Fade out again
        self.play(marble.animate.set_opacity(0), run_time=0.4)
        # Move to Green block
        marble.move_to(block_green.get_top() + UP*0.5)
        # Fade in
        self.play(marble.animate.set_opacity(1), run_time=0.4)
        # 6. Final Hover (9.5s - 10.9s)
        # Gentle floating to end the scene
        self.play(
            marble.animate.shift(UP * 0.2),
            run_time=1.4,
            rate_func=linear
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.916
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
