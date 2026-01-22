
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
        separator = Line(UP * 3.5, DOWN * 3.5, color=GREY)
        # --- LEFT SIDE: NON-DIABETIC (HEALTHY) ---
        # Header
        header_healthy = Text("Non-Diabetic", font_size=36, color=BLUE)
        header_healthy.move_to(UL * 1.5 + RIGHT * 1.5)
        # Patient Silhouette (Abstract)
        h_head = Circle(radius=0.4, color=BLUE, fill_opacity=0.3)
        h_body = RoundedRectangle(corner_radius=0.2, height=1.2, width=1.0, color=BLUE, fill_opacity=0.3)
        h_body.next_to(h_head, DOWN, buff=0)
        patient_healthy = VGroup(h_head, h_body).next_to(header_healthy, DOWN, buff=1)
        # Timeline (Smooth)
        time_start_h = patient_healthy.get_bottom() + DOWN * 0.5 + LEFT * 2
        time_end_h = time_start_h + RIGHT * 4
        timeline_healthy = Line(time_start_h, time_end_h, color=GREEN, stroke_width=6)
        label_recovery = Text("Standard Recovery", font_size=24, color=GREEN).next_to(timeline_healthy, DOWN)
        # --- RIGHT SIDE: DIABETIC ---
        # Header
        header_diabetic = Text("Diabetic Patient", font_size=36, color=RED)
        header_diabetic.move_to(UR * 1.5 + LEFT * 1.5)
        # Patient Silhouette (Abstract)
        d_head = Circle(radius=0.4, color=RED, fill_opacity=0.3)
        d_body = RoundedRectangle(corner_radius=0.2, height=1.2, width=1.0, color=RED, fill_opacity=0.3)
        d_body.next_to(d_head, DOWN, buff=0)
        patient_diabetic = VGroup(d_head, d_body).next_to(header_diabetic, DOWN, buff=1)
        # Medical Alert Tag (Hexagon style)
        tag_shape = RegularPolygon(n=6, color=YELLOW, fill_opacity=0.8).scale(0.3)
        tag_text = Text("DM", font_size=20, color=BLACK).move_to(tag_shape.get_center())
        med_tag = VGroup(tag_shape, tag_text).move_to(d_body.get_center())
        # Timeline (Risk)
        time_start_d = patient_diabetic.get_bottom() + DOWN * 0.5 + LEFT * 2
        time_end_d = time_start_d + RIGHT * 4
        timeline_diabetic = Line(time_start_d, time_end_d, color=RED, stroke_width=6)
        # Surgery Icon (represented by a cross)
        cross_v = Rectangle(width=0.15, height=0.6, color=WHITE, fill_opacity=1)
        cross_h = Rectangle(width=0.6, height=0.15, color=WHITE, fill_opacity=1)
        surgery_icon = VGroup(cross_v, cross_h).rotate(PI/4) # Rotate to make it an 'X' or cross
        surgery_label = Text("Surgery", font_size=20).next_to(surgery_icon, UP, buff=0.1)
        surgery_group = VGroup(surgery_icon, surgery_label)
        # Place surgery icon at start of timelines (centered horizontally between start points relative to screen, but actually distinct)
        surgery_icon_L = surgery_group.copy().move_to(time_start_h + UP*0.5)
        surgery_icon_R = surgery_group.copy().move_to(time_start_d + UP*0.5)
        # --- ANIMATION SEQUENCE (Total ~13.6s) ---
        # 1. Setup Scene (0s - 3s)
        self.play(Create(separator), run_time=1)
        self.play(
            FadeIn(header_healthy), FadeIn(patient_healthy),
            FadeIn(header_diabetic), FadeIn(patient_diabetic),
            run_time=1.5
        )
        self.play(FadeIn(med_tag), run_time=0.5)
        # 2. Timelines & Surgery (3s - 6s)
        self.play(
            FadeIn(surgery_icon_L), FadeIn(surgery_icon_R),
            run_time=1
        )
        self.play(
            Create(timeline_healthy),
            Create(timeline_diabetic),
            Write(label_recovery),
            run_time=2
        )
        # 3. Warning Indicators (The "Burden") (6s - 11s)
        # Create warning triangles
        def create_warning(text_str):
            tri = Triangle(color=ORANGE, fill_opacity=1).scale(0.2)
            txt = Text("!", font_size=24, color=BLACK).move_to(tri.get_center() + DOWN*0.05)
            lbl = Text(text_str, font_size=20, color=ORANGE).next_to(tri, UP)
            return VGroup(tri, txt, lbl)
        warning_sepsis = create_warning("Sepsis Risk")
        warning_ssi = create_warning("SSI Risk")
        # Position them along the diabetic timeline
        warning_sepsis.move_to(timeline_diabetic.point_from_proportion(0.33) + UP * 0.8)
        warning_ssi.move_to(timeline_diabetic.point_from_proportion(0.66) + UP * 0.8)
        # Animate warnings popping up
        self.play(FadeIn(warning_sepsis, shift=DOWN), run_time=1.0)
        self.wait(0.5)
        self.play(FadeIn(warning_ssi, shift=DOWN), run_time=1.0)
        # Highlight the disparity
        risk_arrow = Arrow(start=timeline_diabetic.get_center() + DOWN*0.2, end=timeline_diabetic.get_center() + DOWN*1.5, color=RED)
        risk_text = Text("Elevated Complications", font_size=24, color=RED).next_to(risk_arrow, DOWN)
        self.play(GrowArrow(risk_arrow), Write(risk_text), run_time=1.5)
        # 4. Conclusion/Hold (11s - 13.65s)
        # Pulse the medical tag and warnings
        self.play(
            Indicate(med_tag, color=RED),
            Indicate(warning_sepsis[0], color=RED),
            Indicate(warning_ssi[0], color=RED),
            run_time=2.0
        )
        self.wait(0.652)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.652
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
