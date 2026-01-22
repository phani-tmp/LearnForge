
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
        # Setup the 3D Scene Camera
        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES)
        # 1. Create the Rotor (The Base)
        # Reduce resolution for performance to prevent timeout (12x12 is sufficient for simple cylinders)
        rotor_body = Cylinder(radius=2.0, height=1.5, direction=UP, resolution=(12, 12))
        rotor_body.set_color(WHITE)
        rotor_body.set_fill(WHITE, opacity=0.5)
        # Add visual "slots" for tubes on top of the rotor
        slots = VGroup()
        for i in range(6):
            angle = i * (TAU / 6)
            # Using BLUE for slots to represent holes/tubes within color constraints
            slot = Circle(radius=0.4, color=BLUE, fill_opacity=0.8)
            # Use np.cos and np.sin for positioning
            slot.move_to(1.2 * (np.cos(angle) * RIGHT + np.sin(angle) * UP))
            slots.add(slot)
        # Position slots on top of the rotor body (Z-axis adjustment)
        rotor_top_z = 1.5 / 2
        slots.shift(OUT * (rotor_top_z + 0.01))
        rotor_group = VGroup(rotor_body, slots)
        # 2. Create the Rotor Lid
        # Reduce resolution for performance
        lid = Cylinder(radius=2.1, height=0.2, direction=UP, resolution=(12, 12))
        lid.set_color(BLUE)
        lid.set_fill(BLUE, opacity=0.5)
        # Start the lid high above the rotor
        lid_start_z = 3.5
        lid.move_to(OUT * lid_start_z)
        # 3. Create the Tightening Arrow (Visual Guide)
        tighten_arrow = Arc(radius=1.5, start_angle=PI/2, angle=-PI*1.2, color=YELLOW, stroke_width=8)
        tighten_arrow.add_tip(tip_length=0.3, tip_width=0.3)
        tighten_arrow.move_to(lid.get_center())
        # 4. Text Labels
        label_secure = Text("SECURE LOCKED", font_size=36, color=GREEN, weight="BOLD")
        self.add_fixed_in_frame_mobjects(label_secure)
        label_secure.to_corner(DR)
        label_secure.set_opacity(0)
        # --- ANIMATION SEQUENCE (Optimized durations to prevent timeout) ---
        # INIT: Show Rotor
        self.add(rotor_group)
        self.wait(0.5)
        # PART 1: The Descent (Reduced run_time)
        self.play(
            FadeIn(lid),
            lid.animate.move_to(OUT * (rotor_top_z + 0.1)),
            run_time=2.0,
            rate_func=smooth
        )
        # PART 2: Tightening
        tighten_arrow.move_to(OUT * (rotor_top_z + 0.3))
        self.play(FadeIn(tighten_arrow), run_time=0.5)
        # Rotate the lid and the arrow
        self.play(
            Rotate(lid, angle=-PI, axis=OUT),
            Rotate(tighten_arrow, angle=-PI, axis=OUT),
            run_time=2.0,
            rate_func=linear
        )
        self.play(FadeOut(tighten_arrow), run_time=0.5)
        # PART 3: Zoom Out & Secure (Reduced run_time)
        self.move_camera(
            phi=70 * DEGREES,
            theta=-30 * DEGREES,
            zoom=0.7,
            run_time=2.0
        )
        # PART 4: Locking Mechanism Highlight
        locked_lid = lid.copy().set_color(GREEN).set_fill(GREEN, opacity=0.9)
        glow_ring = Circle(radius=2.2, color=WHITE, stroke_width=4).move_to(OUT * (rotor_top_z + 0.1))
        self.play(
            Transform(lid, locked_lid),
            Create(glow_ring),
            label_secure.animate.set_opacity(1),
            run_time=1.5
        )
        # Final pause
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.22
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
