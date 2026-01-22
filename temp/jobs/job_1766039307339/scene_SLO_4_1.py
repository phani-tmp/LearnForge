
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
        # 0. Camera and Lighting Setup
        # High contrast, dark lab feel
        self.camera.background_color = "#111111"  # Very dark grey/black
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES)
        # 1. Build the Centrifuge Rotor (The "Load")
        # Using Cylinder geometry for 3D representation
        rotor_radius = 2.0
        rotor_height = 0.8
        # Main body of the rotor
        rotor_body = Cylinder(
            radius=rotor_radius, 
            height=rotor_height, 
            direction=UP, 
            color=GREY_E, 
            resolution=(24, 24)
        )
        rotor_body.set_opacity(0.9)
        rotor_body.set_shade_in_3d(True)
        # The Spindle (Central axis)
        spindle = Cylinder(
            radius=0.15, 
            height=2.5, 
            direction=UP, 
            color=LIGHT_GREY,
            resolution=(12, 12)
        )
        # Position spindle so it sticks out top and bottom slightly
        spindle.move_to(ORIGIN)
        # Tube Slots (Visualized as dark circles on the top surface)
        slots = VGroup()
        for i in range(8):
            angle = i * (TAU / 8)
            # Create a dot to represent the hole
            slot = Circle(radius=0.35, color=BLACK, fill_opacity=1, stroke_color=GREY_B, stroke_width=2)
            # Position radially
            x_pos = 1.3 * np.cos(angle)
            y_pos = 1.3 * np.sin(angle)
            z_pos = rotor_height / 2 + 0.01 # Slightly above rotor surface
            slot.move_to(np.array([x_pos, y_pos, z_pos]))
            slots.add(slot)
        # Group the stationary parts
        rotor_assembly = VGroup(rotor_body, spindle, slots)
        # 2. Build the Lid (Initially hovering above)
        lid_radius = 2.1
        lid_height = 0.15
        lid_disk = Cylinder(
            radius=lid_radius, 
            height=lid_height, 
            direction=UP, 
            color=BLUE_E, 
            resolution=(24, 24)
        )
        lid_disk.set_opacity(0.8) # Semi-transparent safety lid
        # The Handle (Knob to twist)
        lid_handle = Cylinder(
            radius=0.5, 
            height=0.4, 
            direction=UP, 
            color=TEAL_D,
            resolution=(16, 16)
        )
        lid_handle.next_to(lid_disk, UP, buff=0)
        lid_group = VGroup(lid_disk, lid_handle)
        # Start position: High above the spindle
        lid_group.move_to(UP * 4.5)
        # 3. Text Elements (Fixed in Frame 2D)
        # "SECURE THE SPIN"
        warning_text = Text("SECURE THE SPIN", font="Arial", weight="BOLD", color=YELLOW)
        warning_text.scale(0.8)
        warning_text.to_corner(UL)
        # Background for text to ensure contrast
        text_bg = BackgroundRect(warning_text, color=BLACK, fill_opacity=0.8, buff=0.2)
        text_overlay = VGroup(text_bg, warning_text)
        # 4. Action Indicators (Neon Arrow)
        # A curved arrow indicating clockwise motion
        # We create it flat on the XY plane, then move it to the handle's height later
        twist_arrow = Arc(
            radius=1.0, 
            start_angle=PI/2, 
            angle=-TAU * 0.75, # Clockwise almost full circle
            color=YELLOW,
            stroke_width=10
        )
        twist_arrow.add_tip(tip_length=0.3)
        # Add a glow effect by duplicating with lower opacity (simulated neon)
        arrow_glow = twist_arrow.copy().set_stroke(width=20, opacity=0.3, color=YELLOW_A)
        arrow_group = VGroup(arrow_glow, twist_arrow)
        # --- ANIMATION SEQUENCE ---
        # 0s - 2s: Establish Scene
        # Narration: "You have balanced the load, but the job is not finished yet."
        self.add(rotor_assembly)
        self.play(
            Rotate(rotor_assembly, angle=PI/6, axis=UP),
            run_time=2,
            rate_func=linear
        )
        # 2s - 5s: Lid Descends
        # Narration: "If this rotor lid is not locked down tight, you are risking a major lab accident."
        # Target position: Just above the rotor body (rotor top is at z=0.4)
        target_z = rotor_height/2 + lid_height/2
        self.play(
            lid_group.animate.move_to(UP * target_z),
            run_time=3,
            rate_func=ease_out_bounce
        )
        # 5s - 7s: Warning Text
        # Narration: "Grab the handle..."
        self.add_fixed_in_frame_mobjects(text_overlay)
        self.play(
            FadeIn(text_overlay, shift=RIGHT),
            run_time=2
        )
        # 7s - 12s: Engage Threads (Arrow Animation)
        # Narration: "...and engage the threads immediately."
        # Position arrow on top of the handle
        # Handle top is at: target_z + lid_height/2 + handle_height
        handle_top_z = target_z + 0.075 + 0.4 
        arrow_group.move_to(np.array([0, 0, handle_top_z]))
        self.play(Create(twist_arrow), run_time=1.5)
        self.add(arrow_glow) # Add glow instantly after creation
        # Simulate tightening: Rotate handle and arrow together
        self.play(
            Rotate(lid_handle, angle=-PI, axis=UP), # Clockwise rotation of handle
            Rotate(arrow_group, angle=-PI, axis=UP), # Arrow follows
            Flash(arrow_group, color=WHITE, flash_radius=1.5, num_lines=12), # Emphasis
            run_time=3.5,
            rate_func=ease_in_out_sine
        )
        self.wait(0.1) # Pad to exact timing
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.068
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
