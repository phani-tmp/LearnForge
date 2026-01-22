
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
                # ---------------------------------------------------------
        # ASSET CREATION
        # ---------------------------------------------------------
        # 1. Superstition / Spooky Elements
        # Abstract "Spooky" aura using grey circles
        spooky_shapes = VGroup(*[
            Circle(radius=0.8, color=GREY_C, fill_opacity=0.4).shift(UP * 0.5 + LEFT * 1),
            Circle(radius=1.0, color=GREY_D, fill_opacity=0.4).shift(UP * 1.0 + RIGHT * 0.5),
            Circle(radius=0.6, color=GREY_B, fill_opacity=0.4).shift(DOWN * 0.2),
        ])
        # Text for "Magic?"
        magic_text = MathTex(r"\text{Magic?}", color=GREY_A).scale(1.5).move_to(spooky_shapes.get_center())
        # Stop Sign
        octagon = RegularPolygon(n=8, color=RED, fill_opacity=1).scale(1.5)
        stop_word = Text("STOP", font_size=40, color=WHITE, weight="BOLD")
        stop_sign = VGroup(octagon, stop_word).move_to(ORIGIN)
        # 2. Science / Light Bulb Elements
        bulb_circle = Circle(radius=1, color=YELLOW, fill_opacity=0.8, fill_color=YELLOW_E)
        bulb_base = VGroup(
            Rectangle(width=0.6, height=0.2, color=GREY).next_to(bulb_circle, DOWN, buff=0),
            Rectangle(width=0.5, height=0.15, color=GREY_D).next_to(bulb_circle, DOWN, buff=0.2),
            Rectangle(width=0.3, height=0.2, color=BLACK, fill_opacity=1).next_to(bulb_circle, DOWN, buff=0.35)
        )
        # Light rays
        rays = VGroup()
        for i in range(8):
            ray = Line(start=ORIGIN, end=UP * 0.4, color=YELLOW).move_to(bulb_circle.get_center())
            ray.shift(UP * 1.4)
            ray.rotate(angle=i * (2 * PI / 8), about_point=bulb_circle.get_center())
            rays.add(ray)
        light_bulb = VGroup(bulb_circle, bulb_base, rays).move_to(UP * 1.5)
        # 3. Chemical Reaction Logic
        # "Magic" is actually "Chemical Reaction"
        logic_eq_1 = MathTex(r"\text{Magic}", r"\neq", r"\text{Superstition}")
        logic_eq_2 = MathTex(r"\text{Magic}", r"=", r"\text{Chemical Reaction}")
        logic_group = VGroup(logic_eq_1, logic_eq_2).arrange(DOWN, buff=0.5).scale(1.2).move_to(DOWN * 0.5)
        logic_eq_1.set_color_by_tex("Superstition", RED)
        logic_eq_2.set_color_by_tex("Chemical Reaction", GREEN)
        logic_eq_2.set_color_by_tex("Magic", YELLOW)
        # 4. Students and Telugu Text
        # Student representation (Abstract geometric style)
        def create_student():
            head = Circle(radius=0.4, color=WHITE, fill_opacity=0).set_stroke(width=4)
            smile = Arc(radius=0.2, start_angle=PI + PI/6, angle=2*PI/3, color=WHITE).move_to(head.get_center() + DOWN*0.1)
            eyes = VGroup(
                Dot(point=head.get_center() + UP*0.1 + LEFT*0.15, color=WHITE),
                Dot(point=head.get_center() + UP*0.1 + RIGHT*0.15, color=WHITE)
            )
            body = Line(start=head.get_bottom(), end=head.get_bottom()+DOWN*0.5, color=WHITE)
            arms = Line(start=body.get_center()+LEFT*0.4, end=body.get_center()+RIGHT*0.4, color=WHITE)
            book = Rectangle(width=0.6, height=0.8, color=BLUE, fill_opacity=0.8).move_to(body.get_bottom() + DOWN*0.2 + RIGHT*0.3)
            return VGroup(head, smile, eyes, body, arms, book)
        student1 = create_student().shift(LEFT * 3 + DOWN * 1.5)
        student2 = create_student().shift(RIGHT * 3 + DOWN * 1.5)
        # Telugu Text
        # Note: Render depends on system fonts. Using a standard Text object.
        telugu_msg = Text("సైన్స్ నేర్చుకుందాం - మూఢనమ్మకాలను వీడుదాం", font_size=24, color=TEAL)
        telugu_msg.move_to(DOWN * 3)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Approx 19s)
        # ---------------------------------------------------------
        # Phase 1: Superstition (0s - 4s)
        self.play(FadeIn(spooky_shapes, scale=0.8), Write(magic_text), run_time=2, rate_func=linear)
        self.wait(0.5)
        # Stop sign slams down
        self.play(
            FadeIn(stop_sign, shift=DOWN), 
            spooky_shapes.animate.set_opacity(0.1),
            magic_text.animate.set_opacity(0.1),
            run_time=0.5, 
            rate_func=smooth
        )
        self.play(Indicate(stop_sign, color=RED_A, scale_factor=1.1), run_time=1)
        # Phase 2: The Light of Science (4s - 8s)
        # Transform Stop sign to Light Bulb
        self.play(
            ReplacementTransform(stop_sign, light_bulb),
            FadeOut(spooky_shapes),
            FadeOut(magic_text),
            run_time=1.5,
            rate_func=smooth
        )
        # Pulse the rays
        self.play(
            rays.animate.scale(1.2).set_color(YELLOW_A),
            bulb_circle.animate.set_fill(opacity=1),
            run_time=1.0,
            rate_func=linear
        )
        self.play(rays.animate.scale(1/1.2).set_color(YELLOW), run_time=0.5)
        # Phase 3: The Explanation (8s - 14s)
        # Move bulb up slightly to make room
        self.play(light_bulb.animate.shift(UP * 0.5).scale(0.8), run_time=1)
        # Write equations
        self.play(Write(logic_eq_1), run_time=1.5)
        self.wait(0.5)
        self.play(TransformFromCopy(logic_eq_1[0], logic_eq_2[0]), Write(logic_eq_2[1:]), run_time=2)
        # Highlight Chemical Reaction
        self.play(Circumscribe(logic_eq_2[2], color=GREEN, fade_out=True), run_time=1)
        # Phase 4: Conclusion with Students (14s - 19s)
        # Clear logic, keep bulb, bring in students
        self.play(
            FadeOut(logic_group),
            FadeIn(student1, shift=UP),
            FadeIn(student2, shift=UP),
            run_time=1.5
        )
        # Show Telugu Text
        self.play(Write(telugu_msg), run_time=2, rate_func=linear)
        # Final happy wiggle
        self.play(
            student1.animate.rotate(0.1),
            student2.animate.rotate(-0.1),
            run_time=0.5
        )
        self.play(
            student1.animate.rotate(-0.1),
            student2.animate.rotate(0.1),
            run_time=0.5
        )
        self.wait(0.5) # Pad to reach ~19s total
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.028
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
