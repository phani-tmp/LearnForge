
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
                # Scene setup variables
        bh_radius = 6
        bh_center = 8 * LEFT
        horizon_x = bh_center[0] + bh_radius  # The x-coordinate of the edge (-2)
        # 1. Create the Black Hole (The Pit)
        # A large circle shifted left to simulate a "close up" on the curvature
        black_hole = Circle(radius=bh_radius, color=BLACK, fill_opacity=1)
        black_hole.move_to(bh_center)
        # 2. Create the Event Horizon (The Glowing Boundary)
        # We use a VGroup to create a glowing effect with stacked arcs
        horizon_glow = VGroup()
        for i in range(5):
            arc = Arc(
                radius=bh_radius,
                start_angle=-PI/3,
                angle=2*PI/3,
                arc_center=bh_center,
                color=TEAL,
                stroke_width=(5 - i) * 3,
                stroke_opacity=0.3
            )
            horizon_glow.add(arc)
        # Main sharp line
        horizon_line = Arc(
            radius=bh_radius,
            start_angle=-PI/3,
            angle=2*PI/3,
            arc_center=bh_center,
            color=WHITE,
            stroke_width=2
        )
        event_horizon_group = VGroup(black_hole, horizon_glow, horizon_line)
        # 3. Labels
        label_text = Text("Event Horizon", font_size=24, color=TEAL).next_to(horizon_line, UR, buff=0.5)
        label_arrow = Arrow(start=label_text.get_bottom(), end=horizon_line.point_from_proportion(0.5), color=TEAL, buff=0.1)
        # 4. Particles System
        # Create a swarm of particles that will flow into the hole
        particles = VGroup()
        for _ in range(30):
            p = Dot(radius=0.05, color=YELLOW)
            # Random start positions on the right side
            start_x = np.random.uniform(0, 7)
            start_y = np.random.uniform(-3, 3)
            p.move_to(np.array([start_x, start_y, 0]))
            particles.add(p)
        # Define update function for particles
        # They move left towards the black hole center. 
        # Once they cross the horizon (x < -2), they fade out.
        def particle_updater(mob, dt):
            # Move towards the center of the black hole
            direction = bh_center - mob.get_center()
            norm = np.linalg.norm(direction)
            if norm > 0:
                velocity = 2.5 * direction / norm  # Constant speed
                mob.shift(velocity * dt)
            # Check boundary crossing
            # Calculate distance to center
            dist = np.linalg.norm(mob.get_center() - bh_center)
            # If inside radius (plus a small buffer for visual crossing), fade opacity
            if dist < bh_radius:
                mob.set_opacity(0)
            else:
                mob.set_opacity(1)
            # Reset if too deep or invisible to loop the effect
            if dist < bh_radius - 1:
                new_y = np.random.uniform(-3, 3)
                mob.move_to(np.array([7, new_y, 0]))
                mob.set_opacity(1)
        # 5. Physics Equation
        equation = MathTex(r"v_{esc} > c", color=RED, font_size=48)
        equation.next_to(label_text, DOWN, buff=0.5)
        equation_label = Text("Escape Impossible", font_size=20, color=RED).next_to(equation, DOWN, buff=0.2)
        math_group = VGroup(equation, equation_label)
        # --- ANIMATION SEQUENCE (Total ~13.7s) ---
        # T=0.0s: Fade in the void and the horizon
        self.play(
            FadeIn(black_hole),
            Create(horizon_glow),
            Create(horizon_line),
            run_time=2,
            rate_func=smooth
        )
        # T=2.0s: Label the horizon ("The boundary of this pit...")
        self.play(
            Write(label_text),
            Create(label_arrow),
            run_time=2,
            rate_func=smooth
        )
        # T=4.0s: Activate particles ("Once light or matter crosses...")
        # Attach updater to start movement
        for p in particles:
            p.add_updater(particle_updater)
        self.add(particles)
        self.wait(4) 
        # T=8.0s: Show the math ("escape velocity exceeds speed of light...")
        self.play(
            FadeIn(math_group, shift=LEFT),
            run_time=2,
            rate_func=smooth
        )
        # T=10.0s: Highlight the "Point of No Return"
        # Pulse the horizon line and equation
        self.play(
            horizon_line.animate.set_color(RED),
            Indicate(equation, color=RED, scale_factor=1.2),
            run_time=1.5,
            rate_func=linear
        )
        # T=11.5s: Continue flow until end
        self.wait(2.248)
        # Cleanup updaters before exit (good practice)
        for p in particles:
            p.remove_updater(particle_updater)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.748
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
