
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
        # Setup Camera for 3D view
        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES)
        # --- ASSETS CREATION ---
        # 1. The Centrifuge Body (Simplified as a Cylinder)
        centrifuge_body = Cylinder(
            radius=2.5,
            height=1.5,
            direction=Z_AXIS,
            fill_color=GREY_E,
            fill_opacity=1,
            checkerboard_colors=[GREY_E, GREY_D]
        )
        # 2. The Rotor Slots (Visual detail on top of body)
        slots = VGroup()
        for i in range(8):
            angle = i * (TAU / 8)
            slot = Cylinder(
                radius=0.4,
                height=0.1,
                direction=Z_AXIS,
                fill_color=BLACK,
                fill_opacity=0.8
            )
            # Calculate position using numpy
            slot_pos = centrifuge_body.get_top() + np.array([1.5 * np.cos(angle), 1.5 * np.sin(angle), 0])
            slot.move_to(slot_pos)
            slots.add(slot)
        centrifuge_group = VGroup(centrifuge_body, slots)
        # 3. The Lid (Initially positioned high above)
        lid_disk = Cylinder(
            radius=2.6,
            height=0.1,
            direction=Z_AXIS,
            fill_color=BLUE_D,
            fill_opacity=0.7
        )
        lid_knob = Cylinder(
            radius=0.6,
            height=0.4,
            direction=Z_AXIS,
            fill_color=GREY_B,
            fill_opacity=1
        ).move_to(lid_disk.get_top() + UP * 0.2)
        lid_group = VGroup(lid_disk, lid_knob)
        lid_group.move_to(centrifuge_body.get_top() + UP * 3.5) # Start high
        # 4. The Arrow (Indicating Clockwise Motion)
        arrow_path = Arc(
            radius=1.8,
            start_angle=PI/2,
            angle=-TAU * 0.75, # 270 degrees clockwise
            arc_center=lid_group.get_center(),
            color=YELLOW,
            stroke_width=8
        )
        # Add a tip manually
        arrow_tip = Cone(
            base_radius=0.2,
            height=0.4,
            direction=RIGHT, # Initially pointing RIGHT
            fill_color=YELLOW,
            fill_opacity=1
        )
        # Position tip at end of arc and rotate correctly
        end_point = arrow_path.get_end()
        arrow_tip.move_to(end_point)
        # Fix: Use rotate instead of look_at. 
        # For a clockwise arc ending at the Left (-180 deg), the tangent points UP.
        # Cone is initially RIGHT, so rotate 90 degrees (PI/2) around Z axis.
        arrow_tip.rotate(PI/2, axis=Z_AXIS)
        arrow_group = VGroup(arrow_path, arrow_tip)
        arrow_group.set_shade_in_3d(False)
        # 5. Text Labels (Fixed in frame)
        label_secure = Text("Secure the Instrument", font_size=36, color=WHITE).to_corner(DL)
        label_tighten = Text("Tighten Clockwise", font_size=36, color=YELLOW).to_corner(DL)
        label_locked = Text("Safety Mechanism Engaged", font_size=36, color=GREEN).to_corner(DL)
        # Fix text to screen
        self.add_fixed_in_frame_mobjects(label_secure)
        self.remove(label_secure) # Hide initially
        # --- ANIMATION SEQUENCE (Total ~12.7s) ---
        # 0s - 1s: Setup Scene
        self.add(centrifuge_group)
        self.play(FadeIn(lid_group), FadeIn(label_secure))
        # 1s - 4s: Lower the Lid
        self.play(
            lid_group.animate.move_to(centrifuge_body.get_top() + UP * 0.1),
            run_time=3,
            rate_func=smooth
        )
        # 4s - 8s: Tightening Action
        self.remove(label_secure)
        self.add_fixed_in_frame_mobjects(label_tighten)
        # Position arrow relative to the NEW lid position
        arrow_group.move_to(lid_group.get_top() + UP * 0.5)
        self.play(FadeIn(arrow_group))
        self.play(
            Rotate(lid_group, angle=-TAU, axis=Z_AXIS, about_point=lid_group.get_center()),
            Rotate(arrow_group, angle=-TAU, axis=Z_AXIS, about_point=lid_group.get_center()),
            run_time=3,
            rate_func=linear
        )
        # 8s - 10s: Locking Mechanism
        self.remove(label_tighten)
        self.add_fixed_in_frame_mobjects(label_locked)
        # Visual cue: Flash/Color Change
        self.play(
            lid_disk.animate.set_color(GREEN_E).set_opacity(0.9),
            lid_knob.animate.set_color(GREEN_B),
            FadeOut(arrow_group),
            run_time=0.5
        )
        # Create a "Locking" ring expansion effect
        lock_ring = Circle(radius=2.6, color=WHITE, stroke_width=4).move_to(lid_group.get_top())
        lock_ring.set_shade_in_3d(False)
        self.play(
            Create(lock_ring),
            run_time=0.5
        )
        self.play(
            lock_ring.animate.scale(1.2).set_opacity(0),
            run_time=1
        )
        # 10s - 12.7s: Hold and Fade
        self.wait(2.7)
        self.play(
            FadeOut(lid_group),
            FadeOut(centrifuge_group),
            FadeOut(label_locked),
            run_time=1
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.716
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
