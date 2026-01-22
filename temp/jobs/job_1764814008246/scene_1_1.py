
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
        # Create the title text
        title = Text("Sequential Computation in RNNs", font_size=36)
        title.to_edge(UP)
        # Define visual constants
        BOX_SIZE = 1.5
        SPACING = 3.5
        LOCKED_COLOR = GREY
        ACTIVE_COLOR = GREEN
        ARROW_COLOR = YELLOW
        # Create the timeline boxes (Hidden States)
        # Box 1: Time t-1
        box_prev = RoundedRectangle(corner_radius=0.2, height=BOX_SIZE, width=BOX_SIZE)
        box_prev.set_fill(LOCKED_COLOR, opacity=0.5)
        box_prev.set_stroke(WHITE, 2)
        box_prev.move_to(LEFT * SPACING)
        label_prev = Text("t-1", font_size=24).move_to(box_prev)
        group_prev = VGroup(box_prev, label_prev)
        # Box 2: Time t
        box_curr = RoundedRectangle(corner_radius=0.2, height=BOX_SIZE, width=BOX_SIZE)
        box_curr.set_fill(LOCKED_COLOR, opacity=0.5)
        box_curr.set_stroke(WHITE, 2)
        box_curr.move_to(ORIGIN)
        label_curr = Text("t", font_size=24).move_to(box_curr)
        group_curr = VGroup(box_curr, label_curr)
        # Box 3: Time t+1
        box_next = RoundedRectangle(corner_radius=0.2, height=BOX_SIZE, width=BOX_SIZE)
        box_next.set_fill(LOCKED_COLOR, opacity=0.5)
        box_next.set_stroke(WHITE, 2)
        box_next.move_to(RIGHT * SPACING)
        label_next = Text("t+1", font_size=24).move_to(box_next)
        group_next = VGroup(box_next, label_next)
        # Create "Locked" indicators (Text above boxes)
        lock_text_curr = Text("WAITING", font_size=20, color=RED)
        lock_text_curr.next_to(box_curr, UP, buff=0.2)
        lock_text_next = Text("WAITING", font_size=20, color=RED)
        lock_text_next.next_to(box_next, UP, buff=0.2)
        # Create Arrows
        arrow_1 = Arrow(start=box_prev.get_right(), end=box_curr.get_left(), buff=0.1, color=GREY)
        arrow_2 = Arrow(start=box_curr.get_right(), end=box_next.get_left(), buff=0.1, color=GREY)
        # Group everything for initial fade in
        scene_objects = VGroup(
            title, 
            group_prev, group_curr, group_next, 
            arrow_1, arrow_2, 
            lock_text_curr, lock_text_next
        )
        # --- ANIMATION SEQUENCE (approx 13.2s) ---
        # 1. Setup Scene (2s)
        self.play(FadeIn(scene_objects), run_time=1.5)
        self.wait(0.5)
        # 2. Process first step (t-1) (2.5s)
        # "To compute the hidden state for the current word..."
        # Emphasize the first box turning active
        self.play(
            box_prev.animate.set_fill(ACTIVE_COLOR, opacity=0.8),
            box_prev.animate.set_stroke(ACTIVE_COLOR, 4),
            run_time=1.5
        )
        self.wait(1.0)
        # 3. Dependency Flow 1 (t-1 -> t) (3s)
        # "...the model must wait for the previous word's state..."
        # Animate arrow changing color and moving
        arrow_1_active = Arrow(start=box_prev.get_right(), end=box_curr.get_left(), buff=0.1, color=ARROW_COLOR)
        self.play(Create(arrow_1_active), run_time=1.5)
        # Unlock the second box
        self.play(
            FadeOut(lock_text_curr, scale=0.5),
            box_curr.animate.set_fill(ACTIVE_COLOR, opacity=0.8),
            box_curr.animate.set_stroke(ACTIVE_COLOR, 4),
            run_time=1.0
        )
        self.wait(0.5)
        # 4. Dependency Flow 2 (t -> t+1) (3s)
        # Show the pattern continuing
        arrow_2_active = Arrow(start=box_curr.get_right(), end=box_next.get_left(), buff=0.1, color=ARROW_COLOR)
        self.play(Create(arrow_2_active), run_time=1.5)
        # Unlock the third box
        self.play(
            FadeOut(lock_text_next, scale=0.5),
            box_next.animate.set_fill(ACTIVE_COLOR, opacity=0.8),
            box_next.animate.set_stroke(ACTIVE_COLOR, 4),
            run_time=1.0
        )
        self.wait(0.5)
        # 5. Conclusion/Hold (2.7s)
        # Add a summary text below
        summary = Text("Strictly Sequential = Slow", font_size=28, color=YELLOW)
        summary.next_to(group_curr, DOWN, buff=1.0)
        self.play(Write(summary), run_time=1.5)
        self.wait(1.244)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.244
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
