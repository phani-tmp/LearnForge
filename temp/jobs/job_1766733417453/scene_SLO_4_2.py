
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
                # --- 1. SETUP ASSETS ---
        # Create the Path (Stepping Stones)
        # Representing the sequence of tokens
        stones = VGroup(*[Circle(radius=0.3, color=GREY, fill_opacity=0.2) for _ in range(7)])
        stones.arrange(RIGHT, buff=1.2)
        stones.shift(DOWN * 1.5)
        # Labels for the stones (t, t+1, etc.)
        stone_labels = VGroup()
        for i, stone in enumerate(stones):
            label = MathTex(f"t_{{{i}}}", font_size=24, color=GREY_B).next_to(stone, DOWN)
            stone_labels.add(label)
        # Create the Robot (Geometric Style)
        robot_body = Square(side_length=0.6, color=BLUE, fill_opacity=1)
        robot_head = Rectangle(height=0.4, width=0.5, color=TEAL, fill_opacity=1).next_to(robot_body, UP, buff=0)
        robot_eye = Circle(radius=0.08, color=WHITE, fill_opacity=1).move_to(robot_head.get_center())
        robot = VGroup(robot_body, robot_head, robot_eye)
        # Position Robot at index 1 (Current state)
        start_index = 1
        robot.move_to(stones[start_index].get_center() + UP * 0.5)
        # Blinders (Rectangles on side of head) - To be removed
        blinder_l = Rectangle(height=0.4, width=0.1, color=BLACK, fill_opacity=0.8).next_to(robot_head, LEFT, buff=0)
        blinder_r = Rectangle(height=0.4, width=0.1, color=BLACK, fill_opacity=0.8).next_to(robot_head, RIGHT, buff=0)
        blinders = VGroup(blinder_l, blinder_r)
        full_robot_group = VGroup(robot, blinders)
        # Title
        title = Text("Multi-Token Prediction (MTP)", font_size=36, color=GOLD).to_edge(UP)
        subtitle = Text("DeepSeek-V3 Architecture", font_size=24, color=GREY).next_to(title, DOWN)
        # --- 2. ANIMATION SEQUENCE ---
        # Initial State: Robot on path with blinders
        self.add(stones, stone_labels, full_robot_group)
        self.wait(1)
        # Narration: "DeepSeek-V3 changes this... blinders removed."
        self.play(
            Write(title),
            FadeIn(subtitle),
            FadeOut(blinders),
            run_time=2
        )
        # Narration: "Instead of just guessing the next word..."
        # Highlight current position
        current_indicator = SurroundingRectangle(stones[start_index], color=BLUE, buff=0.1)
        self.play(Create(current_indicator), run_time=1)
        # Narration: "...trained to predict the next word, and the one after that..."
        # Create Ghost/Prediction overlay
        # We visualize this as "Ghost" stones appearing above the real path
        prediction_offsets = [1, 2, 3] # Predicting t+1, t+2, t+3
        ghost_stones = VGroup()
        prediction_arrows = VGroup()
        prediction_labels = VGroup()
        for i in prediction_offsets:
            target_stone = stones[start_index + i]
            # Ghost stone (The prediction)
            ghost = Circle(radius=0.3, color=YELLOW, fill_opacity=0.3)
            ghost.move_to(target_stone.get_center() + UP * 1.5) # Floating above
            ghost_stones.add(ghost)
            # Connection from Robot Brain to Prediction
            arrow = Arrow(
                start=robot_head.get_top(),
                end=ghost.get_bottom(),
                buff=0.1,
                color=YELLOW_D,
                stroke_width=2,
                max_tip_length_to_length_ratio=0.15
            )
            prediction_arrows.add(arrow)
            # Math label for prediction
            p_label = MathTex(f"w_{{t+{i}}}", color=YELLOW).next_to(ghost, UP)
            prediction_labels.add(p_label)
        # Animate the "Multi-Token" thought process appearing simultaneously
        self.play(
            FadeIn(ghost_stones, shift=UP * 0.5),
            GrowArrow(prediction_arrows[0]),
            GrowArrow(prediction_arrows[1]),
            GrowArrow(prediction_arrows[2]),
            Write(prediction_labels),
            run_time=3,
            rate_func=smooth
        )
        # Narration: "...forces the model to look further down the trail."
        # Visual: A connecting line/glow on the real path corresponding to predictions
        future_path_segment = Line(
            stones[start_index].get_center(),
            stones[start_index + 3].get_center(),
            color=GOLD,
            stroke_width=6,
            stroke_opacity=0.5
        ).set_z_index(-1)
        self.play(
            Create(future_path_segment),
            robot.animate.scale(1.1).set_color(GOLD_A), # Robot "emboldened" by plan
            run_time=2
        )
        self.play(robot.animate.scale(1/1.1).set_color(BLUE), run_time=0.5)
        # Visual: Show the "Check" against reality
        # Dashed lines from Ghost down to Real Stone
        checks = VGroup()
        for i, ghost in enumerate(ghost_stones):
            target_real = stones[start_index + prediction_offsets[i]]
            dashed = DashedLine(ghost.get_bottom(), target_real.get_top(), color=GREY_A)
            checks.add(dashed)
        self.play(Create(checks), run_time=2)
        # Robot takes the step (confident move)
        # It moves to t+1, and the prediction apparatus shifts or fades
        next_pos = stones[start_index + 1].get_center() + UP * 0.5
        self.play(
            robot.animate.move_to(next_pos),
            FadeOut(prediction_arrows), # The active thought process fades as action is taken
            FadeOut(checks),
            FadeOut(current_indicator),
            ghost_stones.animate.shift(LEFT * 1.2 + DOWN * 0.2).set_opacity(0.1), # Ghosts drift back
            prediction_labels.animate.shift(LEFT * 1.2 + DOWN * 0.2).set_opacity(0.1),
            run_time=2,
            rate_func=linear
        )
        # Final hold for narration padding
        self.wait(3.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.972
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
