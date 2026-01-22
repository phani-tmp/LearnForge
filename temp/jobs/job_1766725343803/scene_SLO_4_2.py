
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
                # --- SCENE SETUP ---
        # Colors & Styles
        ROBOT_COLOR = TEAL
        BEAM_COLOR = YELLOW
        FOG_COLOR = GREY
        TOKEN_COLOR = BLUE
        # 1. THE ROBOT & FOG (0s - 6s)
        # "DeepSeek-V3 introduces a training objective called Multi-Token Prediction..."
        # Create Robot (Geometric representation: Triangle)
        robot = Triangle(fill_opacity=1, color=ROBOT_COLOR).rotate(-90*DEGREES).scale(0.5)
        robot.move_to(LEFT * 4)
        # Create Fog (Cluster of semi-transparent circles)
        fog_circles = VGroup()
        for i in range(15):
            r = np.random.uniform(0.5, 1.5)
            pos = np.array([
                np.random.uniform(-2, 6), # X range (blocking the view)
                np.random.uniform(-3, 3), # Y range
                0
            ])
            circle = Circle(radius=r, color=FOG_COLOR, fill_opacity=0.6, stroke_width=0)
            circle.move_to(pos)
            fog_circles.add(circle)
        self.play(FadeIn(robot), FadeIn(fog_circles), run_time=2)
        self.wait(1)
        # 2. CLEARING THE FOG & BEAM (6s - 13s)
        # "Imagine clearing that fog so the driver can see three or four markers down the road at once."
        # Animate Fog clearing (fade out and scale up slightly to dissipate)
        self.play(
            fog_circles.animate.set_opacity(0.1).scale(1.1),
            run_time=3,
            rate_func=smooth
        )
        # Create Flashlight Beam
        beam_length = 6
        beam_angle = 30 * DEGREES
        # Using a sector for the light beam
        beam = AnnularSector(
            inner_radius=0, 
            outer_radius=beam_length, 
            angle=beam_angle, 
            start_angle=-beam_angle/2, 
            color=BEAM_COLOR, 
            fill_opacity=0.3,
            stroke_width=0
        )
        beam.next_to(robot, RIGHT, buff=0)
        self.play(FadeIn(beam), run_time=1.5)
        # Create Footprints/Tokens (T+1, T+2, T+3)
        # Visualized as labeled ellipses on the "road"
        tokens = VGroup()
        labels = VGroup()
        for i in range(3):
            # Footprint shape
            footprint = Ellipse(width=0.8, height=0.5, color=TOKEN_COLOR, fill_opacity=0.5)
            # Position sequentially along the beam
            x_pos = -1 + (i * 2.5)
            footprint.move_to(RIGHT * x_pos + DOWN * 0.5)
            # Label
            label = MathTex(f"T_{{+{i+1}}}").scale(0.8).next_to(footprint, UP)
            tokens.add(footprint)
            labels.add(label)
        # Animate footprints appearing sequentially
        for i in range(3):
            self.play(
                FadeIn(tokens[i], shift=UP*0.2), 
                Write(labels[i]), 
                run_time=0.8
            )
        self.wait(1)
        # 3. SPLIT SCREEN TRANSITION (13s - 20s)
        # "Instead of just guessing the next word... trained to predict multiple future words..."
        # Group the current "MTP" scene elements
        mtp_scene_group = VGroup(robot, beam, tokens, labels, fog_circles)
        # Shrink and move the MTP scene to the RIGHT side
        mtp_scale = 0.6
        self.play(
            mtp_scene_group.animate.scale(mtp_scale).to_edge(RIGHT, buff=1),
            run_time=2,
            rate_func=smooth
        )
        # Create Divider Line
        divider = Line(UP*3.5, DOWN*3.5).set_color(GREY)
        self.play(Create(divider), run_time=1)
        # Create LEFT side (Single Prediction)
        # A simpler version: Robot -> Single Arrow -> T+1
        single_robot = Triangle(fill_opacity=1, color=ROBOT_COLOR).rotate(-90*DEGREES).scale(0.5 * mtp_scale)
        single_robot.move_to(LEFT * 4)
        single_arrow = Arrow(start=single_robot.get_right(), end=single_robot.get_right() + RIGHT*1.5, color=WHITE)
        single_token = Ellipse(width=0.8*mtp_scale, height=0.5*mtp_scale, color=GREY, fill_opacity=0.5).next_to(single_arrow, RIGHT)
        single_label = MathTex(r"T_{+1}").scale(0.8*mtp_scale).next_to(single_token, UP)
        left_group = VGroup(single_robot, single_arrow, single_token, single_label)
        self.play(FadeIn(left_group), run_time=1.5)
        # Titles
        title_single = Text("Single Prediction", font_size=24).next_to(divider, LEFT, buff=1).to_edge(UP)
        title_mtp = Text("Multi-Token Prediction", font_size=24, color=YELLOW).next_to(divider, RIGHT, buff=1).to_edge(UP)
        self.play(Write(title_single), Write(title_mtp), run_time=1.5)
        # 4. PLANNING AHEAD EMPHASIS (20s - 27.7s)
        # "By forcing the model to anticipate a sequence... it learns a much richer understanding."
        # Visualizing the "Arrows" logic for MTP on the right side
        # Draw curved arrows from the robot on the right to the 3 tokens to emphasize parallel prediction
        mtp_robot_center = robot.get_right() # Note: robot was moved, this gets current pos
        mtp_arrows = VGroup()
        for i in range(3):
            target = tokens[i].get_left()
            # Create curved arrow
            arrow = Arrow(
                start=mtp_robot_center, 
                end=target, 
                path_arc=-0.2 * (i-1), # Curve slightly
                color=YELLOW, 
                stroke_width=2,
                buff=0.1
            )
            mtp_arrows.add(arrow)
        self.play(Create(mtp_arrows), run_time=2, rate_func=smooth)
        # Text Overlay
        plan_text = Text("Planning Ahead", font_size=48, color=WHITE).set_stroke(width=1, color=BLACK)
        plan_text.move_to(DOWN * 2.5)
        # Highlight MTP side
        box = SurroundingRectangle(mtp_scene_group, color=YELLOW, buff=0.2)
        self.play(
            Write(plan_text),
            Create(box),
            Indicate(tokens, color=YELLOW),
            run_time=2.5
        )
        # Final hold
        self.wait(3.2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 27.716
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
