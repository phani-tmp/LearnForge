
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
        # 1. Setup Camera for 3D View
        self.set_camera_orientation(phi=65 * DEGREES, theta=30 * DEGREES)
        # 2. Create 3D Objects
        # Centrifuge Body (Static Base)
        base_cylinder = Cylinder(radius=2.5, height=1.0, direction=Z_AXIS)
        base_cylinder.set_color(GREY_D)
        base_cylinder.set_opacity(0.8)
        base_cylinder.move_to(ORIGIN + DOWN * 0.5)
        # Rotor (The part that spins inside)
        rotor = Cylinder(radius=1.8, height=0.8, direction=Z_AXIS)
        rotor.set_color(TEAL_E)
        rotor.set_opacity(1)
        rotor.move_to(ORIGIN + DOWN * 0.4) # Slightly recessed
        # Visual cues for tube slots (Black circles on rotor top)
        slots = VGroup()
        for i in range(6):
            angle = i * (TAU / 6)
            slot = Circle(radius=0.3, color=BLACK, fill_opacity=1)
            slot.rotate(angle, axis=OUT) # Just positioning logic
            # Move radially
            slot.move_to(rotor.get_top() + np.array([1.2 * np.cos(angle), 1.2 * np.sin(angle), 0.01]))
            slots.add(slot)
        rotor_group = VGroup(rotor, slots)
        # The Lid Assembly
        lid_disk = Cylinder(radius=1.9, height=0.1, direction=Z_AXIS)
        lid_disk.set_color(BLUE_D)
        lid_disk.set_opacity(0.9)
        knob = Cylinder(radius=0.4, height=0.4, direction=Z_AXIS)
        knob.set_color(GREY_A)
        knob.move_to(lid_disk.get_top() + UP * 0.2)
        lid_assembly = VGroup(lid_disk, knob)
        # Start lid high up
        lid_assembly.move_to(UP * 3)
        # Add Base and Rotor to scene first
        self.add(base_cylinder, rotor_group)
        # Text instructions (Fixed in 2D frame)
        self.add_fixed_in_frame_mobjects(Text("Secure the Lid", font_size=36).to_corner(UL))
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (~10.34 seconds total)
        # ---------------------------------------------------------
        # Action 1: Lower the lid (2.0s)
        # Narration: "Once your mass and placement are perfect, lock that lid down tight."
        self.play(
            lid_assembly.animate.move_to(rotor.get_top() + UP * 0.1),
            run_time=2.0,
            rate_func=ease_out_bounce
        )
        # Action 2: Visualizing the Twist (3.0s)
        # Narration: "Give it a secure twist clockwise..."
        # Create a glowing arrow indicating rotation
        # We create an arc in the XY plane, then move it to the knob position
        twist_arrow = Arc(
            radius=0.8, 
            start_angle=0, 
            angle=-PI*1.5, # Clockwise
            color=YELLOW,
            stroke_width=6
        ).add_tip()
        twist_arrow.move_to(knob.get_top() + UP * 0.2)
        self.play(FadeIn(twist_arrow), run_time=0.5)
        # Rotate lid and arrow together
        self.play(
            Rotate(lid_assembly, angle=-PI, axis=OUT),
            Rotate(twist_arrow, angle=-PI, axis=OUT),
            run_time=2.0,
            rate_func=smooth
        )
        self.play(FadeOut(twist_arrow), run_time=0.5)
        # Action 3: Locking Cue (1.0s)
        # Narration: "...and you are ready to spin safely..."
        # Visual "Click" - Knob turns Green and scales slightly
        self.play(
            knob.animate.set_color(GREEN).scale(1.2),
            run_time=0.3
        )
        self.play(
            knob.animate.scale(1/1.2),
            run_time=0.2
        )
        lock_text = Text("LOCKED", font_size=48, color=GREEN, weight=BOLD)
        self.add_fixed_in_frame_mobjects(lock_text)
        self.play(FadeIn(lock_text, shift=UP), run_time=0.5)
        # Action 4: Spinning (2.84s)
        # Narration: "...without destroying the lab."
        # Group rotor and lid to spin together
        spinning_parts = VGroup(rotor_group, lid_assembly)
        # Spin up
        self.play(
            Rotate(spinning_parts, angle=-4*TAU, axis=OUT, rate_func=ease_in_out_sine),
            FadeOut(lock_text),
            run_time=2.84
        )
        # Action 5: Fade to Black (1.0s)
        self.play(
            FadeOut(base_cylinder),
            FadeOut(spinning_parts),
            run_time=1.0
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.34
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
