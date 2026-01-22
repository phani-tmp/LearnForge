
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
        # 1. Setup: Geometric Body Map
        # Schematic outline of torso
        torso = RoundedRectangle(corner_radius=1.5, height=7, width=4.5, color=WHITE, stroke_width=2)
        torso.move_to(DOWN * 0.5)
        # Vital Organs: Icons
        # Heart: Geometric construction
        heart_l = Circle(radius=0.3, color=RED, fill_opacity=1).move_to(UP * 1.5 + LEFT * 0.2)
        heart_r = Circle(radius=0.3, color=RED, fill_opacity=1).move_to(UP * 1.5 + RIGHT * 0.2)
        heart_b = Triangle().scale(0.3).rotate(PI).move_to(UP * 1.25).set_color(RED).set_fill(RED, 1)
        heart = VGroup(heart_l, heart_r, heart_b)
        # Lungs: Ellipses
        lung_l = Ellipse(width=1.0, height=1.8, color=BLUE, fill_opacity=0.6).move_to(UP * 1.6 + LEFT * 1.5)
        lung_r = Ellipse(width=1.0, height=1.8, color=BLUE, fill_opacity=0.6).move_to(UP * 1.6 + RIGHT * 1.5)
        lungs = VGroup(lung_l, lung_r)
        # Circulatory System (Healthy Blue Lines)
        # Coordinates
        center_chest = UP * 1.0
        abdomen_junction = DOWN * 1.0
        wound_pos = DOWN * 3.0 + RIGHT * 1.5 # Lower right leg area
        # Vessels
        aorta = Line(center_chest, abdomen_junction, color=BLUE, stroke_width=6)
        leg_artery = Line(abdomen_junction, wound_pos, color=BLUE, stroke_width=6)
        arm_l = Line(center_chest, LEFT * 2.5 + UP * 0.5, color=BLUE, stroke_width=4)
        arm_r = Line(center_chest, RIGHT * 2.5 + UP * 0.5, color=BLUE, stroke_width=4)
        head_vessel = Line(center_chest, UP * 3.5, color=BLUE, stroke_width=4)
        circulatory_system = VGroup(aorta, leg_artery, arm_l, arm_r, head_vessel)
        # Wound Site
        wound_dot = Dot(point=wound_pos, radius=0.25, color=RED)
        wound_pulse = Circle(radius=0.5, color=RED).move_to(wound_pos).set_opacity(0)
        # Text Overlay
        title_text = Text("Escalation to Sepsis", font_size=42, color=RED).move_to(UP * 3.2)
        title_bg = Rectangle(width=title_text.width + 0.4, height=title_text.height + 0.2, color=WHITE, fill_opacity=0.9).move_to(title_text)
        title_group = VGroup(title_bg, title_text)
        # INITIAL ANIMATION (1.5s)
        self.play(
            Create(torso),
            FadeIn(lungs),
            FadeIn(heart),
            Create(circulatory_system),
            FadeIn(wound_dot),
            run_time=1.5
        )
        # INFECTION SPREAD (4.0s total)
        # Define Red Paths (Infection)
        inf_leg = Line(wound_pos, abdomen_junction, color=RED, stroke_width=6)
        inf_aorta = Line(abdomen_junction, center_chest, color=RED, stroke_width=6)
        # Systemic spread branches
        inf_sys_1 = Line(center_chest, LEFT * 2.5 + UP * 0.5, color=RED, stroke_width=4)
        inf_sys_2 = Line(center_chest, RIGHT * 2.5 + UP * 0.5, color=RED, stroke_width=4)
        inf_sys_3 = Line(center_chest, UP * 3.5, color=RED, stroke_width=4)
        inf_lung_l = Line(center_chest, lung_l.get_center(), color=RED, stroke_width=2)
        inf_lung_r = Line(center_chest, lung_r.get_center(), color=RED, stroke_width=2)
        systemic_group = VGroup(inf_sys_1, inf_sys_2, inf_sys_3, inf_lung_l, inf_lung_r)
        # Animate Path 1: Leg to Abdomen
        self.play(
            Create(inf_leg),
            wound_dot.animate.scale(1.2).set_color(RED),
            run_time=1.5,
            rate_func=linear
        )
        # Animate Path 2: Abdomen to Heart
        self.play(
            Create(inf_aorta),
            run_time=1.0,
            rate_func=linear
        )
        # Animate Path 3: Systemic Explosion
        self.play(
            Create(systemic_group),
            heart.animate.set_color(YELLOW),
            lungs.animate.set_color(YELLOW),
            run_time=1.5,
            rate_func=smooth # Replaced ease_out_expo with standard smooth function
        )
        # ORGAN FAILURE & TEXT (3.0s)
        # Organs flash warning colors (Yellow -> Red -> White)
        self.play(
            FadeIn(title_group),
            heart.animate.set_color(RED).scale(1.1),
            lungs.animate.set_color(RED).scale(1.05),
            Flash(heart, color=RED, line_length=0.3, num_lines=8),
            run_time=1.0
        )
        # Pulsing warning effect
        self.play(
            heart.animate.set_color(WHITE).scale(0.9),
            lungs.animate.set_color(WHITE).set_opacity(0.3),
            Flash(title_text, color=RED, line_length=0.2),
            run_time=1.0
        )
        # Final hold for narration
        self.wait(2.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.556
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
