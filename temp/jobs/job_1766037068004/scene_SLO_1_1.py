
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
        # Scene 1: Visualizing the Shift from Bulky KV Caches
        # Duration: ~16.5 seconds
        # 1. SETUP
        # Define the Attention Mechanism area (Left) and the Memory/Cache area (Right)
        attention_block = Rectangle(height=5, width=3, color=BLUE, fill_opacity=0.1)
        attention_label = Text("Standard\nAttention", font_size=24, color=BLUE).move_to(attention_block.get_center())
        attention_group = VGroup(attention_block, attention_label).to_edge(LEFT, buff=1)
        # Define the "GPU Memory" container
        memory_frame = Rectangle(height=6, width=4, color=GREY)
        memory_label = Text("GPU Memory", font_size=24, color=GREY).next_to(memory_frame, UP)
        memory_group = VGroup(memory_frame, memory_label).to_edge(RIGHT, buff=1)
        # Memory Usage Bar (starts empty)
        memory_fill = Rectangle(height=0.1, width=4, color=RED, fill_opacity=0.8).align_to(memory_frame, DOWN).align_to(memory_frame, LEFT)
        # 2. ANIMATION START
        self.play(
            FadeIn(attention_group),
            Create(memory_group),
            run_time=1.5
        )
        # Narrative: "In standard Transformer architectures, the Key-Value cache becomes a massive bottleneck."
        # Visual: Stream of tokens entering
        tokens = VGroup()
        cache_blocks = VGroup() # To store the accumulated KV blocks
        # Loop to simulate tokens processing and cache filling
        # We will process 4 tokens to show accumulation
        start_y_pos = memory_frame.get_bottom()[1] + 0.2
        for i in range(4):
            # Create a token
            token = Square(side_length=0.4, color=WHITE, fill_opacity=1)
            token.next_to(attention_block, LEFT, buff=2)
            token_label = Text("t", font_size=16, color=BLACK).move_to(token)
            token_grp = VGroup(token, token_label)
            # Animate token entering the block
            self.play(token_grp.animate.move_to(attention_block.get_center()), run_time=0.5)
            # Narrative: "For every single token across dozens of attention heads..."
            # Visual: Token explodes into multiple K and V tensors (representing heads)
            # Create a stack of K and V blocks (representing multi-head)
            # We create 3 layers to represent "dozens of heads" visually abstracting
            head_stack = VGroup()
            colors = [TEAL, TEAL_D, TEAL_E]
            for j in range(3):
                k_block = Rectangle(height=0.3, width=1.2, color=colors[j], fill_opacity=0.6)
                v_block = Rectangle(height=0.3, width=1.2, color=colors[j], fill_opacity=0.6)
                # Label them
                k_txt = Text("K", font_size=14).move_to(k_block)
                v_txt = Text("V", font_size=14).move_to(v_block)
                kv_pair = VGroup(k_block, k_txt, v_block, v_txt)
                kv_pair.arrange(RIGHT, buff=0.1)
                head_stack.add(kv_pair)
            head_stack.arrange(DOWN, buff=0.1).move_to(attention_block.get_center())
            # Transform token into the stack of KV matrices
            self.play(
                FadeOut(token_grp),
                FadeIn(head_stack),
                run_time=0.4
            )
            # Narrative: "...the model must store bulky Key and Value tensors..."
            # Visual: Move the stack to the memory cache
            # Calculate target position in memory (stacking upwards)
            target_pos = memory_frame.get_bottom() + UP * (0.5 + i * 1.2)
            # Animate moving to cache and turning RED (representing memory cost)
            self.play(
                head_stack.animate.move_to(target_pos).set_color(RED),
                run_time=0.8
            )
            # Narrative: "...rapidly consuming gigabytes of GPU memory."
            # Update the memory fill bar
            new_fill_height = (i + 1) * 1.4 # Increment height
            new_memory_fill = Rectangle(
                height=new_fill_height, 
                width=3.8, 
                color=RED, 
                fill_opacity=0.3
            ).align_to(memory_frame, DOWN).move_to(memory_frame.get_center(), coor_mask=[1, 0, 0]) # Keep X center
            # Ensure alignment is correct relative to frame bottom
            new_memory_fill.move_to(memory_frame.get_bottom(), aligned_edge=DOWN)
            self.play(
                Transform(memory_fill, new_memory_fill),
                run_time=0.2
            )
            cache_blocks.add(head_stack)
        # 3. EMPHASIS
        # Flash the full memory
        warning_text = Text("MEMORY FULL", font_size=36, color=RED).move_to(memory_frame.get_center())
        warning_bg = Rectangle(width=4.2, height=1, color=BLACK, fill_opacity=0.8).move_to(warning_text)
        self.play(
            memory_frame.animate.set_stroke(color=RED, width=8),
            FadeIn(warning_bg),
            Write(warning_text),
            run_time=1.5
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.46
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
