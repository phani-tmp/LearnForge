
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
        # Create the split screen separator
        separator = Line(UP * 4, DOWN * 4, color=GREY)
        # --- LEFT SIDE: AI Model Accuracy ---
        # Title for the model
        model_name = Text("DiabCompSepsAI", font_size=36, color=BLUE)
        model_name.move_to(LEFT * 3.5 + UP * 2)
        # Visual representation of the model (Network Box)
        model_box = RoundedRectangle(corner_radius=0.2, height=2, width=3, color=BLUE_E, fill_opacity=0.2)
        model_box.next_to(model_name, DOWN, buff=0.5)
        # Nodes inside the box to simulate a network
        nodes = VGroup(*[
            Circle(radius=0.1, color=BLUE, fill_opacity=1).move_to(model_box.get_center() + np.array([x, y, 0]))
            for x in [-1, 0, 1] for y in [-0.5, 0.5]
        ])
        connections = VGroup(*[
            Line(nodes[i].get_center(), nodes[j].get_center(), stroke_width=1, color=BLUE_A)
            for i in range(len(nodes)) for j in range(len(nodes)) if i != j
        ])
        ai_visual = VGroup(model_box, connections, nodes)
        # Accuracy Bar
        acc_label = Text("Predictive Accuracy", font_size=24).next_to(ai_visual, DOWN, buff=0.5)
        bar_outline = Rectangle(width=4, height=0.4, color=WHITE).next_to(acc_label, DOWN, buff=0.2)
        bar_fill = Rectangle(width=0.1, height=0.4, color=GREEN, fill_opacity=1).align_to(bar_outline, LEFT)
        # Target width for 95%
        target_bar = Rectangle(width=3.8, height=0.4, color=GREEN, fill_opacity=1).align_to(bar_outline, LEFT)
        percent_text = Text("95%", font_size=24, color=GREEN).next_to(bar_outline, RIGHT)
        # Group Left Side
        left_group = VGroup(model_name, ai_visual, acc_label, bar_outline, bar_fill, percent_text)
        # --- RIGHT SIDE: Investigation ---
        # Main Text
        design_text = Text("Study Design", font_size=36, color=WHITE)
        design_text.move_to(RIGHT * 3.5)
        # Magnifying Glass Construction
        glass_rim = Circle(radius=0.8, color=WHITE, stroke_width=4)
        glass_lens = Circle(radius=0.8, color=BLUE_A, fill_opacity=0.2)
        handle = Line(
            glass_rim.get_center() + DR * 0.6, 
            glass_rim.get_center() + DR * 1.8, 
            stroke_width=12, 
            color=GREY_B
        )
        magnifier = VGroup(handle, glass_lens, glass_rim)
        magnifier.move_to(RIGHT * 3.5 + UP * 2) # Start position above
        # Limitation Labels (Hidden initially)
        limitation_1 = Text("Retrospective", font_size=28, color=YELLOW)
        limitation_2 = Text("Geographic", font_size=28, color=YELLOW)
        # Arrange limitations
        limitation_1.next_to(design_text, DOWN, buff=1.0)
        limitation_2.next_to(limitation_1, DOWN, buff=0.3)
        # Arrows pointing from text to limitations
        arrow_1 = Arrow(design_text.get_bottom(), limitation_1.get_top(), color=YELLOW, buff=0.1)
        arrow_2 = Arrow(design_text.get_bottom(), limitation_2.get_top(), color=YELLOW, buff=0.1)
        # --- ANIMATION SEQUENCE (Total ~11s) ---
        # 1. Setup Split Screen (1s)
        self.play(Create(separator), run_time=1)
        # 2. Show AI Accuracy (Left Side) (3s)
        self.play(
            Write(model_name),
            FadeIn(ai_visual),
            run_time=1
        )
        self.play(
            Write(acc_label),
            Create(bar_outline),
            run_time=0.5
        )
        self.play(
            Transform(bar_fill, target_bar),
            FadeIn(percent_text),
            run_time=1.5
        )
        # 3. Introduce Study Design (Right Side) (2s)
        self.play(Write(design_text), run_time=1)
        self.play(FadeIn(magnifier), run_time=1)
        # 4. Examination (Magnifier moves, text reveals) (3s)
        # Move magnifier down over the text
        self.play(
            magnifier.animate.move_to(design_text.get_center() + UL * 0.5),
            run_time=1.5
        )
        # Reveal limitations
        self.play(
            GrowArrow(arrow_1),
            Write(limitation_1),
            run_time=0.75
        )
        self.play(
            GrowArrow(arrow_2), # Reusing start point, just visual flow
            Write(limitation_2),
            run_time=0.75
        )
        # 5. Hold/Emphasis (2s)
        # Pulse the limitations to emphasize "Boundaries"
        self.play(
            limitation_1.animate.scale(1.1).set_color(RED),
            limitation_2.animate.scale(1.1).set_color(RED),
            run_time=1
        )
        self.play(
            limitation_1.animate.scale(1/1.1),
            limitation_2.animate.scale(1/1.1),
            run_time=1
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.084
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
