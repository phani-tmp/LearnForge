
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
                # Scene 2: Core Architecture Explained: Multi-Head Latent Attention (MLA) and Mixture-of-Experts (MoE) - Part 2
        # Focus: The Key-Value Cache Bottleneck (Hiker Analogy)
        # Setup the Hiker Agent
        def create_hiker():
            # Head
            head = Circle(radius=0.3, color=WHITE, fill_opacity=1).set_z_index(2)
            # Body
            body = RoundedRectangle(corner_radius=0.1, height=1.2, width=0.8, color=BLUE, fill_opacity=1).set_z_index(1)
            body.next_to(head, DOWN, buff=0)
            # Legs (Static for simplicity, moving agent via sliding)
            leg_l = Line(body.get_bottom() + LEFT*0.2, body.get_bottom() + LEFT*0.2 + DOWN*0.6, stroke_width=6, color=BLUE_E)
            leg_r = Line(body.get_bottom() + RIGHT*0.2, body.get_bottom() + RIGHT*0.2 + DOWN*0.6, stroke_width=6, color=BLUE_E)
            # Face
            eye_l = Dot(point=head.get_center() + UL*0.1, radius=0.05, color=BLACK).set_z_index(3)
            eye_r = Dot(point=head.get_center() + UR*0.1, radius=0.05, color=BLACK).set_z_index(3)
            # Backpack (Initially empty/small)
            backpack = Rectangle(height=0.8, width=0.3, color=GREY, fill_opacity=0.8).set_z_index(0)
            backpack.next_to(body, LEFT, buff=0)
            # Group them
            hiker = VGroup(backpack, leg_l, leg_r, body, head, eye_l, eye_r)
            return hiker, backpack, body
        # Setup Scene
        path_y = -2
        timeline = NumberLine(
            x_range=[0, 20, 1],
            length=12,
            color=GREY,
            include_numbers=False,
            include_ticks=True
        ).shift(DOWN * 2)
        hiker_group, backpack_ref, body_ref = create_hiker()
        hiker_group.move_to(timeline.get_start() + UP * 1.3)
        # Initial Labels
        label_hiker = Text("Model", font_size=20, color=BLUE).next_to(hiker_group, UP)
        label_kv = Text("KV Cache", font_size=20, color=YELLOW).next_to(backpack_ref, LEFT).rotate(PI/2)
        # Add to scene
        self.play(
            Create(timeline),
            FadeIn(hiker_group),
            Write(label_hiker),
            run_time=2
        )
        # Animation Variables
        kv_blocks = VGroup()
        kv_blocks.add(backpack_ref) # Start with the base backpack
        accumulated_weight = 0
        total_steps = 6
        # Loop for processing tokens
        # The hiker moves, processes a token, and the backpack gets heavier
        for i in range(total_steps):
            # 1. Define physics/timing for this step (getting slower)
            # Step duration increases as weight increases
            step_duration = 1.0 + (i * 0.4) 
            distance = 1.8
            # 2. Move Hiker Forward
            target_x = hiker_group.get_x() + distance
            # Wobble effect to show struggle if heavy
            wobble = 0
            if i > 2:
                wobble = 5 * DEGREES * (-1 if i % 2 == 0 else 1)
            self.play(
                hiker_group.animate.shift(RIGHT * distance).rotate(wobble),
                label_hiker.animate.shift(RIGHT * distance),
                run_time=step_duration * 0.6,
                rate_func=linear
            )
            # 3. Token Processing (A dot appears on timeline)
            token_dot = Dot(color=WHITE).move_to(timeline.n2p(i * 2 + 2)) # approximate position
            token_label = MathTex(r"x_{" + str(i+1) + r"}", font_size=24).next_to(token_dot, DOWN)
            self.play(FadeIn(token_dot), Write(token_label), run_time=0.3)
            # 4. Create KV Block
            # Color shifts from Green (light) to Red (heavy)
            block_color = interpolate_color(GREEN, RED, i / (total_steps - 1))
            kv_brick = Square(side_length=0.4, color=WHITE, fill_color=block_color, fill_opacity=1)
            kv_text = MathTex(r"\text{KV}", font_size=16, color=BLACK).move_to(kv_brick)
            brick_group = VGroup(kv_brick, kv_text)
            # Start brick at token, move to backpack
            brick_group.move_to(token_dot.get_center())
            # Calculate new backpack position
            # We stack them onto the backpack visually
            # To keep it simple, we just append to the backpack group and re-arrange
            self.play(
                brick_group.animate.move_to(backpack_ref.get_center() + LEFT * (0.4 * (i+1))),
                run_time=0.5,
                rate_func=smooth
            )
            # Add to group so it moves with hiker
            hiker_group.add(brick_group)
            kv_blocks.add(brick_group)
            # 5. Visual Feedback of Weight
            # Change body color to show stress
            stress_color = interpolate_color(BLUE, RED, i / (total_steps - 1))
            # Scale the "backpack" concept -> actually just adding bricks behind
            # But let's make the hiker tilt back slightly more each time permanently
            tilt_angle = -2 * DEGREES 
            self.play(
                body_ref.animate.set_color(stress_color),
                hiker_group.animate.rotate(tilt_angle),
                run_time=0.2
            )
        # Final Struggle & Bottleneck Text
        bottleneck_text = Text("The Memory Bottleneck", font_size=42, color=RED).to_edge(UP)
        bottleneck_sub = Text("Context Length \u2191 = Cache Size \u2191", font_size=24, color=GREY).next_to(bottleneck_text, DOWN)
        # Flash the heavy backpack
        self.play(
            Write(bottleneck_text),
            FadeIn(bottleneck_sub),
            kv_blocks.animate.set_color(RED),
            hiker_group.animate.scale(0.9), # Shrink slightly under pressure
            run_time=2
        )
        # Hold for narration
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.484
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
