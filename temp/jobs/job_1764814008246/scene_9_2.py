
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
        # Setup sentence and words
        sentence = "The animal didn't cross the street because it was too tired"
        word_list = sentence.split()
        words = VGroup(*[Text(w, font_size=36) for w in word_list])
        words.arrange(RIGHT, buff=0.20)
        words.to_edge(DOWN, buff=1.5)
        # 1. INITIAL STATE: SINGLE HEAD
        # Create single head icon
        single_head_box = Square(side_length=1.2, color=WHITE)
        single_head_text = Text("Single Head", font_size=20).next_to(single_head_box, UP)
        single_head = VGroup(single_head_box, single_head_text)
        single_head.move_to(UP * 2)
        # Create single spotlight (focusing on "it" - index 7)
        focus_index = 7
        target_word = words[focus_index]
        single_spotlight = Rectangle(
            width=target_word.width + 0.15,
            height=target_word.height + 0.15,
            color=YELLOW,
            fill_opacity=0.5,
            stroke_width=0
        )
        single_spotlight.move_to(target_word)
        # Draw a beam from single head to word
        single_beam = Line(
            start=single_head_box.get_bottom(),
            end=single_spotlight.get_top(),
            color=YELLOW,
            stroke_opacity=0.5,
            stroke_width=4
        )
        # 2. MULTI-HEAD SETUP
        # Define colors for 8 heads
        head_colors = [BLUE, RED, GREEN, YELLOW, PURPLE, ORANGE, TEAL, PINK]
        num_heads = len(head_colors)
        # Create the group of 8 small heads
        multi_heads_group = VGroup()
        for i, col in enumerate(head_colors):
            h = Square(side_length=0.5, color=col, fill_opacity=0.2)
            multi_heads_group.add(h)
        multi_heads_group.arrange(RIGHT, buff=0.2)
        multi_heads_group.move_to(UP * 2)
        multi_head_label = Text("Multi-Head Layer", font_size=24).next_to(multi_heads_group, UP)
        # Create the group of 8 spotlights (initially all on "it")
        multi_spotlights_group = VGroup()
        for i, col in enumerate(head_colors):
            s = Rectangle(
                width=target_word.width + 0.15,
                height=target_word.height + 0.15,
                color=col,
                fill_opacity=0.4, # Slightly lower opacity for overlap
                stroke_width=0
            )
            s.move_to(target_word) # Start at "it"
            multi_spotlights_group.add(s)
        # 3. ANIMATION SEQUENCE
        # Intro: Show text and single attention
        self.play(Write(words), run_time=2)
        self.play(
            FadeIn(single_head),
            FadeIn(single_spotlight),
            Create(single_beam),
            run_time=1.5
        )
        self.wait(1)
        # Transformation: Split into Multi-Head
        # Narrator: "Multi-Head Attention solves this by giving the model multiple sets of eyes."
        self.play(
            ReplacementTransform(single_head, VGroup(multi_heads_group, multi_head_label)),
            ReplacementTransform(single_spotlight, multi_spotlights_group),
            FadeOut(single_beam),
            run_time=2
        )
        # Distribution: Heads look at different things
        # Narrator: "Instead of a single attention calculation, we run several in parallel..."
        # Map heads to specific word indices
        # 0:The, 1:animal, 2:didn't, 3:cross, 4:the, 5:street, 6:because, 7:it, 8:was, 9:too, 10:tired
        target_indices = [1, 10, 5, 7, 3, 6, 8, 0] 
        # Blue->Animal, Red->Tired, Green->Street, Yellow->It, Purple->Cross, Orange->Because, Teal->Was, Pink->The
        anims = []
        beams = VGroup()
        for i in range(num_heads):
            # Create animation to move spotlight
            target_idx = target_indices[i]
            target_w = words[target_idx]
            # Resize and move spotlight
            new_spotlight = Rectangle(
                width=target_w.width + 0.15,
                height=target_w.height + 0.15,
                color=head_colors[i],
                fill_opacity=0.4,
                stroke_width=0
            ).move_to(target_w)
            anims.append(Transform(multi_spotlights_group[i], new_spotlight))
            # Create beam lines (to be played after movement or during)
            beam = Line(
                start=multi_heads_group[i].get_bottom(),
                end=new_spotlight.get_top(),
                color=head_colors[i],
                stroke_opacity=0.3,
                stroke_width=2
            )
            beams.add(beam)
        self.play(*anims, run_time=3)
        # Narrator: "...allowing the model to attend to information from different representation subspaces simultaneously."
        # Visualize the connections (beams) appearing
        self.play(
            Create(beams),
            run_time=2
        )
        # Emphasize "animal" (Subject) and "tired" (Context) specifically
        # Pulse the Blue (Head 0) and Red (Head 1) spotlights
        self.play(
            multi_spotlights_group[0].animate.set_fill(opacity=0.8),
            multi_spotlights_group[1].animate.set_fill(opacity=0.8),
            run_time=1
        )
        self.play(
            multi_spotlights_group[0].animate.set_fill(opacity=0.4),
            multi_spotlights_group[1].animate.set_fill(opacity=0.4),
            run_time=1
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.572
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
