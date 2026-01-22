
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
                # ---------------------------------------------------------
        # SCENE SETUP
        # ---------------------------------------------------------
        self.camera.background_color = BLACK
        # Title
        title = Text("Speculative Decoding: Optional Speed Boost", font_size=40, color=BLUE)
        title.to_edge(UP, buff=0.5)
        # Keyboard/Input Area Container
        keyboard_box = RoundedRectangle(corner_radius=0.2, width=12, height=3, color=DARK_GREY, fill_opacity=0.2)
        keyboard_box.shift(DOWN * 0.5)
        input_label = Text("USER INPUT STREAM", font_size=20, color=TEAL).next_to(keyboard_box, UP, buff=0.1, aligned_edge=LEFT)
        # Cursor
        cursor = Rectangle(width=0.05, height=0.6, color=YELLOW, fill_opacity=1)
        start_point = keyboard_box.get_left() + RIGHT * 0.5 + UP * 0.5
        cursor.move_to(start_point)
        # Initial Animation
        self.play(
            Write(title),
            Create(keyboard_box),
            FadeIn(input_label),
            FadeIn(cursor),
            run_time=2,
            rate_func=smooth
        )
        # ---------------------------------------------------------
        # PHASE 1: Standard Typing (Slow)
        # Narration: "However, we don't always throw them away..."
        # ---------------------------------------------------------
        phrase_1 = "The future of AI is "
        text_group_1 = VGroup()
        last_obj = None
        # Type character by character to simulate standard generation
        for char in phrase_1:
            char_obj = Text(char, font="Monospace", font_size=36).set_color(WHITE)
            if last_obj is None:
                char_obj.move_to(start_point, aligned_edge=LEFT)
            else:
                char_obj.next_to(last_obj, RIGHT, buff=0.02)
                char_obj.align_to(last_obj, DOWN)
            text_group_1.add(char_obj)
            last_obj = char_obj
            self.play(
                FadeIn(char_obj, run_time=0.05),
                cursor.animate(run_time=0.05).next_to(char_obj, RIGHT, buff=0.05)
            )
        # ---------------------------------------------------------
        # PHASE 2: Speculative Decoding (Ghost Text)
        # Narration: "These modules can also be used for 'Speculative Decoding'..."
        # ---------------------------------------------------------
        # Visualize MTP Heads (The "Modules")
        mtp_y_pos = cursor.get_top() + UP * 1.5
        heads = VGroup()
        for i in range(2):
            box = Square(side_length=0.6, color=TEAL).set_fill(TEAL, 0.3)
            label = MathTex(f"h_{i+1}", color=WHITE, font_size=24).move_to(box)
            head = VGroup(box, label)
            heads.add(head)
        heads.arrange(RIGHT, buff=2.0)
        # Position heads roughly over where the new words will appear
        heads.move_to([cursor.get_x() + 2.5, mtp_y_pos[1], 0]) 
        mtp_label = Text("MTP Heads (Drafting)", font_size=20, color=TEAL).next_to(heads, UP, buff=0.1)
        self.play(
            FadeIn(heads),
            Write(mtp_label),
            run_time=1
        )
        # Narration: "...acts like a super-autocomplete..."
        # Create Ghost Text
        ghost_words = ["highly ", "predictable."]
        ghost_objs = VGroup()
        current_align = last_obj
        for word in ghost_words:
            w_obj = Text(word, font="Monospace", font_size=36, color=GREY)
            w_obj.next_to(current_align, RIGHT, buff=0.02)
            ghost_objs.add(w_obj)
            current_align = w_obj
        # Arrows from heads to ghost text
        arrows = VGroup()
        for i in range(2):
            start = heads[i].get_bottom()
            end = ghost_objs[i].get_top()
            arr = Arrow(start, end, buff=0.1, color=TEAL, stroke_
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.7
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
