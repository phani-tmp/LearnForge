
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
        # Scene 3: Implementing De-coupled Rotary Positional Embeddings (RoPE) - Part 3
        # 1. Setup Objects
        # Input Hidden State (h_t)
        input_circle = Circle(radius=0.5, color=BLUE, fill_opacity=0.5)
        input_label = Text("h_t", font_size=24, color=WHITE)
        input_group = VGroup(input_circle, input_label).move_to(LEFT * 5)
        # Compressed KV Node (c_KV) - Initially positioned relative to input
        content_circle = Circle(radius=0.4, color=TEAL, fill_opacity=0.5)
        content_label = Text("c_KV", font_size=20, color=WHITE)
        content_group = VGroup(content_circle, content_label).move_to(LEFT * 2)
        # Connection from Input to Content
        line_input_content = Arrow(start=input_group.get_right(), end=content_group.get_left(), color=BLUE, buff=0.1)
        # KV Cache Storage Visualization
        cache_box = Rectangle(width=2.5, height=3.5, color=GREY)
        cache_label = Text("KV Cache", font_size=24, color=GREY_A).next_to(cache_box, UP)
        cache_group = VGroup(cache_box, cache_label).move_to(RIGHT * 4)
        # Create a slot inside the cache for the content vector
        cache_slot = Rectangle(width=2.0, height=0.6, color=TEAL, stroke_opacity=0.5).move_to(cache_box.get_center() + UP)
        slot_label = Text("Content", font_size=16, color=TEAL).next_to(cache_slot, LEFT, buff=0.1)
        # Positional Path Objects (The "Decoupled" branch)
        # Position Node
        pos_circle = Circle(radius=0.4, color=YELLOW, fill_opacity=0.5)
        pos_label = Text("k_R", font_size=20, color=WHITE) # k^R representation
        pos_group = VGroup(pos_circle, pos_label).move_to(LEFT * 2 + DOWN * 2)
        # Connection from Input to Position (Branching off)
        line_input_pos = Arrow(start=input_group.get_right(), end=pos_group.get_left(), color=YELLOW, buff=0.1)
        # Path Labels
        text_content_path = Text("Content Path", font_size=20, color=TEAL).next_to(line_input_content, UP)
        text_pos_path = Text("Decoupled Positional Path", font_size=20, color=YELLOW).next_to(line_input_pos, DOWN)
        # 2. Animations
        # Initial State: Show h_t and c_KV connected
        self.play(
            FadeIn(input_group),
            FadeIn(content_group),
            Create(line_input_content),
            run_time=1.5
        )
        # Bring in the Cache
        self.play(FadeIn(cache_group), Create(cache_slot), FadeIn(slot_label), run_time=1.5)
        # Action: Move c_KV into the Cache
        # We create a copy to represent the data flowing into the cache, 
        # while keeping the node visible as part of the architecture
        c_kv_copy = content_group.copy()
        self.play(
            c_kv_copy.animate.move_to(cache_slot.get_center()).scale(0.8),
            run_time=2.0
        )
        self.wait(0.5)
        # Narration: "...compression can blur precise positional information."
        # Visual: Show the content node turning slightly grey/blurry then back
        self.play(
            content_circle.animate.set_color(GREY),
            content_label.animate.set_opacity(0.5),
            run_time=1.5
        )
        blur_text = Text("Position Blurred?", font_size=18, color=RED).next_to(content_group, UP)
        self.play(Write(blur_text), run_time=1.0)
        self.wait(0.5)
        # Narration: "To solve this, MLA introduces a separate, parallel pathway."
        # Visual: Restore content node, Create the split
        self.play(
            content_circle.animate.set_color(TEAL),
            content_label.animate.set_opacity(1),
            FadeOut(blur_text),
            run_time=1.0
        )
        # Animate the branch growing from h_t
        self.play(
            Create(line_input_pos),
            FadeIn(pos_group),
            run_time=2.0
        )
        # Label the paths to emphasize parallelism
        self.play(
            Write(text_content_path),
            Write(text_pos_path),
            run_time=2.0
        )
        # Final visual: Show data flowing through both parallel lines
        # We use small dots moving along the lines
        dot_content = Dot(color=TEAL).move_to(line_input_content.get_start())
        dot_pos = Dot(color=YELLOW).move_to(line_input_pos.get_start())
        self.play(
            MoveAlongPath(dot_content, line_input_content),
            MoveAlongPath(dot_pos, line_input_pos),
            run_time=1.16  # Adjust to hit exactly ~14.66 total
        )
        self.play(
            FadeOut(dot_content),
            FadeOut(dot_pos),
            run_time=0.5
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.66
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
