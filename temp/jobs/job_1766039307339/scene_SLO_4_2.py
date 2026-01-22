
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Scene 4: Secure The Spin - Clockwise Lid Tightening - Part 2
        # Duration: ~13.052 seconds
        # 1. SETUP OBJECTS (Visualizing the Centrifuge Lid Top-Down)
        # The "Zoomed In" effect is achieved by making the central components large.
        # The main rotor lid body
        lid_body = Circle(radius=3.0, color=GREY_C, fill_opacity=1).set_z_index(0)
        lid_inner_ring = Circle(radius=2.5, color=GREY_D, stroke_width=2).set_z_index(1)
        # The Handle Mechanism
        handle_base = Circle(radius=0.8, color=WHITE, fill_opacity=1, stroke_color=GREY_E).set_z_index(2)
        # A rectangular bar representing the grip
        handle_grip = Rectangle(width=0.4, height=1.6, color=GREY_E, fill_opacity=1).set_z_index(3)
        # Bolts to make it look mechanical
        bolt_top = Circle(radius=0.1, color=BLACK, fill_opacity=0.5).move_to(handle_grip.get_center() + UP*0.5).set_z_index(4)
        bolt_bottom = Circle(radius=0.1, color=BLACK, fill_opacity=0.5).move_to(handle_grip.get_center() + DOWN*0.5).set_z_index(4)
        # Group the handle parts for rotation
        handle_group = VGroup(handle_base, handle_grip, bolt_top, bolt_bottom)
        # Directional Arrow (Clockwise)
        curve_arrow = Arc(radius=1.5, start_angle=PI/2, angle=-PI/2, arc_center=ORIGIN, color=YELLOW, stroke_width=6)
        arrow_tip = Triangle(color=YELLOW, fill_opacity=1).scale(0.15).rotate(-PI).move_to(curve_arrow.get_end())
        direction_indicator = VGroup(curve_arrow, arrow_tip).set_z_index(5)
        # 2. ANIMATION START: SHOW LID AND ROTATE
        # Narration: "Turn it clockwise with firm pressure..."
        self.play(
            FadeIn(lid_body),
            FadeIn(lid_inner_ring),
            FadeIn(handle_group),
            run_time=1.0
        )
        self.play(
            FadeIn(direction_indicator),
            run_time=0.5
        )
        # Rotate handle clockwise (negative angle) with an easing function that simulates resistance at the end
        # Narration: "...feel that mechanical resistance..."
        self.play(
            Rotate(handle_group, angle=-PI/2, about_point=ORIGIN),
            Rotate(direction_indicator, angle=-PI/2, about_point=ORIGIN), # Move arrow with it slightly
            run_time=3.5,
            rate_func=rate_functions.ease_out_cubic
        )
        # 3. CHECKMARK PULSE
        # Narration: "...ensure it will not vibrate loose..."
        self.play(FadeOut(direction_indicator), run_time=0.5)
        # Create a geometric checkmark
        check_l1 = Line(start=LEFT*0.5 + UP*0.1, end=DOWN*0.4 + LEFT*0.1, stroke_width=8, color=GREEN)
        check_l2 = Line(start=DOWN*0.4 + LEFT*0.1, end=UP*0.8 + RIGHT*0.6, stroke_width=8, color=GREEN)
        checkmark = VGroup(check_l1, check_l2).move_to(ORIGIN).scale(1.5).set_z_index(10)
        # Pulse animation
        self.play(Create(checkmark), run_time=0.5)
        self.play(
            checkmark.animate.scale(1.2).set_color(GREEN_A),
            run_time=0.5
        )
        self.play(
            checkmark.animate.scale(1/1.2).set_color(GREEN),
            run_time=0.5
        )
        # Small wait for narration "at twenty thousand RPM"
        self.wait(1.0)
        self.play(FadeOut(checkmark), run_time=0.5)
        # 4. CLOSE OUTER SHELL
        # Narration: "Once it is tight, close the main cover..."
        # Create a large cover that slides down
        outer_shell = Rectangle(width=14, height=10, color=BLUE_E, fill_opacity=0.9).move_to(UP * 8).set_z_index(20)
        outer_shell_handle = Rectangle(width=4, height=0.2, color=GREY_A, fill_opacity=1).move_to(outer_shell.get_bottom() + UP*0.5).set_z_index(21)
        shell_group = VGroup(outer_shell, outer_shell_handle)
        self.play(
            shell_group.animate.move_to(ORIGIN),
            run_time=1.5,
            rate_func=rate_functions.rush_into
        )
        # Sound effect visual: A small shake of the screen or flash to indicate latching
        flash_rect = Rectangle(width=14, height=8, color=WHITE, fill_opacity=0.2).set_z_index(25)
        self.play(FadeIn(flash_rect), run_time=0.1)
        self.play(FadeOut(flash_rect), run_time=0.2)
        # 5. FINAL TEXT
        # Narration: "...and you are clear for takeoff."
        status_text = Text("LOCKED & LOADED", font="Arial", weight="BOLD", color=WHITE).scale(1.2).set_z_index(30)
        status_border = SurroundingRectangle(status_text, color=YELLOW, buff=0.4).set_z_index(30)
        self.play(
            Write(status_text),
            Create(status_border),
            run_time=2.0
        )
        # Final hold to sync total duration to ~13s
        self.wait(1.25)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.052
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
