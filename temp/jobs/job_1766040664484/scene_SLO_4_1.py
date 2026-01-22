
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
        # Scene 4: Securing the Rotor Lid - Part 1
        # Total Duration: ~8 seconds (Optimized for rendering speed)
        # Setup the 3D Camera Environment
        self.set_camera_orientation(phi=70 * DEGREES, theta=-30 * DEGREES)
        # --- ASSETS CREATION ---
        # 1. The Rotor Body: BLUE cylinder
        # Reduced resolution to (16, 16) to prevent rendering timeout
        rotor_body = Cylinder(
            radius=2.5,
            height=0.5,
            direction=UP,
            color=BLUE,
            fill_opacity=1,
            resolution=(16, 16)
        )
        # 2. The Spindle: WHITE rod (allowed color)
        spindle = Cylinder(
            radius=0.15,
            height=2.0,
            direction=UP,
            color=WHITE,
            resolution=(8, 8)
        )
        # Shift spindle up so it protrudes from the rotor center
        spindle.move_to(UP * 0.5)
        # 3. Sample Slots: BLUE cylinders on rotor surface
        slots = VGroup()
        for i in range(8):
            angle = i * (2 * PI / 8)
            pos = np.array([1.8 * np.cos(angle), 1.8 * np.sin(angle), 0.26])
            slot = Cylinder(
                radius=0.35,
                height=0.02,
                direction=UP,
                color=BLUE, # Using allowed color
                fill_opacity=0.5, # Darker appearance via opacity
                resolution=(8, 8) # Low resolution for small objects
            )
            slot.move_to(pos)
            slots.add(slot)
        # Group the static centrifuge base
        centrifuge_group = VGroup(rotor_body, spindle, slots)
        # 4. The Rotor Lid: GREEN disk (Replacing TEAL)
        lid = Cylinder(
            radius=2.5,
            height=0.1,
            direction=UP,
            color=GREEN,
            fill_opacity=0.9,
            resolution=(16, 16)
        )
        # Start position: Hovering high above (z=3.5)
        lid.move_to(UP * 3.5)
        # 5. HUD Text Elements (2D Text overlay)
        txt_balanced = Text("Samples Balanced", font_size=24, color=WHITE).to_corner(UL)
        txt_action = Text("Lowering Rotor Lid", font_size=24, color=WHITE).to_corner(UL)
        txt_secure = Text("Ensure Flat Fit", font_size=36, color=YELLOW).to_edge(DOWN)
        # --- ANIMATION SEQUENCE ---
        # Step 1: Establish the Environment (1.5s)
        self.play(FadeIn(centrifuge_group), run_time=1.0)
        self.add_fixed_in_frame_mobjects(txt_balanced)
        self.play(Write(txt_balanced), run_time=0.5)
        # Step 2: Introduce the Lid (1.0s)
        self.play(
            FadeOut(txt_balanced),
            FadeIn(txt_action),
            FadeIn(lid),
            run_time=1.0
        )
        # Step 3: Lowering the Lid (2.5s)
        # Optimized duration to prevent timeout
        target_pos = np.array([0, 0, 0.3])
        self.play(
            lid.animate.move_to(target_pos),
            run_time=2.5,
            rate_func=linear
        )
        # Step 4: Verification (1.5s)
        self.add_fixed_in_frame_mobjects(txt_secure)
        # Visual Emphasis: Create a glowing ring at the seam
        seam_highlight = Circle(radius=2.6, color=YELLOW, stroke_width=6)
        seam_highlight.move_to(np.array([0, 0, 0.25])) 
        self.play(
            FadeOut(txt_action),
            Write(txt_secure),
            Create(seam_highlight),
            lid.animate.set_color(YELLOW), # Flash to YELLOW
            run_time=0.75
        )
        self.play(
            FadeOut(seam_highlight),
            lid.animate.set_color(GREEN), # Return to GREEN
            run_time=0.75
        )
        # Step 5: Clean up (1.0s)
        self.play(
            FadeOut(txt_secure),
            FadeOut(centrifuge_group),
            FadeOut(lid),
            run_time=1.0
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.092
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
