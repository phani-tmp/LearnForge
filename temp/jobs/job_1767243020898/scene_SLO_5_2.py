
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
                # Create the geometry for the test tube
        radius = 0.8
        tube_height = 3.0
        tube_center = DOWN * 0.5
        # 1. Test Tube Structure
        left_wall = Line(LEFT * radius + UP * 2, LEFT * radius + DOWN * 2)
        right_wall = Line(RIGHT * radius + UP * 2, RIGHT * radius + DOWN * 2)
        bottom_arc = Arc(radius=radius, start_angle=PI, angle=-PI).move_to(DOWN * 2)
        test_tube = VGroup(left_wall, right_wall, bottom_arc).set_color(WHITE).set_stroke(width=4)
        # 2. Lemon Juice (Liquid)
        # Creating a filled shape that matches the bottom of the tube
        liquid_top = DOWN * 0.5
        liquid = VGroup(
            Line(LEFT * radius + liquid_top, LEFT * radius + DOWN * 2),
            Line(RIGHT * radius + liquid_top, RIGHT * radius + DOWN * 2),
            bottom_arc.copy(),
            Line(RIGHT * radius + liquid_top, LEFT * radius + liquid_top)
        )
        liquid.set_stroke(width=0)
        liquid.set_fill(YELLOW, opacity=0.6)
        # 3. Zinc Metal Piece
        zinc_piece = VGroup(
            Circle(radius=0.15).set_fill(GREY, 1).shift(LEFT*0.05),
            Square(side_length=0.25).set_fill(GREY_C, 1).shift(RIGHT*0.05 + DOWN*0.05),
            Triangle().scale(0.15).set_fill(GREY_B, 1).shift(UP*0.1)
        ).set_stroke(width=0)
        zinc_piece.move_to(UP * 3) # Start above the tube
        # 4. Bubbles Setup
        # We create a VGroup of bubbles that will rise
        bubbles = VGroup()
        for i in range(12):
            b = Circle(radius=0.04 + (i%3)*0.01, color=WHITE, fill_opacity=0.4)
            # Randomize start positions slightly around the bottom where zinc will land
            x_offset = (i % 3 - 1) * 0.2
            y_offset = (i % 4) * -0.1
            b.move_to(DOWN * 2 + RIGHT * x_offset + UP * y_offset)
            bubbles.add(b)
        # 5. Label
        label_text = MathTex(r"\text{Gas Bubbles } (H_2 \uparrow)").scale(0.8)
        label_text.next_to(test_tube, RIGHT, buff=1).shift(UP * 0.5)
        arrow = Arrow(start=label_text.get_left(), end=liquid.get_center() + UP*0.5, color=WHITE)
        # ANIMATION SEQUENCE (Total ~10.5s)
        # Step 1: Show Test Tube and Liquid (2s)
        self.play(
            Create(test_tube),
            FadeIn(liquid),
            run_time=2,
            rate_func=smooth
        )
        # Step 2: Drop Zinc Metal (1.5s)
        # Target position is at the bottom of the tube
        target_pos = DOWN * 2.2
        self.play(
            MoveAlongPath(zinc_piece, Line(UP*3, target_pos)),
            run_time=1.5,
            rate_func=linear
        )
        # Step 3: Bubbles Rising (4s)
        # We animate bubbles moving from zinc position upwards
        animations = []
        for i, bubble in enumerate(bubbles):
            # Set initial position to the zinc
            bubble.move_to(zinc_piece.get_center() + UP * 0.2 + RIGHT * ((i%3 - 1)*0.1))
            # Create animation: FadeIn -> MoveUp -> FadeOut
            # We use LaggedStart logic manually by adjusting run_time and delay is not directly possible in a simple list
            # So we group them into a Successsion or LaggedStart
            anim = Succession(
                FadeIn(bubble, run_time=0.2),
                ApplyMethod(bubble.shift, UP * 1.5, run_time=1.5, rate_func=linear),
                FadeOut(bubble, run_time=0.3)
            )
            animations.append(anim)
        # Play bubble animations with a lag
        self.play(
            LaggedStart(*animations, lag_ratio=0.2),
            run_time=4.0
        )
        # Step 4: Label and Explanation (2s)
        self.play(
            Write(label_text),
            GrowArrow(arrow),
            run_time=1.5
        )
        # Step 5: Hold/Fade (1s)
        self.wait(1.484)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.484
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
