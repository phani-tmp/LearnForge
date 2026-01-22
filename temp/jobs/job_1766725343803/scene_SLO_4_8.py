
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
                # --- CONFIGURATION ---
        # Colors
        MODEL_COLOR = BLUE_D
        MTP_COLOR = TEAL
        TOKEN_COLOR = WHITE
        DRAFT_COLOR = GREY_B
        VERIFIED_COLOR = GREEN_C
        # --- ASSETS SETUP ---
        # 1. The Main Model
        main_box = Rectangle(height=2.5, width=2.0, color=MODEL_COLOR, fill_opacity=0.5)
        main_label = MathTex(r"\text{Main}", r"\text{Model}", font_size=24).move_to(main_box)
        main_label.arrange(DOWN)
        main_group = VGroup(main_box, main_label).to_edge(LEFT, buff=1.0)
        # 2. MTP Modules (The "Faded" ones reappearing)
        mtp_boxes = VGroup()
        for i in range(2):
            box = Rectangle(height=1.0, width=1.0, color=MTP_COLOR, fill_opacity=0.3)
            label = MathTex(r"\text{MTP}", font_size=20).move_to(box)
            grp = VGroup(box, label)
            mtp_boxes.add(grp)
        # Stack MTP boxes to the right of the main model
        mtp_boxes.arrange(DOWN, buff=0.2)
        mtp_boxes.next_to(main_group, RIGHT, buff=0.5)
        # Connection lines
        connections = VGroup()
        for mtp in mtp_boxes:
            line = Line(main_box.get_right(), mtp.get_left(), color=MTP_COLOR)
            connections.add(line)
        # Speculative Mode Label
        spec_label = MathTex(r"\text{Speculative Mode}", color=YELLOW, font_size=32)
        spec_label.next_to(mtp_boxes, UP, buff=0.5)
        # 3. Token Generation Setup
        # Sentence: "DeepSeek is fast"
        # Context: "DeepSeek"
        # Generated at once: "is" (Main), "fast" (MTP1)
        start_text = MathTex(r"\text{DeepSeek}", font_size=40).next_to(mtp_boxes, RIGHT, buff=1.5).shift(UP*0.5)
        # The tokens that will appear simultaneously
        token_1 = MathTex(r"\text{is}", font_size=40, color=DRAFT_COLOR).next_to(start_text, RIGHT, buff=0.3)
        token_2 = MathTex(r"\text{fast}", font_size=40, color=DRAFT_COLOR).next_to(token_1, RIGHT, buff=0.3)
        token_3 = MathTex(r"\text{now}", font_size=40, color=DRAFT_COLOR).next_to(token_2, RIGHT, buff=0.3)
        draft_group = VGroup(token_1, token_2, token_3)
        draft_brace = Brace(draft_group, DOWN, color=DRAFT_COLOR)
        draft_text = draft_brace.get_text("Draft").scale(0.8).set_color(DRAFT_COLOR)
        # Verification Checkmarks
        check_1 = MathTex(r"\checkmark", color=GREEN).next_to(token_1, UP, buff=0.1).scale(0.6)
        check_2 = MathTex(r"\checkmark", color=GREEN).next_to(token_2, UP, buff=0.1).scale(0.6)
        check_3 = MathTex(r"\checkmark", color=GREEN).next_to(token_3, UP, buff=0.1).scale(0.6)
        checks = VGroup(check_1, check_2, check_3)
        # 4. Speedometer
        # Create a gauge in the bottom right
        gauge_center = DR * 2 + UP * 1.5
        arc = Arc(radius=1.2, start_angle=PI, angle=-PI, color=WHITE, arc_center=gauge_center)
        # Ticks
        ticks = VGroup()
        for i in range(5):
            angle = PI - (i * PI / 4)
            tick = Line(LEFT*0.1, RIGHT*0.1).rotate(angle).move_to(
                gauge_center + np.array([np.cos(angle)*1.2, np.sin(angle)*1.2, 0])
            )
            ticks.add(tick)
        needle = Line(ORIGIN, RIGHT*1.0, color=RED, stroke_width=4)
        needle.move_to(gauge_center).shift(RIGHT*0.5) # Adjust anchor
        # Anchor needle at one end
        needle = Line(gauge_center, gauge_center + LEFT*1.0, color=RED, stroke_width=4)
        speed_label = MathTex(r"\text{Speed}", font_size=28).next_to(arc, DOWN, buff=0.2)
        speed_group = VGroup(arc, ticks, needle, speed_label)
        # 5. Final Summary
        final_summary = MathTex(r"\text{MTP: Better Training, Faster Inference}", color=GOLD, font_size=48)
        # --- ANIMATION SEQUENCE (Total ~26s) ---
        # 0s - 5s: Reintroduce Layout and Speculative Mode
        # "However, there is a bonus feature..."
        self.play(
            FadeIn(main_group),
            FadeIn(mtp_boxes),
            Create(connections),
            run_time=2
        )
        self.play(Write(spec_label), run_time=1.5)
        self.wait(1.5)
        # 5s - 11s: Speculative Decoding (Drafting)
        # "Since the modules can guess future tokens, they can draft..."
        self.play(Write(start_text), run_time=1)
        # Show tokens popping out from MTP and Main simultaneously
        # Create paths from boxes to text positions
        path1 = Line(main_box.get_right(), token_1.get_center(), color=DRAFT_COLOR).set_opacity(0.5)
        path2 = Line(mtp_boxes[0].get_right(), token_2.get_center(), color=DRAFT_COLOR).set_opacity(0.5)
        path3 = Line(mtp_boxes[1].get_right(), token_3.get_center(), color=DRAFT_COLOR).set_opacity(0.5)
        self.play(
            Create(path1, rate_func=linear),
            Create(path2, rate_func=linear),
            Create(path3, rate_func=linear),
            run_time=0.5
        )
        self.play(
            FadeIn(draft_group, shift=RIGHT),
            FadeIn(draft_brace),
            FadeIn(draft_text),
            FadeOut(path1), FadeOut(path2), FadeOut(path3),
            run_time=1.5
        )
        self.wait(2)
        # 11s - 16s: Verification
        # "...which the main model then verifies."
        self.play(
            FadeIn(check_1, scale=0.5),
            token_1.animate.set_color(WHITE),
            run_time=0.5
        )
        self.play(
            FadeIn(check_2, scale=0.5),
            token_2.animate.set_color(WHITE),
            run_time=0.5
        )
        self.play(
            FadeIn(check_3, scale=0.5),
            token_3.animate.set_color(WHITE),
            run_time=0.5
        )
        # Remove draft label as it is now verified
        self.play(
            FadeOut(draft_brace),
            FadeOut(draft_text),
            run_time=1
        )
        self.wait(1.5)
        # 16s - 22s: Speedometer Acceleration
        # "This can significantly speed up generation..."
        self.play(FadeIn(speed_group), run_time=1)
        # Rotate needle from Left (PI) to Right (0)
        self.play(
            Rotate(needle, angle=-PI, about_point=gauge_center, rate_func=smooth),
            run_time=3
        )
        # Pulse the speed label
        self.play(
            Indicate(speed_label, color=RED, scale_factor=1.2),
            run_time=1
        )
        self.wait(1)
        # 22s - 26.348s: Conclusion
        # "MTP: Better Training, Faster Inference"
        # Group everything to clear or fade
        scene_objects = VGroup(
            main_group, mtp_boxes, connections, spec_label, 
            start_text, draft_group, checks, speed_group
        )
        self.play(
            FadeOut(scene_objects, shift=UP),
            run_time=1.5
        )
        self.play(
            Write(final_summary),
            run_time=2
        )
        self.wait(0.8) # Fill remaining time to ~26.3s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.348
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
