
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
                # 1. Camera Setup
        # Isometric-style view
        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES)
        # 2. Define Styles and Dimensions
        box_width = 3.0
        box_depth = 2.0
        box_height = 0.8
        gap = 0.5
        # 3. Create Main Model (Base Layer)
        # Using Cube and scaling it to act as a block
        main_model = Cube(side_length=1.0)
        main_model.scale([box_width, box_height, box_depth])
        main_model.set_fill(BLUE, opacity=0.8)
        main_model.set_stroke(BLUE_E, width=2)
        main_model.move_to(ORIGIN + DOWN * 2)
        # Label for Main Model
        # Rotate text to face the camera in 3D space
        main_label = MathTex(r"\text{Main Model}")
        main_label.scale(0.8)
        main_label.rotate(PI/2, axis=RIGHT) # Stand up
        main_label.rotate(-45 * DEGREES, axis=UP) # Face camera
        main_label.move_to(main_model.get_center() + OUT * (box_depth/2 + 0.1))
        # 4. Create MTP Module 1
        mtp1 = Cube(side_length=1.0)
        mtp1.scale([box_width, box_height, box_depth])
        mtp1.set_fill(TEAL, opacity=0.8)
        mtp1.set_stroke(TEAL_E, width=2)
        mtp1.move_to(main_model.get_top() + UP * gap + UP * (box_height/2))
        mtp1_label = MathTex(r"\text{MTP Mod 1}")
        mtp1_label.scale(0.8)
        mtp1_label.rotate(PI/2, axis=RIGHT)
        mtp1_label.rotate(-45 * DEGREES, axis=UP)
        mtp1_label.move_to(mtp1.get_center() + OUT * (box_depth/2 + 0.1))
        # 5. Create MTP Module 2
        mtp2 = Cube(side_length=1.0)
        mtp2.scale([box_width, box_height, box_depth])
        mtp2.set_fill(GREEN, opacity=0.8)
        mtp2.set_stroke(GREEN_E, width=2)
        mtp2.move_to(mtp1.get_top() + UP * gap + UP * (box_height/2))
        mtp2_label = MathTex(r"\text{MTP Mod 2}")
        mtp2_label.scale(0.8)
        mtp2_label.rotate(PI/2, axis=RIGHT)
        mtp2_label.rotate(-45 * DEGREES, axis=UP)
        mtp2_label.move_to(mtp2.get_center() + OUT * (box_depth/2 + 0.1))
        # 6. Arrows and Targets
        # Helper to create 3D friendly arrows
        def create_flow_arrow(start, end, color=WHITE):
            return Arrow(start, end, buff=0.1, color=color, stroke_width=4).set_shade_in_3d(True)
        # Vertical Flow Arrows (Internal)
        arrow_up_1 = create_flow_arrow(main_model.get_top(), mtp1.get_bottom())
        arrow_up_2 = create_flow_arrow(mtp1.get_top(), mtp2.get_bottom())
        # Output Targets (MathTex)
        # Positioned to the right of each block
        target_pos_x = 3.5
        t1_label = MathTex(r"x_{t+1}")
        t1_label.rotate(PI/2, axis=RIGHT).rotate(-45 * DEGREES, axis=UP)
        t1_label.move_to(main_model.get_right() + RIGHT * 2)
        t2_label = MathTex(r"x_{t+2}")
        t2_label.rotate(PI/2, axis=RIGHT).rotate(-45 * DEGREES, axis=UP)
        t2_label.move_to(mtp1.get_right() + RIGHT * 2)
        t3_label = MathTex(r"x_{t+3}")
        t3_label.rotate(PI/2, axis=RIGHT).rotate(-45 * DEGREES, axis=UP)
        t3_label.move_to(mtp2.get_right() + RIGHT * 2)
        # Output Arrows
        arrow_out_1 = create_flow_arrow(main_model.get_right(), t1_label.get_left(), color=YELLOW)
        arrow_out_2 = create_flow_arrow(mtp1.get_right(), t2_label.get_left(), color=YELLOW)
        arrow_out_3 = create_flow_arrow(mtp2.get_right(), t3_label.get_left(), color=YELLOW)
        # 7. Animation Sequence (Timed for ~25.8s)
        # Init (0s)
        self.wait(0.5)
        # Show Main Model (Base) - "We start with the Main Model..."
        self.play(
            FadeIn(main_model),
            Write(main_label),
            run_time=2,
            rate_func=smooth
        )
        # Main Model Output - "...standard prediction."
        self.play(
            GrowArrow(arrow_out_1),
            Write(t1_label),
            run_time=2,
            rate_func=linear
        )
        self.wait(1)
        # Stack MTP 1 - "But stacked on top are sequential MTP Modules..."
        self.play(
            GrowArrow(arrow_up_1),
            FadeIn(mtp1, shift=DOWN),
            Write(mtp1_label),
            run_time=3,
            rate_func=smooth
        )
        # MTP 1 Output - "Module 1 is responsible for predicting the second future token..."
        self.play(
            GrowArrow(arrow_out_2),
            Write(t2_label),
            run_time=2,
            rate_func=linear
        )
        self.wait(1)
        # Stack MTP 2 - "Module 2 predicts the third..."
        self.play(
            GrowArrow(arrow_up_2),
            FadeIn(mtp2, shift=DOWN),
            Write(mtp2_label),
            run_time=3,
            rate_func=smooth
        )
        # MTP 2 Output - "...and so on. They form a chain."
        self.play(
            GrowArrow(arrow_out_3),
            Write(t3_label),
            run_time=2,
            rate_func=linear
        )
        # Highlight the chain
        self.play(
            Indicate(VGroup(t1_label, t2_label, t3_label), color=YELLOW),
            run_time=2
        )
        # Final hold to reach ~25.8s
        self.wait(7)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 25.844
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
