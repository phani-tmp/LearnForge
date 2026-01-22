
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # ---------------------------------------------------------
        # SETUP: VISUAL ELEMENTS
        # ---------------------------------------------------------
        # 1. Voting Tickets (Weak Learners)
        # Creating a cloud of small tickets. 
        # Red = Sepsis (Risk), Blue = Healthy. Majority Red.
        tickets = VGroup()
        colors = [RED] * 15 + [BLUE] * 5
        random.seed(42) # Consistent randomness
        random.shuffle(colors)
        for i in range(20):
            # Create a ticket shape (small rectangle)
            t = Rectangle(width=0.3, height=0.5, fill_opacity=0.9, color=colors[i], stroke_width=1)
            # Position scattered at the top
            x_pos = (i % 7 - 3) * 1.2 + random.uniform(-0.3, 0.3)
            y_pos = 2.5 + random.uniform(-0.5, 0.5)
            t.move_to([x_pos, y_pos, 0])
            tickets.add(t)
        # 2. The Funnel / Processor
        # Visual lines guiding the tickets down
        funnel_lines = VGroup(
            Line(start=[-4, 3, 0], end=[-1, -0.5, 0], color=GREY_B, stroke_width=4),
            Line(start=[4, 3, 0], end=[1, -0.5, 0], color=GREY_B, stroke_width=4)
        )
        # The central processor box
        processor_box = Rectangle(width=3, height=2, color=WHITE, fill_color=BLACK, fill_opacity=1)
        processor_box.move_to([0, -1.5, 0])
        processor_text = Text("Aggregator", font_size=24, color=WHITE).move_to(processor_box)
        processor_group = VGroup(processor_box, processor_text)
        # 3. The Counter (No LaTeX, using Text updater)
        counter_label = Text("Votes:", font_size=30).next_to(processor_box, UP).shift(LEFT * 0.5)
        counter_value = Text("0", font_size=30).next_to(counter_label, RIGHT)
        counter_group = VGroup(counter_label, counter_value)
        # 4. Final Output: Shield Icon
        # Geometric shield shape
        shield_points = [
            [-1.5, 1.5, 0],  # Top Left
            [1.5, 1.5, 0],   # Top Right
            [1.5, 0, 0],     # Side Right
            [0, -1.5, 0],    # Bottom Tip
            [-1.5, 0, 0]     # Side Left
        ]
        shield_body = Polygon(*shield_points, color=BLUE, fill_opacity=0.2, stroke_width=6)
        # Shield Text
        s_title = Text("Final Prediction", font_size=24, color=WHITE).move_to([0, 1, 0])
        s_result = Text("SEPSIS RISK", font_size=36, color=RED, weight=BOLD).next_to(s_title, DOWN, buff=0.2)
        s_acc = Text("Accuracy: 95%", font_size=20, color=GREEN).next_to(s_result, DOWN, buff=0.3)
        final_shield = VGroup(shield_body, s_title, s_result, s_acc).move_to(ORIGIN)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total ~12.38s)
        # ---------------------------------------------------------
        # INIT: Show scattered tickets and the machine structure
        self.play(
            FadeIn(tickets, shift=DOWN),
            Create(funnel_lines),
            FadeIn(processor_group),
            FadeIn(counter_group),
            run_time=1.5
        )
        self.wait(0.5)
        # ACTION: Funneling tickets into the processor
        # We animate the tickets moving to the center of the processor and fading out
        # While simultaneously updating the counter
        # Setup a ValueTracker for the counter
        vote_tracker = ValueTracker(0)
        # Updater to change the text based on tracker
        def update_count(mob):
            val = int(vote_tracker.get_value())
            mob.become(Text(str(val), font_size=30).move_to(mob.get_center()))
        counter_value.add_updater(update_count)
        # Animate tickets falling in
        animations = []
        # 1. Move tickets
        animations.append(
            tickets.animate(run_time=3, rate_func=linear).arrange(RIGHT, buff=0.1).move_to(processor_box.get_center()).scale(0.1).set_opacity(0)
        )
        # 2. Increment counter
        animations.append(
            vote_tracker.animate(run_time=3, rate_func=linear).set_value(20)
        )
        self.play(*animations)
        # Clean up updater
        counter_value.remove_updater(update_count)
        self.wait(0.5)
        # TRANSFORMATION: Processor becomes the Shield
        # "The majority class wins..."
        # Group everything that needs to disappear/transform
        pre_transform_group = VGroup(processor_group, counter_group, funnel_lines, tickets)
        self.play(
            ReplacementTransform(pre_transform_group, final_shield),
            run_time=1.5
        )
        # EMPHASIS: Show robustness
        # Pulse the shield to indicate strength
        self.play(
            final_shield.animate.scale(1.1),
            run_time=0.5
        )
        self.play(
            final_shield.animate.scale(1/1.1),
            run_time=0.5
        )
        # HOLD: Final narration sync
        # "...turning many weak, individual predictions into one highly accurate..."
        self.wait(4.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.38
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
