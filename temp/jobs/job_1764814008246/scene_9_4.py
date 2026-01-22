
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
        # Setup the sentence data
        sentence_words = ["The", "dog", "runs", "because", "it", "is", "happy"]
        # Create Left Group (Syntax)
        left_group = VGroup()
        for word in sentence_words:
            left_group.add(Text(word, font_size=28))
        left_group.arrange(RIGHT, buff=0.15)
        left_group.move_to(LEFT * 3.5)
        left_title = Text("Head 1: Syntax", font_size=36, color=BLUE)
        left_title.next_to(left_group, UP, buff=1.0)
        # Create Right Group (Semantics)
        right_group = VGroup()
        for word in sentence_words:
            right_group.add(Text(word, font_size=28))
        right_group.arrange(RIGHT, buff=0.15)
        right_group.move_to(RIGHT * 3.5)
        right_title = Text("Head 2: Semantics", font_size=36, color=GREEN)
        right_title.next_to(right_group, UP, buff=1.0)
        # Divider
        divider = Line(UP * 3, DOWN * 3, color=GREY)
        # Animation 1: Setup the scene (2 seconds)
        # Narration: "This diversity is crucial."
        self.play(
            Create(divider),
            Write(left_title),
            Write(right_title),
            run_time=2
        )
        # Animation 2: Write sentences (2 seconds)
        self.play(
            Write(left_group),
            Write(right_group),
            run_time=2
        )
        # Animation 3: Syntax Head (3.5 seconds)
        # Narration: "One head might learn to track syntactic structure, like agreeing verbs with nouns,"
        # Focus: 'dog' (index 1) and 'runs' (index 2)
        l_noun = left_group[1]
        l_verb = left_group[2]
        l_box_noun = SurroundingRectangle(l_noun, color=BLUE, fill_opacity=0.2, stroke_width=0)
        l_box_verb = SurroundingRectangle(l_verb, color=BLUE, fill_opacity=0.4, stroke_width=2)
        l_arrow = CurvedArrow(l_noun.get_top(), l_verb.get_top(), angle=-PI/2, color=BLUE)
        self.play(
            FadeIn(l_box_noun),
            FadeIn(l_box_verb),
            Create(l_arrow),
            run_time=3.5
        )
        # Animation 4: Semantic Head (3.5 seconds)
        # Narration: "...while another head captures semantic relationships, like linking 'it' to the object it refers to."
        # Focus: 'dog' (index 1) and 'it' (index 4)
        r_target = right_group[1] # dog
        r_source = right_group[4] # it
        r_box_source = SurroundingRectangle(r_source, color=GREEN, fill_opacity=0.4, stroke_width=2)
        r_box_target = SurroundingRectangle(r_target, color=GREEN, fill_opacity=0.2, stroke_width=0)
        # Arrow curves upwards from right to left (positive angle)
        r_arrow = CurvedArrow(r_source.get_top(), r_target.get_top(), angle=PI/2, color=GREEN)
        self.play(
            FadeIn(r_box_source),
            FadeIn(r_box_target),
            Create(r_arrow),
            run_time=3.5
        )
        # Animation 5: Hold (1.644 seconds)
        self.wait(1.644)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.644
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
