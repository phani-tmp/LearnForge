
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
        # Create Encoder Keys (Top Row)
        # Visualizing the 'memory' of the encoder as a row of vectors
        key_box_config = {"height": 1.0, "width": 1.2, "fill_opacity": 0.4, "stroke_width": 2}
        keys = VGroup(*[
            Rectangle(color=YELLOW, **key_box_config) for _ in range(5)
        ]).arrange(RIGHT, buff=0.5).to_edge(UP, buff=1.5)
        # Labels for Keys
        key_labels = VGroup(*[
            Text(f"Key {i+1}", font_size=20, color=WHITE).move_to(k) for i, k in enumerate(keys)
        ])
        encoder_group = VGroup(keys, key_labels)
        # Create Decoder Query (Bottom)
        # Visualizing the current state of the decoder looking for information
        query = Rectangle(color=BLUE, **key_box_config).to_edge(DOWN, buff=1.5)
        query_label = Text("Query", font_size=20, color=WHITE).move_to(query)
        decoder_group = VGroup(query, query_label)
        # Animation 1: Setup Scene (approx 2s)
        # Introduce the actors: Keys and Query
        self.play(
            FadeIn(encoder_group, shift=DOWN * 0.5),
            FadeIn(decoder_group, shift=UP * 0.5),
            run_time=2
        )
        # Animation 2: Scanning Action (approx 2.5s)
        # "Matching the Decoder's Query against the Encoder's Keys."
        # Draw lines from Query to every Key to show the dot product/comparison mechanism
        connections = VGroup()
        for k in keys:
            line = Line(
                start=query.get_top(), 
                end=k.get_bottom(), 
                color=WHITE, 
                stroke_width=2, 
                stroke_opacity=0.5
            )
            connections.add(line)
        self.play(
            Create(connections, lag_ratio=0.1),
            run_time=2
        )
        self.wait(0.5)
        # Animation 3: Query Focus (approx 1.5s)
        # "It asks, 'For the word I am generating now...'"
        # Highlight the Query to show it is the active agent
        self.play(
            query.animate.set_fill(BLUE, opacity=0.9).set_stroke(width=4),
            connections.animate.set_stroke(opacity=0.2), # Dim lines temporarily
            run_time=1.5
        )
        # Animation 4: Relevance/Attention Weights (approx 3s)
        # "...which parts of the input sentence are most relevant?'"
        # Define hypothetical attention scores (Key 2 and 4 are highly relevant)
        scores = [0.1, 0.9, 0.1, 0.8, 0.2]
        weight_bars = VGroup()
        key_animations = []
        line_animations = []
        # Prepare animations based on relevance scores
        for i, score in enumerate(scores):
            k = keys[i]
            label = key_labels[i]
            line = connections[i]
            # Logic: High score = TEAL/Solid, Low score = GREY/Dim
            if score > 0.5:
                target_color = TEAL
                target_fill_opacity = 0.8
                line_width = 8          # Thick line for strong connection
                line_opacity = 0.8
                text_color = WHITE
            else:
                target_color = GREY
                target_fill_opacity = 0.1
                line_width = 1          # Thin line for weak connection
                line_opacity = 0.1
                text_color = DARK_GREY
            # Animate Key appearance
            key_animations.append(
                k.animate.set_color(target_color).set_fill(target_color, opacity=target_fill_opacity)
            )
            key_animations.append(label.animate.set_color(text_color))
            # Animate Connection line thickness (visualization of attention weight)
            line_animations.append(
                line.animate.set_color(target_color).set_stroke(width=line_width, opacity=line_opacity)
            )
            # Create Weight Bar (Heatmap visualization)
            bar = Rectangle(
                width=1.2, height=score * 1.5, 
                color=target_color, fill_opacity=0.9, stroke_width=0
            )
            bar.next_to(k, UP, buff=0.1)
            weight_bars.add(bar)
        # Execute the relevance reveal
        self.play(
            *key_animations,
            *line_animations,
            FadeIn(weight_bars, shift=UP * 0.2),
            run_time=3
        )
        # Animation 5: Hold (approx 2.2s)
        # Allow viewer to process the final state: Query strongly connected to specific Keys
        self.wait(2.2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.204
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
