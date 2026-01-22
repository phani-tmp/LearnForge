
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
        
        # Main Content
        # Scene 4: Securing the Rotor Lid - Part 2
        # Setup the 3D Camera for a close-up view
        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES)
        # ---------------------------------------------------------
        # 1. Create 3D Objects (Rotor Lid and Knob)
        # ---------------------------------------------------------
        # The main rotor lid surface (Dark Grey)
        lid_base = Cylinder(
            radius=3.5,
            height=0.2,
            direction=OUT,
            color=GREY_E,
            resolution=(24, 24)
        )
        # The locking knob (Red with White grip for visibility)
        knob_body = Cylinder(
            radius=0.8,
            height=0.8,
            direction=OUT,
            color=RED_E,
            resolution=(24, 24)
        )
        knob_body.move_to(lid_base.get_center() + OUT * 0.5)
        # Add a visual grip on top of the knob to make rotation obvious
        knob_grip = Cube(side_length=0.3, fill_color=WHITE, fill_opacity=1)
        knob_grip.stretch(4, 0) # Make it a rectangular strip
        knob_grip.move_to(knob_body.get_center() + OUT * 0.41) # Sit on top
        # Group the knob parts
        knob_group = VGroup(knob_body, knob_grip)
        # Group the whole assembly
        rotor_assembly = VGroup(lid_base, knob_group)
        # ---------------------------------------------------------
        # 2. Text / Narration Setup (Fixed in 2D Frame)
        # ---------------------------------------------------------
        # Narration Part 1
        text_1 = Text("Lock the lid firmly to prevent", font_size=24, color=WHITE)
        text_2 = Text("vibration errors or hazards.", font_size=24, color=WHITE)
        block_1 = VGroup(text_1, text_2).arrange(DOWN).to_corner(DL).shift(RIGHT)
        # Narration Part 2
        text_3 = Text("Twist the central knob clockwise...", font_size=24, color=YELLOW)
        text_4 = Text("...until the mechanism tightens.", font_size=24, color=YELLOW)
        block_2 = VGroup(text_3, text_4).arrange(DOWN).to_corner(DL).shift(RIGHT)
        # Add text to fixed frame (so it doesn't rotate with camera)
        self.add_fixed_in_frame_mobjects(block_1)
        # ---------------------------------------------------------
        # 3. Animation Sequence
        # ---------------------------------------------------------
        # Init: Fade in the assembly (0s - 2s)
        self.play(
            FadeIn(rotor_assembly),
            Write(block_1),
            run_time=2
        )
        self.wait(1)
        # Transition to Action: Switch text
        self.play(
            FadeOut(block_1),
            FadeIn(block_2),
            run_time=1
        )
        self.add_fixed_in_frame_mobjects(block_2) # Ensure new text is fixed
        # Action: Create the Clockwise Arrow (3D Arc)
        # Create a bold yellow arc around the knob
        arrow_path = Arc(
            radius=1.5,
            start_angle=90 * DEGREES,
            angle=-270 * DEGREES, # Clockwise almost full circle
            color=YELLOW,
            stroke_width=10
        )
        arrow_tip = Triangle(color=YELLOW, fill_opacity=1).scale(0.2)
        arrow_tip.rotate(-180 * DEGREES) # Pointing clockwise at the end
        arrow_tip.move_to(arrow_path.get_end())
        # Position arrow slightly above the lid
        arrow_group = VGroup(arrow_path, arrow_tip)
        arrow_group.move_to(lid_base.get_center() + OUT * 0.2)
        self.play(Create(arrow_path), FadeIn(arrow_tip), run_time=1)
        # Action: Rotate the Knob (Sync with narration) (4s - 10s)
        # We rotate the knob -2*PI (Clockwise)
        # We also pulse the arrow to emphasize direction
        self.play(
            Rotate(knob_group, angle=-2 * PI, axis=OUT, about_point=knob_group.get_center()),
            Flash(arrow_tip, color=YELLOW, flash_radius=0.5, num_lines=4),
            run_time=5,
            rate_func=linear
        )
        # Conclusion: Tightening Effect (10s - 12.9s)
        # Flash the knob to show it is locked
        self.play(
            FadeOut(arrow_group),
            knob_group.animate.set_color(RED_A), # Flash brighter
            run_time=0.5
        )
        # Small "jiggle" to indicate tightness
        self.play(
            knob_group.animate.rotate(5*DEGREES, axis=OUT),
            run_time=0.1
        )
        self.play(
            knob_group.animate.rotate(-5*DEGREES, axis=OUT),
            run_time=0.1
        )
        # Final fade out
        self.play(
            FadeOut(rotor_assembly),
            FadeOut(block_2),
            run_time=2
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.908
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
