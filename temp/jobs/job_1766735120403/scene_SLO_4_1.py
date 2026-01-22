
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
                # Scene 4: Predicting the Future - Multi-Token Prediction - Part 1
        # 1. Setup Objects
        # Create the path of stones (Stepping Stones)
        # We use a slightly downward perspective, so ellipses are good.
        stone_positions = [LEFT * 5 + RIGHT * 1.8 * i + DOWN * 1 for i in range(7)]
        stones = VGroup(*[
            Ellipse(width=1.2, height=0.6, color=GREY, fill_opacity=0.5, fill_color=BLACK)
            for _ in range(7)
        ])
        for i, pos in enumerate(stone_positions):
            stones[i].move_to(pos)
        # Create the Walker (Stylized geometric figure)
        head = Circle(radius=0.3, color=WHITE, fill_opacity=1, fill_color=BLACK)
        body = Line(DOWN * 0.3, DOWN * 1.2, color=WHITE)
        arms = Line(LEFT * 0.4, RIGHT * 0.4, color=WHITE).move_to(DOWN * 0.6)
        legs = VGroup(
            Line(DOWN * 1.2, DOWN * 2 + LEFT * 0.3, color=WHITE),
            Line(DOWN * 1.2, DOWN * 2 + RIGHT * 0.3, color=WHITE)
        )
        walker = VGroup(head, body, arms, legs)
        # Position walker on the first stone (index 0)
        walker.move_to(stone_positions[0] + UP * 1.5)
        # 2. Initial Animation (The Void and the Path)
        self.play(
            FadeIn(stones, lag_ratio=0.1),
            FadeIn(walker),
            run_time=2
        )
        # 3. Standard Prediction (The Flashlight)
        # Walker moves to stone 1
        self.play(
            walker.animate.move_to(stone_positions[1] + UP * 1.5),
            run_time=1.5,
            rate_func=linear
        )
        # Define Flashlight Beam (Narrow)
        # Originates from walker, targets stone 2
        beam_origin = walker.get_center() + RIGHT * 0.2 # Slightly in front
        beam_target = stone_positions[2]
        flashlight_beam = Polygon(
            beam_origin,
            beam_target + UP*0.3 + LEFT*0.3,
            beam_target + UP*0.3 + RIGHT*0.3,
            color=YELLOW,
            fill_opacity=0.3,
            stroke_width=0
        )
        label_standard = Text("Standard Prediction", font_size=36, color=YELLOW).to_edge(UP)
        token_label_single = MathTex(r"t_{next}", color=YELLOW).next_to(stones[2], UP)
        self.wait(0.5)
        # Turn on flashlight
        self.play(
            FadeIn(flashlight_beam),
            Write(label_standard),
            stones[2].animate.set_color(YELLOW),
            FadeIn(token_label_single, shift=UP*0.2),
            run_time=2
        )
        self.wait(2) # Narration: "...predict exactly one next token."
        # 4. Transition
        # Fade out standard elements
        self.play(
            FadeOut(flashlight_beam),
            FadeOut(token_label_single),
            stones[2].animate.set_color(GREY), # Reset color
            FadeOut(label_standard),
            run_time=1
        )
        # Walker moves to stone 2
        self.play(
            walker.animate.move_to(stone_positions[2] + UP * 1.5),
            run_time=1.5,
            rate_func=linear
        )
        # 5. Multi-Token Prediction (The Floodlight)
        # Define Floodlight Beam (Wide)
        # Targets stones 3, 4, 5
        beam_origin_2 = walker.get_center() + RIGHT * 0.2
        floodlight_beam = Polygon(
            beam_origin_2,
            stone_positions[3] + UP*0.3 + LEFT*0.5, # Start of wide beam
            stone_positions[5] + UP*0.3 + RIGHT*0.5, # End of wide beam
            color=TEAL,
            fill_opacity=0.3,
            stroke_width=0
        )
        label_multi = Text("Multi-Token Prediction", font_size=36, color=TEAL).to_edge(UP)
        # Create labels for t+1, t+2, t+3
        token_labels_multi = VGroup()
        for i, offset in enumerate(range(3)):
            idx = 3 + offset
            lbl = MathTex(fr"t_{{+{i+1}}}", color=TEAL).next_to(stones[idx], UP)
            token_labels_multi.add(lbl)
        # Narration sync: "DeepSeek-V3 changes the game..."
        self.play(
            FadeIn(floodlight_beam),
            Write(label_multi),
            stones[3].animate.set_color(TEAL),
            stones[4].animate.set_color(TEAL),
            stones[5].animate.set_color(TEAL),
            Write(token_labels_multi),
            run_time=3,
            rate_func=smooth
        )
        # 6. Conclusion of Scene
        # Highlight the MTP advantage
        highlight_box = SurroundingRectangle(token_labels_multi, color=TEAL, buff=0.2)
        self.play(
            Create(highlight_box),
            run_time=1.5
        )
        # Final wait to fill time to ~21s
        self.wait(6)
        # Cleanup (Optional, but good practice for transitions)
        self.play(
            FadeOut(VGroup(walker, stones, floodlight_beam, label_multi, token_labels_multi, highlight_box)),
            run_time=1
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.284
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
