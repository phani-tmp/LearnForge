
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
        # Scene 5: The Compressed Cache Strategy - Part 1
        # Duration: ~17.852 seconds
        # 1. Setup Environment
        # Dark background is default in Manim.
        # Define colors for clarity
        K_COLOR = TEAL
        V_COLOR = YELLOW
        MEM_SAFE = GREEN
        MEM_WARN = ORANGE
        MEM_CRIT = RED
        # 2. Central Attention Mechanism
        attn_box = Rectangle(width=4, height=2, color=BLUE, fill_opacity=0.2)
        attn_label = Text("Multi-Head Attention", font_size=24, color=BLUE_A).move_to(attn_box.get_center())
        attn_group = VGroup(attn_box, attn_label).shift(DOWN * 1.5)
        # 3. Memory Usage Bar (VRAM)
        mem_bar_bg = Rectangle(width=0.5, height=5, color=GREY, fill_opacity=0.1)
        mem_bar_bg.to_edge(RIGHT, buff=1)
        mem_bar_fill = Rectangle(width=0.5, height=0.1, color=MEM_SAFE, fill_opacity=0.8)
        mem_bar_fill.align_to(mem_bar_bg, DOWN)
        mem_label = Text("VRAM Usage", font_size=20).next_to(mem_bar_bg, UP)
        mem_group = VGroup(mem_bar_bg, mem_bar_fill, mem_label)
        # 4. Cache Containers (Visual placeholders)
        k_label = Text("Key Cache (K)", font_size=24, color=K_COLOR).move_to(UP * 2.5 + LEFT * 3)
        v_label = Text("Value Cache (V)", font_size=24, color=V_COLOR).move_to(UP * 2.5 + RIGHT * 1)
        # Initialize Scene
        self.play(
            FadeIn(attn_group),
            FadeIn(mem_group),
            Write(k_label),
            Write(v_label),
            run_time=2.0
        )
        # Narration sync: "To understand DeepSeek-V3's efficiency..."
        self.wait(1)
        # 5. Animation Loop: Sequence Processing & Cache Accumulation
        # We simulate tokens entering and generating heavy matrices
        sequence_length = 7
        cache_objects = VGroup()
        # Helper to create a "Heavy Matrix" (Pseudo-3D look with stacked rectangles)
        def create_matrix(color, label_text):
            base = Square(side_length=0.8, color=color, fill_opacity=0.5)
            grid = VGroup(*[
                Line(base.get_corner(UL) + RIGHT * i * 0.2, base.get_corner(DL) + RIGHT * i * 0.2, stroke_width=1, color=WHITE)
                for i in range(1, 4)
            ])
            # Add a "side" to make it look 3D/thick
            side = Polygon(
                base.get_corner(UR), base.get_corner(DR), 
                base.get_corner(DR) + RIGHT * 0.2 + UP * 0.1, 
                base.get_corner(UR) + RIGHT * 0.2 + UP * 0.1,
                color=color, fill_opacity=0.3, stroke_width=1
            )
            # Add a "top"
            top = Polygon(
                base.get_corner(UL), base.get_corner(UR),
                base.get_corner(UR) + RIGHT * 0.2 + UP * 0.1,
                base.get_corner(UL) + RIGHT * 0.2 + UP * 0.1,
                color=color, fill_opacity=0.3, stroke_width=1
            )
            txt = Text(label_text, font_size=20, color=WHITE).move_to(base)
            return VGroup(base, grid, side, top, txt)
        # Loop representing sequence growth
        for i in range(sequence_length):
            # 1. Input Token
            token = Circle(radius=0.15, color=WHITE, fill_opacity=1)
            token.move_to(attn_box.get_left() + LEFT * 2)
            # 2. Move token into attention
            self.play(
                token.animate.move_to(attn_box.get_center()),
                run_time=0.4,
                rate_func=smooth
            )
            # 3. Generate K and V matrices
            k_mat = create_matrix(K_COLOR, "K")
            v_mat = create_matrix(V_COLOR, "V")
            # Start them at attention box
            k_mat.move_to(attn_box.get_center())
            v_mat.move_to(attn_box.get_center())
            # 4. Move to Cache Stacks
            # Calculate stack positions
            k_target_pos = k_label.get_bottom() + DOWN * 0.6 + DOWN * (i * 0.15) + RIGHT * (i * 0.15) 
            v_target_pos = v_label.get_bottom() + DOWN * 0.6 + DOWN * (i * 0.15) + RIGHT * (i * 0.15)
            # 5. Update Memory Bar
            progress = (i + 1) / sequence_length
            new_height = 5 * progress
            # Determine color based on fullness
            if progress < 0.5:
                bar_color = MEM_SAFE
            elif progress < 0.8:
                bar_color = MEM_WARN
            else:
                bar_color = MEM_CRIT
            new_bar = Rectangle(width=0.5, height=new_height, color=bar_color, fill_opacity=0.8)
            new_bar.align_to(mem_bar_bg, DOWN)
            new_bar.match_x(mem_bar_bg)
            # Animate Cache storage and VRAM increase simultaneously
            self.play(
                FadeOut(token), # Token consumed
                k_mat.animate.move_to(k_target_pos).scale(0.8),
                v_mat.animate.move_to(v_target_pos).scale(0.8),
                Transform(mem_bar_fill, new_bar),
                run_time=0.8
            )
            cache_objects.add(k_mat, v_mat)
        # 6. Bottleneck Emphasis
        # Narration sync: "...must store heavy Key and Value matrices..."
        bottleneck_text = Text("Bottleneck: Linear Memory Growth", font_size=30, color=RED)
        bottleneck_text.move_to(UP * 3.5)
        # Flash the memory bar and the stacks
        self.play(
            mem_bar_fill.animate.set_color(RED),
            Write(bottleneck_text),
            run_time=1.0
        )
        # Visual indication of "Heaviness"
        # Group the stacks and shake them slightly or highlight them
        k_group_rect = SurroundingRectangle(VGroup(*[c for c in cache_objects if c.get_center()[0] < 0]), color=RED, buff=0.1)
        v_group_rect = SurroundingRectangle(VGroup(*[c for c in cache_objects if c.get_center()[0] > 0]), color=RED, buff=0.1)
        self.play(
            Create(k_group_rect),
            Create(v_group_rect),
            run_time=1.0
        )
        # Final pause to fill time
        self.wait(3.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.852
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
