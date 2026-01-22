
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
                # Scene 2: Core Architecture Explained: Multi-Head Latent Attention (MLA)
                # Duration: Approx 26 seconds
                def create_hiker(is_heavy=True):
                    # Head and Body
                    head = Circle(radius=0.25, color=WHITE, fill_opacity=0).shift(UP * 0.5)
                    body = Line(UP * 0.25, DOWN * 0.75, color=WHITE)
                    # Legs (Static pose for creation, will animate walking)
                    leg_l = Line(DOWN * 0.75, DOWN * 1.5 + LEFT * 0.2, color=WHITE)
                    leg_r = Line(DOWN * 0.75, DOWN * 1.5 + RIGHT * 0.2, color=WHITE)
                    man = VGroup(head, body, leg_l, leg_r)
                    # Backpack (The "Memory")
                    if is_heavy:
                        # Stack of bricks
                        b1 = Rectangle(width=0.8, height=0.4, color=RED, fill_opacity=0.8, stroke_color=WHITE)
                        b2 = Rectangle(width=0.8, height=0.4, color=RED, fill_opacity=0.8, stroke_color=WHITE)
                        b3 = Rectangle(width=0.8, height=0.4, color=RED, fill_opacity=0.8, stroke_color=WHITE)
                        bricks = VGroup(b1, b2, b3).arrange(UP, buff=0)
                        backpack = bricks.next_to(body, LEFT, buff=0).shift(UP*0.2)
                        # Lean the man back to show weight
                        man.rotate(-15 * DEGREES, about_point=DOWN*1.5)
                        backpack.rotate(-15 * DEGREES, about_point=DOWN*1.5)
                    else:
                        # Small gem pack
                        backpack = RegularPolygon(n=6, radius=0.2, color=TEAL, fill_opacity=1).next_to(body, LEFT, buff=0).shift(UP*0.4)
                        # Lean forward to show speed
                        man.rotate(15 * DEGREES, about_point=DOWN*1.5)
                        backpack.rotate(15 * DEGREES, about_point=DOWN*1.5)
                    return VGroup(man, backpack)
                # Create the scene logic
                # 1. Setup Hiker
                hiker_group_heavy = create_hiker(is_heavy=True).shift(LEFT * 5 + DOWN * 1.5)
                hiker_man = hiker_group_heavy[0]
                hiker_bricks = hiker_group_heavy[1]
                brick_label = MathTex(r"\mathbf{KV}_{cache}", font_size=24, color=RED_A).next_to(hiker_bricks, UP)
                # 2. Setup Laser Source
                laser_emitter = VGroup(
                    RoundedRectangle(corner_radius=0.1, height=0.5, width=1.2, color=BLUE, fill_opacity=0.5),
                    Text("MLA", font_size=24).set_color(WHITE)
                ).move_to(UR * 0.8 + LEFT * 1) # Positioned upper right
                # 3. Setup Matrix Diagram Elements (Center Screen)
                # Large Matrix (Original KV)
                large_matrix_rect = Rectangle(height=3, width=2, color=RED_B, fill_opacity=0.3).move_to(ORIGIN)
                large_matrix_grid = VGroup(*[
                    Line(large_matrix_rect.get_corner(UL) + RIGHT * i * 0.5, large_matrix_rect.get_corner(DL) + RIGHT * i * 0.5, stroke_opacity=0.5)
                    for i in range(1, 4)
                ])
                large_matrix_label = MathTex(r"\mathbf{K,V} \in \mathbb{R}^{d \times L}", font_size=30).next_to(large_matrix_rect, UP)
                large_matrix_grp = VGroup(large_matrix_rect, large_matrix_grid, large_matrix_label)
                # Compressed Vector (Latent)
                latent_rect = Rectangle(height=3, width=0.4, color=TEAL, fill_opacity=0.8).move_to(ORIGIN)
                latent_label = MathTex(r"\mathbf{c}_{kv}", font_size=30, color=TEAL).next_to(latent_rect, UP)
                latent_grp = VGroup(latent_rect, latent_label)
                # Zip File Analogy
                zip_icon = VGroup(
                    Rectangle(height=1, width=0.8, color=YELLOW, fill_opacity=0.5),
                    Text("ZIP", font_size=20, color=BLACK)
                ).move_to(UP * 2 + RIGHT * 4)
                # ANIMATION SEQUENCE
                # Phase 1: Heavy Hiker (0s - 5s)
                self.play(
                    FadeIn(hiker_group_heavy, shift=RIGHT),
                    Write(brick_label),
                    run_time=2,
                    rate_func=smooth
                )
                # Wiggle to show weight
                self.play(
                    hiker_group_heavy.animate.rotate(5*DEGREES).rotate(-5*DEGREES),
                    run_time=1,
                    rate_func=linear
                )
                # Phase 2: MLA Laser (5s - 10s)
                self.play(FadeIn(laser_emitter, shift=DOWN), run_time=1)
                # Laser Beam
                # Fixed NameError: CYAN -> TEAL
                beam = Line(laser_emitter.get_left(), hiker_bricks.get_center(), color=TEAL, stroke_width=8)
                # Fixed AttributeError: self.time -> self.renderer.time
                beam.add_updater(lambda m: m.set_opacity(np.sin(self.renderer.time * 10) * 0.5 + 0.5)) # Pulse effect
                self.play(Create(beam), run_time=0.5)
                self.play(
                    hiker_bricks.animate.set_color(WHITE), # Flash white
                    run_time=0.5
                )
                # Phase 3: Compression / Gemstones (10s - 16s)
                # Create the light version of the hiker at the same spot
                hiker_group_light = create_hiker(is_heavy=False).move_to(hiker_group_heavy.get_center())
                # Transition Bricks to Gemstones (Backpack)
                self.play(
                    ReplacementTransform(hiker_group_heavy, hiker_group_light),
                    FadeOut(beam),
                    FadeOut(brick_label),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Show the Matrix Logic Diagram in center
                self.play(
                    FadeIn(large_matrix_grp, shift=UP),
                    run_time=1.5
                )
                # Compress Matrix
                arrow_l = Arrow(LEFT, RIGHT, color=WHITE).next_to(large_matrix_rect, LEFT)
                arrow_r = Arrow(LEFT, RIGHT, color=WHITE).next_to(large_matrix_rect, RIGHT)
                self.play(
                    ReplacementTransform(large_matrix_grp, latent_grp),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Phase 4: Zip Analogy & Efficiency (16s - 26s)
                # Show Zip file icon
                self.play(
                    FadeIn(zip_icon, scale=0.5),
                    latent_grp.animate.shift(LEFT * 2),
                    run_time=1
                )
                explanation_text = MathTex(r"\text{Compression} \approx \frac{1}{R}", color=YELLOW).next_to(zip_icon, DOWN)
                self.play(Write(explanation_text), run_time=1.5)
                # Hiker runs off
                # Create a trail of "tokens" behind the hiker to represent processing speed
                tokens = VGroup(*[Square(side_length=0.1, color=TEAL, fill_opacity=0.5) for _ in range(10)])
                tokens.arrange(RIGHT, buff=0.1).next_to(hiker_group_light, LEFT)
                self.play(
                    hiker_group_light.animate.shift(RIGHT * 12),
                    FadeOut(latent_grp),
                    FadeOut(zip_icon),
                    FadeOut(explanation_text),
                    FadeOut(laser_emitter),
                    run_time=4,
                    rate_func=linear # Constant speed running
                )
                self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
