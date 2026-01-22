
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
        # Scene 6: Optimization: Absorbed Matrix Multiplications (W_UQ and W_UK) - Part 7
        # Visual Plan: Zoom out to full MLA block, fast tokens, small c_KV cache, RoPE path, Final Text.
        def construct_mla_scene(self):
            # 1. Define Style and Objects
            # ---------------------------
            # Colors
            c_input = GREY
            c_kv = TEAL      # The efficient compressed cache
            c_heads = BLUE
            c_rope = YELLOW
            c_token = WHITE
            # Architecture Components
            # Input Embedding at bottom
            input_block = Rectangle(height=0.8, width=4, color=c_input, fill_opacity=0.2)
            input_block.move_to(DOWN * 2.5)
            input_text = Text("Input Embedding", font_size=20, color=c_input).move_to(input_block)
            # The "Hero": Compressed KV Cache (Small box)
            # Positioned to the left to show the "Latent" path
            kv_cache_box = Rectangle(height=1.0, width=1.2, color=c_kv, fill_opacity=0.3)
            kv_cache_box.move_to(LEFT * 2 + DOWN * 0.5)
            kv_label = Text("c_KV", font_size=24, color=c_kv).move_to(kv_cache_box)
            kv_sub = Text("Compressed", font_size=14, color=c_kv).next_to(kv_label, DOWN, buff=0.1)
            kv_group = VGroup(kv_cache_box, kv_label, kv_sub)
            # Attention Heads (Destination) at top
            heads_group = VGroup()
            for i in range(4):
                head = Square(side_length=0.8, color=c_heads, fill_opacity=0.2)
                heads_group.add(head)
            heads_group.arrange(RIGHT, buff=0.2)
            heads_group.move_to(UP * 1.5)
            heads_label = Text("Multi-Head Attention", font_size=20, color=c_heads).next_to(heads_group, UP, buff=0.2)
            # RoPE Module (Rotary Positional Embeddings) on the right
            rope_circle = Circle(radius=0.5, color=c_rope, fill_opacity=0.2)
            rope_circle.move_to(RIGHT * 3 + DOWN * 0.5)
            rope_label = Text("RoPE", font_size=20, color=c_rope).move_to(rope_circle)
            rope_group = VGroup(rope_circle, rope_label)
            # Connections (Paths)
            # Path 1: Input -> Compressed KV
            line_in_kv = Line(input_block.get_top(), kv_cache_box.get_bottom(), color=c_input)
            # Path 2: Compressed KV -> Heads (Decompression/Absorption)
            line_kv_heads = Line(kv_cache_box.get_top(), heads_group.get_bottom() + LEFT*1, color=c_kv)
            # Path 3: Input -> Heads (Query Path - direct)
            line_in_heads = Line(input_block.get_top(), heads_group.get_bottom() + RIGHT*0.5, color=c_heads)
            # Path 4: RoPE -> Heads (Injection)
            line_rope_heads = Line(rope_circle.get_top(), heads_group.get_right() + DOWN*0.5, color=c_rope)
            # Adjust RoPE line to be a bit more elegant (curved manually via points or just straight for simplicity in logic)
            # Let's stick to straight for clean "schematic" look, but dashed to show it's positional info
            architecture_lines = VGroup(line_in_kv, line_kv_heads, line_in_heads, line_rope_heads)
            architecture_nodes = VGroup(input_block, input_text, kv_group, heads_group, heads_label, rope_group)
            full_mla_block = VGroup(architecture_lines, architecture_nodes)
            # 2. Animation Sequence
            # ---------------------
            # Phase 1: Build the streamlined architecture (Zoomed in initially)
            # We simulate "Zoom Out" later by scaling down. For now, create at normal scale.
            self.play(
                FadeIn(input_block),
                Write(input_text),
                run_time=1.0
            )
            self.play(
                Create(architecture_lines),
                FadeIn(kv_group),
                FadeIn(heads_group),
                Write(heads_label),
                FadeIn(rope_group),
                run_time=2.0
            )
            # Phase 2: Fast Moving Tokens (Efficiency)
            # Create dots to represent data flow
            # Stream 1: Through the Compressed KV (The efficiency path)
            tokens_kv = VGroup(*[Dot(color=c_kv, radius=0.08) for _ in range(5)])
            # Stream 2: Query Path
            tokens_q = VGroup(*[Dot(color=c_heads, radius=0.08) for _ in range(5)])
            # Stream 3: RoPE Path
            tokens_rope = VGroup(*[Dot(color=c_rope, radius=0.08) for _ in range(3)])
            # Define update functions for flow
            def move_tokens(mob, path_line, speed_offset):
                # Simple linear interpolation along the line
                alpha = (self.renderer.time * 1.5 + speed_offset) % 1
                start = path_line.get_start()
                end = path_line.get_end()
                mob.move_to(start + (end - start) * alpha)
            # Add updaters
            for i, token in enumerate(tokens_kv):
                # Split path: Input->KV then KV->Heads. We'll simulate just KV->Heads for visual clarity of the cache
                # Actually, let's do Input -> KV -> Heads. 
                # To keep it simple without complex path objects: just flash them on the lines.
                pass
            # Alternative: Use ShowPassingFlash for "Fast" effect
            # This looks cleaner and "faster" than individual dots for high-bandwidth data
            self.wait(0.5)
            # Narration: "We maintain high performance... significantly smaller KV cache."
            # Highlight the KV box
            self.play(
                kv_cache_box.animate.set_stroke(color=WHITE, width=4),
                Flash(kv_cache_box, color=WHITE, line_length=0.2, num_lines=8),
                run_time=1.0
            )
            self.play(kv_cache_box.animate.set_stroke(color=c_kv, width=2), run_time=0.5)
            # Flow Animation Loop (approx 4 seconds)
            # We use multiple ShowPassingFlash to simulate high throughput
            for _ in range(4):
                self.play(
                    # KV Path (Green)
                    ShowPassingFlash(line_in_kv.copy().set_color(c_kv), time_width=0.3, run_time=0.8),
                    ShowPassingFlash(line_kv_heads.copy().set_color(c_kv), time_width=0.3, run_time=0.8),
                    # Query Path (Blue)
                    ShowPassingFlash(line_in_heads.copy().set_color(c_heads), time_width=0.3, run_time=0.8),
                    # RoPE Path (Yellow) - Merging in
                    ShowPassingFlash(line_rope_heads.copy().set_color(c_rope), time_width=0.3, run_time=0.8),
                    rate_func=linear
                )
            # Phase 3: Zoom Out and Final Branding
            # Narration: "Enables DeepSeek-V3 to manage its 671 billion parameters..."
            full_scene_group = VGroup(full_mla_block, tokens_kv, tokens_q, tokens_rope) # Group everything
            title_text = Text("DeepSeek-V3", font_size=48, weight=BOLD, color=BLUE)
            subtitle_text = Text("Multi-head Latent Attention", font_size=32, color=WHITE)
            title_group = VGroup(title_text, subtitle_text).arrange(DOWN)
            title_group.move_to(ORIGIN)
            # Animate: Scale down the block and fade it to background/top, bring in text
            self.play(
                full_mla_block.animate.scale(0.6).to_edge(UP).set_opacity(0.5),
                run_time=1.5
            )
            self.play(
                Write(title_text),
                run_time=1.0
            )
            self.play(
                FadeIn(subtitle_text, shift=UP * 0.2),
                run_time=1.0
            )
            # Final flourish: A line sweeping under the text
            underline = Line(LEFT * 4, RIGHT * 4, color=TEAL).next_to(subtitle_text, DOWN)
            self.play(Create(underline), run_time=1.0)
            self.wait(2.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.556
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
