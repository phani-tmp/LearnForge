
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
        # Scene 2: The Peek-a-Boo Surprise - Part 3
        # Narration: "But the moment you open your eyes and shout 'Peek-a-boo!', the magic cloud disappears instantly. 
        # The kitten stops being everywhere at once and pops up in just one single place."
        # --- ASSETS GENERATION ---
        # 1. The Chair (Geometric primitives)
        # A simple side-view or slight perspective chair
        chair_color = GREY
        seat = Rectangle(width=1.5, height=0.2, color=chair_color, fill_opacity=1, fill_color=chair_color).shift(DOWN * 0.5)
        back_rest = Rectangle(width=0.2, height=1.8, color=chair_color, fill_opacity=1, fill_color=chair_color).next_to(seat, UP, aligned_edge=LEFT, buff=0)
        leg_front = Rectangle(width=0.2, height=1.5, color=chair_color, fill_opacity=1, fill_color=chair_color).next_to(seat, DOWN, aligned_edge=RIGHT, buff=0)
        leg_back = Rectangle(width=0.2, height=1.5, color=chair_color, fill_opacity=1, fill_color=chair_color).next_to(seat, DOWN, aligned_edge=LEFT, buff=0)
        chair = VGroup(leg_front, leg_back, seat, back_rest).move_to(ORIGIN).shift(DOWN * 0.5)
        # 2. Helper function to create a Kitten
        def create_kitten(color=YELLOW, opacity=1.0):
            # Body
            body = Ellipse(width=0.9, height=0.7, color=color, fill_opacity=opacity).set_stroke(width=0)
            # Head
            head = Circle(radius=0.35, color=color, fill_opacity=opacity).set_stroke(width=0).next_to(body, UP, buff=-0.2).shift(LEFT * 0.1)
            # Ears
            ear_l = Triangle(color=color, fill_opacity=opacity).set_stroke(width=0).scale(0.2).next_to(head, UL, buff=-0.1).rotate(PI/6)
            ear_r = Triangle(color=color, fill_opacity=opacity).set_stroke(width=0).scale(0.2).next_to(head, UR, buff=-0.1).rotate(-PI/6)
            # Tail
            tail = Arc(radius=0.3, start_angle=PI, angle=-PI/2, color=color).set_stroke(width=4).next_to(body, RIGHT, buff=-0.1).shift(DOWN*0.1)
            kitten = VGroup(tail, body, head, ear_l, ear_r)
            return kitten
        # 3. The Superposition Elements (Cloud & Ghosts)
        # Create a 'cloud' of probability
        cloud_particles = VGroup()
        for _ in range(20):
            radius = np.random.uniform(0.2, 0.6)
            opacity = np.random.uniform(0.1, 0.3)
            particle = Circle(radius=radius, color=BLUE_D, fill_opacity=opacity).set_stroke(width=0)
            # Random position around the chair
            offset = np.array([np.random.uniform(-1.5, 1.5), np.random.uniform(-0.5, 2.0), 0])
            particle.move_to(chair.get_center() + offset)
            cloud_particles.add(particle)
        # Create 'Ghost' Kittens (semi-transparent, various positions)
        ghost_positions = [UP + LEFT, UP + RIGHT * 0.5, UP * 1.5 + LEFT * 0.2]
        ghost_kittens = VGroup()
        for pos in ghost_positions:
            ghost = create_kitten(color=BLUE_A, opacity=0.25)
            ghost.move_to(chair.get_center() + pos)
            ghost_kittens.add(ghost)
        superposition_group = VGroup(cloud_particles, ghost_kittens)
        # 4. The Real Kitten (Collapsed State)
        real_kitten = create_kitten(color=YELLOW, opacity=1.0)
        # Sitting on the seat
        real_kitten.move_to(seat.get_top() + UP * 0.35)
        # 5. Text Elements
        peek_text = Text("Peek-a-boo!", font_size=60, color=WHITE).to_edge(UP, buff=1.0)
        meow_text = Text("Meow!", font_size=36, color=YELLOW).next_to(real_kitten, UR)
        # --- ANIMATION SEQUENCE ---
        # Initial State: Chair with Probability Cloud and Ghost Kittens
        self.add(chair, superposition_group)
        self.wait(1)
        # Narration: "But the moment you open your eyes and shout 'Peek-a-boo!'..."
        # Action: Text appears abruptly, resembling the shout/observation
        self.play(
            Write(peek_text),
            run_time=0.8
        )
        self.wait(0.5)
        # Narration: "...the magic cloud disappears instantly."
        # Action: Wave function collapse. 
        # Instant switch: Remove cloud/ghosts, Add real kitten, Flash effect.
        self.remove(superposition_group)
        self.add(real_kitten)
        # Visual flair for the collapse (Flash)
        self.play(
            Flash(real_kitten.get_center(), color=YELLOW, line_length=0.3, num_lines=12, flash_radius=1.0),
            run_time=0.5
        )
        # Narration: "The kitten stops being everywhere at once..."
        # Action: Emphasize the single kitten.
        self.play(
            real_kitten.animate.scale(1.1),
            run_time=0.5
        )
        self.play(
            real_kitten.animate.scale(1/1.1),
            run_time=0.5
        )
        # Narration: "...and pops up in just one single place."
        # Action: Kitten 'meows' to confirm it's real and solid.
        self.play(
            FadeIn(meow_text, shift=UP * 0.2),
            Wiggle(real_kitten, scale_value=1.05, rotation_angle=0.05 * TAU),
            run_time=1.5
        )
        self.wait(2)
        # Cleanup phase to fill time and transition out
        self.play(
            FadeOut(peek_text),
            FadeOut(meow_text),
            run_time=1.0
        )
        # Final still moment
        self.wait(3.98) # Adjusting to meet ~11.78s total
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.78
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
