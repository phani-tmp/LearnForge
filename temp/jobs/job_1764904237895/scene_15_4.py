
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
        # --- SETUP & ASSETS ---
        # 1. The Digital Scale
        scale_base = RoundedRectangle(corner_radius=0.2, width=4, height=1, color=GREY, fill_opacity=0.5).shift(DOWN * 2)
        scale_platform = Line(start=LEFT*2, end=RIGHT*2, stroke_width=10, color=WHITE).next_to(scale_base, UP, buff=0.2)
        scale_stem = Line(scale_base.get_top(), scale_platform.get_center(), stroke_width=15, color=GREY_E)
        digital_scale_group = VGroup(scale_base, scale_stem, scale_platform)
        # 2. The Display Screen (connected to scale)
        screen_frame = RoundedRectangle(corner_radius=0.1, width=3, height=1.5, color=BLUE_E, fill_opacity=0.8).shift(UP * 2)
        screen_label = Text("Risk Weighting", font_size=20, color=WHITE).next_to(screen_frame.get_top(), DOWN, buff=0.15)
        # Initial readout
        readout_val = Text("1.00", font_size=48, color=GREEN).move_to(screen_frame.get_center() + DOWN * 0.1)
        screen_group = VGroup(screen_frame, screen_label, readout_val)
        # Wire connecting scale to screen
        wire = Line(scale_base.get_top(), screen_frame.get_bottom(), color=GREY_B, stroke_width=2).set_z_index(-1)
        # 3. The Icons (Geometric primitives)
        # Scalpel (General Surgery)
        scalpel_handle = Rectangle(width=0.2, height=1.2, color=GREY, fill_opacity=1)
        scalpel_blade = Triangle(color=GREY_A, fill_opacity=1).scale(0.3).rotate(-90*DEGREES).next_to(scalpel_handle, UP, buff=0)
        icon_scalpel = VGroup(scalpel_handle, scalpel_blade).rotate(45*DEGREES).set_color(BLUE).scale(0.8)
        label_scalpel = Text("General", font_size=24, color=BLUE).next_to(icon_scalpel, UP)
        group_scalpel = VGroup(icon_scalpel, label_scalpel).move_to(LEFT * 4)
        # Bone (Orthopedics)
        bone_shaft = Rectangle(width=0.3, height=1.5, color=WHITE, fill_opacity=1)
        bone_c1 = Circle(radius=0.2, color=WHITE, fill_opacity=1).move_to(bone_shaft.get_corner(UL))
        bone_c2 = Circle(radius=0.2, color=WHITE, fill_opacity=1).move_to(bone_shaft.get_corner(UR))
        bone_c3 = Circle(radius=0.2, color=WHITE, fill_opacity=1).move_to(bone_shaft.get_corner(DL))
        bone_c4 = Circle(radius=0.2, color=WHITE, fill_opacity=1).move_to(bone_shaft.get_corner(DR))
        icon_bone = VGroup(bone_shaft, bone_c1, bone_c2, bone_c3, bone_c4).set_color(TEAL).scale(0.7)
        label_bone = Text("Ortho", font_size=24, color=TEAL).next_to(icon_bone, UP)
        group_bone = VGroup(icon_bone, label_bone).move_to(LEFT * 4)
        # Heart (Cardio/Invasive)
        heart_c1 = Circle(radius=0.3, color=RED, fill_opacity=1).shift(LEFT * 0.2, UP * 0.2)
        heart_c2 = Circle(radius=0.3, color=RED, fill_opacity=1).shift(RIGHT * 0.2, UP * 0.2)
        heart_tri = Triangle(color=RED, fill_opacity=1).rotate(180*DEGREES).scale(0.65).shift(DOWN * 0.1)
        icon_heart = VGroup(heart_c1, heart_c2, heart_tri).scale(0.8)
        label_heart = Text("Cardio", font_size=24, color=RED).next_to(icon_heart, UP)
        group_heart = VGroup(icon_heart, label_heart).move_to(LEFT * 4)
        # --- ANIMATION SEQUENCE ---
        # Intro (2s)
        self.play(
            FadeIn(digital_scale_group),
            Create(screen_group),
            Create(wire),
            run_time=1.5
        )
        self.wait(0.5)
        # Helper function for weighing process
        def weigh_specialty(icon_group, weight_val_str, color, depression_amount):
            # 1. Bring in icon
            self.play(FadeIn(icon_group, shift=RIGHT), run_time=0.8)
            # 2. Move to scale
            target_pos = scale_platform.get_center() + UP * 1
            self.play(icon_group.animate.move_to(target_pos), run_time=0.8)
            # 3. Drop onto scale and compress
            # Prepare new text
            new_text = Text(weight_val_str, font_size=48, color=color).move_to(readout_val.get_center())
            self.play(
                icon_group.animate.shift(DOWN * (0.8 + depression_amount)),
                scale_platform.animate.shift(DOWN * depression_amount),
                scale_stem.animate.put_start_and_end_on(scale_base.get_top(), scale_platform.get_center() + DOWN*depression_amount),
                Transform(readout_val, new_text),
                run_time=0.6
            )
            # 4. Flash screen to emphasize detection
            self.play(Indicate(screen_frame, color=color), run_time=0.5)
            self.wait(0.5)
            # 5. Reset
            reset_text = Text("1.00", font_size=48, color=GREEN).move_to(readout_val.get_center())
            self.play(
                FadeOut(icon_group, shift=RIGHT),
                scale_platform.animate.shift(UP * depression_amount),
                scale_stem.animate.put_start_and_end_on(scale_base.get_top(), scale_platform.get_center() + UP*depression_amount),
                Transform(readout_val, reset_text),
                run_time=0.8
            )
        # Sequence 1: General Surgery (Moderate Risk) - Time: ~4s
        weigh_specialty(group_scalpel, "1.25", BLUE, 0.15)
        # Sequence 2: Orthopedics (Higher Risk due to bone/implants) - Time: ~4s
        weigh_specialty(group_bone, "1.80", TEAL, 0.3)
        # Sequence 3: Cardio (Highest Risk) - Time: ~4s
        weigh_specialty(group_heart, "2.50", RED, 0.5)
        # Conclusion: Random Forest Context (3s)
        rf_text = Text("Random Forest Classifier", font_size=32, color=YELLOW).next_to(screen_frame, UP)
        rf_sub = Text("Adjusts Thresholds Dynamically", font_size=24, color=GREY_A).next_to(rf_text, DOWN)
        self.play(
            Write(rf_text),
            FadeIn(rf_sub),
            screen_frame.animate.set_color(YELLOW),
            run_time=2
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.036
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
