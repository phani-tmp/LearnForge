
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
        # 1. Setup the Scene Elements (Geometric Construction)
        # Rotor Geometry
        rotor_radius = 2.8
        slot_radius = 0.2
        num_slots = 24
        rotor_color = GREY_C
        # Main Rotor Body
        rotor_body = Circle(radius=rotor_radius, color=WHITE, stroke_width=4)
        rotor_fill = Circle(radius=rotor_radius, color=GREY_E, fill_opacity=0.5)
        center_hub = Circle(radius=0.4, color=GREY_A, fill_opacity=1)
        center_bolt = Dot(color=BLACK, radius=0.1)
        # Generate Slots radially
        slots = VGroup()
        for i in range(num_slots):
            # Calculate angle: Start at UP (90 degrees / PI/2) and go clockwise
            angle = (PI / 2) - (i * (2 * PI / num_slots))
            # Position: r * [cos(theta), sin(theta), 0]
            # Placing slots slightly inside the outer rim
            pos = (rotor_radius - 0.5) * np.array([np.cos(angle), np.sin(angle), 0])
            slot = Circle(radius=slot_radius, color=GREY_B, stroke_width=2)
            slot.move_to(pos)
            slots.add(slot)
        # Group the centrifuge structure
        centrifuge = VGroup(rotor_fill, rotor_body, slots, center_hub, center_bolt)
        # Create Test Tubes (The "Rookie Mistake" Placement)
        # Placing them at indices 0, 1, and 5 (highly asymmetrical/clumped)
        tube_indices = [0, 1, 5]
        tubes = VGroup()
        for idx in tube_indices:
            # Create a filled circle representing the tube top
            tube = Circle(radius=slot_radius - 0.05, color=BLUE, fill_opacity=0.9, stroke_width=0)
            tube.move_to(slots[idx].get_center())
            tubes.add(tube)
        # Error Text
        error_text = Text("Err 01", font="Arial", color=RED, weight=BOLD).scale(2.5)
        error_text.set_stroke(color=BLACK, width=5, opacity=0.8) # Outline for contrast
        error_text.move_to(ORIGIN)
        # 2. Animation Sequence (Total ~12.86s)
        # A. Intro: Show the Equipment (0s - 3s)
        # "Stop right there! If you are seeing 'Error 01'..."
        self.play(
            DrawBorderThenFill(centrifuge),
            run_time=2.5
        )
        self.wait(0.5)
        # B. The Mistake: Tubes appear randomly (3s - 6s)
        # "...you are about to wreck the lab equipment."
        self.play(
            FadeIn(tubes, scale=0.5),
            run_time=1.5
        )
        self.wait(1.5)
        # C. The Warning: Turn Red and Show Error (6s - 9s)
        # "Randomly shoving three tubes into the rotor slots like this..."
        self.play(
            tubes.animate.set_color(RED),
            run_time=0.5
        )
        # Flash the error text
        self.play(
            FadeIn(error_text),
            run_time=0.2
        )
        self.play(
            Flash(error_text, color=RED, line_length=0.5),
            run_time=0.8
        )
        self.wait(1.5)
        # D. The Consequence: Vibration/Shake (9s - 12.86s)
        # "...is a rookie mistake that causes dangerous vibrations."
        # Create a group of everything to shake it
        full_assembly = VGroup(centrifuge, tubes, error_text)
        # Simulate vibration by rapidly shifting the group
        # We use a loop of small random shifts
        for _ in range(12): # Rapid shaking loop (~3.8s total with smoothing)
            offset = np.random.uniform(-0.08, 0.08, 3) # Random small vector
            self.play(
                full_assembly.animate.shift(offset),
                rate_func=linear,
                run_time=0.1
            )
            # Return to roughly center to keep it contained
            self.play(
                full_assembly.animate.move_to(ORIGIN + (offset * -0.5)),
                rate_func=linear,
                run_time=0.1
            )
        # Final resolve (centering)
        self.play(full_assembly.animate.move_to(ORIGIN), run_time=0.46)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.86
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
