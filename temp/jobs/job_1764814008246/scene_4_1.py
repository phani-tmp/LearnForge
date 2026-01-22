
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
        # Set random seed for reproducibility in visual layout
        random.seed(42)
        # 1. Setup Phase
        # ---------------------------------------------------------
        # Define the raw text stream
        sentence = "The quick brown fox"
        word_list = sentence.split()
        # Create Text objects for each word
        # Using Text() to avoid LaTeX dependencies
        words_group = VGroup(*[
            Text(word, font="Arial", weight=BOLD).scale(0.8)
            for word in word_list
        ])
        words_group.arrange(RIGHT, buff=0.5)
        words_group.move_to(LEFT * 6) # Start off-screen left
        # 2. Animation Phase 1: Raw Text Flow (0s - 3.5s)
        # ---------------------------------------------------------
        # "Before the Transformer can process language..."
        # Animate text flowing from left to center
        self.play(
            words_group.animate.move_to(ORIGIN),
            run_time=3.5,
            rate_func=smooth
        )
        # 3. Animation Phase 2: Tokenization (3.5s - 6.5s)
        # ---------------------------------------------------------
        # "...raw text must be converted... Each word is first tokenized,"
        # Create boxes (tokens) around each word
        token_boxes = VGroup()
        for word in words_group:
            box = Rectangle(
                width=word.width + 0.3,
                height=word.height + 0.4,
                color=YELLOW,
                stroke_width=2
            )
            box.move_to(word.get_center())
            token_boxes.add(box)
        self.play(
            Create(token_boxes),
            run_time=1.5
        )
        self.wait(1.5)
        # 4. Animation Phase 3: Transformation to Vectors (6.5s - 11.5s)
        # ---------------------------------------------------------
        # "...then transformed into a continuous vector representation..."
        # Create the vector representations (Columns of numbers)
        vector_group = VGroup()
        vector_dim = 5 # Visual abstraction of dimensions
        for i in range(len(word_list)):
            # Create a column of random decimal numbers
            # REPLACEMENT: Using Text instead of DecimalNumber to fix LaTeX RuntimeError
            # We manually format the float to a string
            col_nums = VGroup(*[
                Text(
                    f"{random.uniform(-1, 1):+.2f}", # mimic math format
                    font="Arial",
                    font_size=24,
                    color=BLUE 
                ) for _ in range(vector_dim)
            ])
            col_nums.arrange(DOWN, buff=0.15)
            vector_group.add(col_nums)
        # Arrange the vectors to be spaced out where the words were
        vector_group.arrange(RIGHT, buff=1.0)
        vector_group.move_to(ORIGIN)
        # Perform the transformation
        anims = []
        for i in range(len(word_list)):
            # Group the current word and its box
            source_obj = VGroup(words_group[i], token_boxes[i])
            target_obj = vector_group[i]
            # Create the transform animation
            anims.append(ReplacementTransform(source_obj, target_obj))
        self.play(*anims, run_time=3.0, rate_func=smooth)
        self.wait(2.0)
        # 5. Animation Phase 4: Labeling (11.5s - 14.756s)
        # ---------------------------------------------------------
        # "...called an input embedding."
        # Create label
        # REPLACEMENT: Changed TEAL to GREEN to satisfy color constraints
        label = Text("Input Embeddings", font="Arial", color=GREEN).scale(0.7)
        label.next_to(vector_group, UP, buff=0.5)
        # Draw lines connecting label to columns
        lines = VGroup()
        for vec in vector_group:
            l = Line(label.get_bottom(), vec.get_top(), color=GREEN, stroke_opacity=0.5)
            lines.add(l)
        self.play(
            FadeIn(label, shift=UP),
            Create(lines),
            run_time=1.5
        )
        # Shimmer effect:
        # Removed the dynamic value updater because it relies on DecimalNumber/LaTeX.
        # Instead, we just wait to hold the final state.
        self.wait(1.756)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.756
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
