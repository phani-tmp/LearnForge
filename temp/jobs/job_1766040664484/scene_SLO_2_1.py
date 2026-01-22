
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
        # Scene Logic
        # ---------------------------------------------------------
        # 1. Setup the Centrifuge Rotor Geometry
        rotor_radius = 3.0
        slot_ring_radius = 2.5
        num_slots = 24
        rotor_color = GREY_C
        slot_color = GREY_A
        # Main body of the rotor
        rotor_body = Circle(radius=rotor_radius, color=rotor_color)
        rotor_body.set_fill(color=BLACK, opacity=0.8)  # Dark interior for high contrast
        rotor_body.set_stroke(width=4)
        # Central hub
        hub = Circle(radius=0.5, color=WHITE)
        hub.set_fill(GREY_E, opacity=1)
        hub_dot = Dot(color=RED, radius=0.05) # Center point
        # Generate 24 slots radially
        slots = VGroup()
        for i in range(num_slots):
            angle = i * (360 / num_slots) * DEGREES
            # Polar coordinates for slot position
            x_pos = slot_ring_radius * np.cos(angle)
            y_pos = slot_ring_radius * np.sin(angle)
            slot = Circle(radius=0.15, color=slot_color, stroke_width=2)
            slot.move_to([x_pos, y_pos, 0])
            slots.add(slot)
        centrifuge_group = VGroup(rotor_body, slots, hub, hub_dot)
        # 2. Setup Sample Tubes (Imbalanced placement: Slots 1, 2, and 5)
        # Using indices 0, 1, and 4 to represent visual slots 1, 2, 5
        tube_indices = [0, 1, 4] 
        tubes = VGroup()
        for idx in tube_indices:
            # Create tube
            t = Circle(radius=0.12, color=BLUE, fill_opacity=1)
            # Move to the specific slot location
            t.move_to(slots[idx].get_center())
            tubes.add(t)
        # 3. Setup Error Visualization
        error_text = Text("Err 01", font="Arial", weight=BOLD, color=RED).scale(1.5)
        error_text.move_to(ORIGIN)
        # Create a background box for text readability over the hub
        text_bg = Rectangle(width=error_text.width + 0.4, height=error_text.height + 0.2, color=BLACK, fill_opacity=0.9)
        text_bg.set_stroke(RED, width=2)
        error_label = VGroup(text_bg, error_text)
        # 4. Setup Force Vectors (Uneven forces)
        force_arrows = VGroup()
        for t in tubes:
            # Vector direction from center (ORIGIN) to tube
            direction = t.get_center() - ORIGIN
            unit_vector = direction / np.linalg.norm(direction)
            # Arrow pointing outward
            arrow = Arrow(
                start=t.get_center(), 
                end=t.get_center() + unit_vector * 1.2, 
                color=RED, 
                buff=0,
                stroke_width=6,
                max_tip_length_to_length_ratio=0.3
            )
            force_arrows.add(arrow)
        # Animation Sequence (Total ~14.156s)
        # ---------------------------------------------------------
        # T=0.0s: Fade in the centrifuge rotor
        self.play(
            DrawBorderThenFill(rotor_body),
            Create(slots),
            FadeIn(hub),
            run_time=2.0
        )
        # T=2.0s: Narr: "When your centrifuge flags an 'Err 01'..."
        # Place the tubes in the non-symmetrical slots
        self.play(
            FadeIn(tubes, scale=0.5),
            run_time=1.5
        )
        self.wait(0.5)
        # T=4.0s: Narr: "...it is detecting a dangerous physical imbalance."
        # Trigger the error state
        # Flash the tubes red to indicate they are the problem
        self.play(
            tubes.animate.set_color(RED),
            run_time=0.5
        )
        # Pulse effect on the tubes
        self.play(
            Indicate(tubes, color=RED, scale_factor=1.5),
            run_time=1.0
        )
        # T=5.5s: Show the Error Text overlay
        self.play(
            FadeIn(error_label, shift=UP * 0.2),
            hub.animate.set_opacity(0), # Hide hub to make text clear
            hub_dot.animate.set_opacity(0),
            run_time=1.0
        )
        # T=6.5s: Narr: "This typically occurs when sample tubes are placed randomly..."
        # Highlight the random clustering
        cluster_arc = Arc(
            radius=slot_ring_radius + 0.4,
            start_angle=-10 * DEGREES,
            angle=80 * DEGREES,
            color=YELLOW,
            stroke_width=6
        )
        self.play(Create(cluster_arc), run_time=1.5)
        self.wait(1.0)
        # T=9.0s: Narr: "...creating uneven centrifugal forces."
        # Visualize the forces
        # First, remove the text to clear the view
        self.play(
            FadeOut(error_label),
            FadeOut(cluster_arc),
            hub.animate.set_opacity(1),
            run_time=1.0
        )
        # Draw arrows shooting out
        self.play(GrowArrow(force_arrows[0]), run_time=0.5)
        self.play(GrowArrow(force_arrows[1]), run_time=0.5)
        self.play(GrowArrow(force_arrows[2]), run_time=0.5)
        # Show the net imbalance (imaginary vector sum visualization)
        # Just visually showing they are all on one side
        net_force_text = Text("Uneven Force", font_size=24, color=RED)
        net_force_text.next_to(force_arrows, RIGHT)
        self.play(
            force_arrows.animate.scale(1.2),
            Write(net_force_text),
            run_time=1.5
        )
        # Final hold to reach 14.156s
        self.wait(1.156)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.156
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
