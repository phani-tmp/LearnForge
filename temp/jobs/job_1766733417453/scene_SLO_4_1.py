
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
                # Scene 4: A New Way to Learn: Multi-Token Prediction (MTP) - Part 1
        # Duration: ~19 seconds
        # 1. Setup Title and Equation
        title = Text("Standard Training: Next-Token Prediction", font_size=36).to_edge(UP)
        equation = MathTex(r"P(w_{t+1} | w_{1:t})", font_size=48, color=BLUE)
        equation.next_to(title, DOWN, buff=0.5)
        # 2. Create the Path (Stepping Stones)
        # A sine wave path to represent the complexity/curvature of language
        x_values = np.linspace(-6, 6, 12)
        path_points = [np.array([x, 1.5 * np.sin(0.8 * x) - 1, 0]) for x in x_values]
        stones = VGroup()
        for p in path_points:
            stone = Circle(radius=0.15, color=GREY, fill_opacity=0.5, stroke_width=2)
            stone.move_to(p)
            stones.add(stone)
        # Hide future stones initially, only show the first one
        stones.set_opacity(0.2)
        stones[0].set_opacity(1).set_color(WHITE)
        # 3. Create the Robot (The "Hiker")
        # Geometric style: Square body, Circle head, "Blinders" represented by a narrow view cone
        body = Square(side_length=0.6, color=TEAL, fill_opacity=0.8)
        head = Circle(radius=0.3, color=TEAL_E, fill_opacity=1).next_to(body, UP, buff=0)
        eye_mask = Rectangle(width=0.4, height=0.2, color=BLACK, fill_opacity=0.8).move_to(head.get_center() + UP*0.1) # Blinders
        robot = VGroup(body, head, eye_mask)
        robot.move_to(path_points[0])
        # The "Flashlight/Vision" (The short-sightedness)
        vision_cone = Sector(outer_radius=1.5, angle=PI/4, start_angle=-PI/8, color=YELLOW, fill_opacity=0.3)
        vision_cone.rotate(0) # Initially facing right
        vision_cone.move_to(robot.get_center())
        robot_group = VGroup(vision_cone, robot) # Group them to move together
        # 4. Animation Sequence
        # Intro (3s)
        self.play(Write(title), run_time=1)
        self.play(FadeIn(equation), run_time=1)
        self.play(
            Create(stones[0]),
            FadeIn(stones[1:]), # Show others very faintly
            FadeIn(robot_group),
            run_time=1
        )
        # Walking Loop (12s total logic)
        # The robot moves step by step. It only "lights up" the next stone when it's close.
        for i in range(len(path_points) - 1):
            current_pos = path_points[i]
            next_pos = path_points[i+1]
            # Calculate angle to next point
            direction = next_pos - current_pos
            angle = np.arctan2(direction[1], direction[0])
            # 1. Reveal the single next step (The "Next Token")
            self.play(
                stones[i+1].animate.set_opacity(1).set_color(YELLOW),
                run_time=0.4,
                rate_func=linear
            )
            # 2. Move Robot to next stone
            # Logic: Move, then rotate (showing it didn't anticipate the curve)
            # Check if this is a "curved" part (indices 3, 4, 7, 8 are usually steep in this sine)
            is_steep_turn = abs(angle - np.arctan2((path_points[i][1] - path_points[i-1][1]), (path_points[i][0] - path_points[i-1][0]))) > 0.3 if i > 0 else False
            if is_steep_turn:
                # The "Wobble": Move while facing old direction, then snap rotate
                self.play(
                    robot_group.animate.move_to(next_pos),
                    run_time=0.8,
                    rate_func=linear
                )
                # Visual cue for "Oops, curve!"
                wobble_indicator = Text("!", color=RED, font_size=36).next_to(robot, UP)
                self.play(
                    Rotate(robot_group, angle - robot_group.get_angle(), about_point=robot.get_center()),
                    FadeIn(wobble_indicator, run_time=0.2),
                    run_time=0.4,
                    rate_func=smooth
                )
                self.play(FadeOut(wobble_indicator), run_time=0.2)
            else:
                # Smooth movement for straight parts
                self.play(
                    robot_group.animate.move_to(next_pos).rotate(angle - robot_group.get_angle(), about_point=robot.get_center()),
                    run_time=1.0,
                    rate_func=linear
                )
            # Fade out the passed stone to emphasize "forgetting/short context" focus
            self.play(
                stones[i].animate.set_color(GREY).set_opacity(0.3),
                run_time=0.2
            )
            # Timing control to fit 19s
            if i == 6: # Pause briefly in middle
                self.wait(0.5)
        # Conclusion Text (Remaining ~3s)
        short_sighted_text = Text("Short-sighted Context", color=RED, font_size=32)
        short_sighted_text.next_to(robot_group, UP)
        self.play(
            Write(short_sighted_text),
            stones.animate.set_opacity(0.1), # Fade path to highlight the problem
            run_time=2
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.196
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
