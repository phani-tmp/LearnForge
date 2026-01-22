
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
        # Scene: SLO 6: Conceptualizing Attention: The Query, Key, and Value Metaphor - Part 6
        # Narrative: "The system creates a final output by taking a weighted sum of these Values..."
        # 1. Setup Texts
        # The target word 'bank' is at the bottom.
        bank_text = Text("bank", font_size=60).move_to(DOWN * 1.5)
        # Context words are arranged in an arc above to represent the sequence feeding in.
        river_text = Text("river", font_size=40).move_to(UP * 2 + LEFT * 4)
        flows_text = Text("flows", font_size=40).move_to(UP * 2.5 + LEFT * 1.5)
        by_text = Text("by", font_size=40).move_to(UP * 2.5 + RIGHT * 1.5)
        the_text = Text("the", font_size=40).move_to(UP * 2 + RIGHT * 4)
        context_group = VGroup(river_text, flows_text, by_text, the_text)
        # 2. Setup Value Orbs (Circles)
        # The 'river' orb is large and bright (High Attention Score/Weight)
        # Swapped TEAL for BLUE
        val_river = Circle(radius=0.7, color=BLUE, fill_opacity=0.9).move_to(river_text.get_center())
        # Other orbs are small and dim (Low Attention Score/Weight)
        # Swapped BLUE_C for BLUE, GREY for WHITE
        val_flows = Circle(radius=0.35, color=BLUE, fill_opacity=0.5).move_to(flows_text.get_center())
        val_by = Circle(radius=0.2, color=WHITE, fill_opacity=0.3).move_to(by_text.get_center())
        val_the = Circle(radius=0.2, color=WHITE, fill_opacity=0.3).move_to(the_text.get_center())
        values_group = VGroup(val_river, val_flows, val_by, val_the)
        # 3. Initial Animation: Show words
        self.play(
            Write(bank_text),
            FadeIn(context_group, shift=DOWN * 0.5),
            run_time=2.0
        )
        # 4. Show Values appearing
        # Narration: "The system creates a final output by taking a weighted sum of these Values."
        self.play(
            FadeIn(values_group, scale=0.5),
            run_time=1.5
        )
        # Highlight the 'river' value to show it has a high matching score
        # Narration: "We absorb more information from the Values with high matching scores..."
        self.play(
            Indicate(val_river, color=YELLOW, scale_factor=1.2),
            run_time=1.5
        )
        # 5. The Weighted Sum / Flow Animation
        # The orbs flow into the word 'bank'
        # Narration: "...blending them into a new, context-aware representation."
        # Fix: Use rate_functions.ease_in_out_expo to avoid NameError
        self.play(
            val_river.animate.move_to(bank_text.get_center()),
            val_flows.animate.move_to(bank_text.get_center()),
            val_by.animate.move_to(bank_text.get_center()),
            val_the.animate.move_to(bank_text.get_center()),
            run_time=3.5,
            rate_func=rate_functions.ease_in_out_expo
        )
        # 6. Merge and Contextualization
        # 'bank' transforms to show it has absorbed the 'river' context (turns BLUE)
        bank_aware = Text("bank", font_size=70, color=BLUE).move_to(bank_text.get_center())
        # Add a subtle glow or flash to indicate the update
        self.play(
            FadeOut(values_group), # Orbs disappear into the text
            Transform(bank_text, bank_aware),
            Flash(bank_text, color=BLUE, line_length=0.8, num_lines=16),
            run_time=1.5
        )
        # 7. Final Result Label
        # Clarify the visual metaphor
        context_label = Text("Context: River Bank", font_size=32, color=BLUE).next_to(bank_text, DOWN)
        self.play(FadeIn(context_label), run_time=1.5)
        # Hold for final narration beat
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.004
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
