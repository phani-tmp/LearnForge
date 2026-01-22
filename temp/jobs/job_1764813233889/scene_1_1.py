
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
        # Create the input sentence data
        words = ["The", "cat", "sat", "down"]
        # Create VGroups for layout
        box_group = VGroup()
        text_group = VGroup()
        arrow_group = VGroup()
        h_label_group = VGroup()
        # 1. SETUP: Create boxes and text
        for word in words:
            # Use Text instead of Text
            t = Text(word, font_size=36, color=WHITE)
            # Create a box around the word
            box = RoundedRectangle(corner_radius=0.2, width=2.0, height=1.2, color=BLUE)
            box.set_fill(BLACK, opacity=0) # Initially empty
            text_group.add(t)
            box_group.add(box)
        # Arrange boxes horizontally
        box_group.arrange(RIGHT, buff=1.5)
        # align text to boxes
        for i, t in enumerate(text_group):
            t.move_to(box_group[i].get_center())
        # Create a master group for the timeline
        timeline = VGroup(box_group, text_group)
        timeline.move_to(ORIGIN)
        # 2. ANIMATION START (0.0s - 2.0s)
        # Narration: "Recurrent neural networks..."
        self.play(
            FadeIn(box_group, shift=UP),
            Write(text_group),
            run_time=2.0
        )
        # 3. SEQUENTIAL PROCESSING LOOP (2.0s - 12.0s)
        # Narration: "...process language strictly sequentially."
        previous_box = None
        for i in range(len(words)):
            current_box = box_group[i]
            current_text = text_group[i]
            # Active state visual
            active_color = BLUE
            processed_color = GREY
            # Animate current box activating
            self.play(
                current_box.animate.set_fill(active_color, opacity=0.5).set_stroke(active_color),
                current_text.animate.set_color(WHITE),
                run_time=0.8
            )
            # If there is a previous box, show the hidden state transfer
            # Narration: "...calculate a hidden state... based on previous step."
            if previous_box is not None:
                # Create arrow from previous to current
                arrow = Arrow(
                    start=previous_box.get_right(),
                    end=current_box.get_left(),
                    buff=0.1,
                    color=YELLOW,
                    stroke_width=6,
                    max_tip_length_to_length_ratio=0.15
                )
                # Label for hidden state (No Text allowed)
                h_label = Text("h", font_size=24, color=YELLOW)
                h_label.next_to(arrow, UP, buff=0.1)
                # Animate the flow of information
                self.play(
                    Create(arrow),
                    FadeIn(h_label, shift=UP * 0.2),
                    # Lock the previous box (turn grey to show it's done)
                    previous_box.animate.set_fill(processed_color, opacity=0.3).set_stroke(processed_color),
                    run_time=1.5
                )
                arrow_group.add(arrow)
                h_label_group.add(h_label)
            else:
                # Just a small pause for the first word to establish rhythm
                self.wait(0.5)
            previous_box = current_box
        # 4. FINAL STATE (12.0s - 13.5s)
        # Lock the final box
        self.play(
            previous_box.animate.set_fill(GREY, opacity=0.3).set_stroke(GREY),
            run_time=1.0
        )
        # Final clean pause
        self.wait(0.412)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(13.412)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
