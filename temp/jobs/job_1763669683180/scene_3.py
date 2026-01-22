
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 3: Illustrate the princi", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Scene 3: Equal Magnitude, Opposite Direction (Rocket Launch)
        # 1. Setup the environment and rocket shape
        ground = Line(start=LEFT * 7, end=RIGHT * 7, color=WHITE).shift(DOWN * 3)
        # Constructing a simple rocket using allowed shapes
        rocket_body = Rectangle(width=1.2, height=2.5, color=BLUE, fill_opacity=1)
        rocket_window = Circle(radius=0.3, color=WHITE, fill_opacity=0.2).shift(UP * 0.5)
        rocket = VGroup(rocket_body, rocket_window).next_to(ground, UP, buff=0)
        # 2. Create Force Vectors (Arrows)
        # Upward Thrust (Green)
        thrust_arrow = Arrow(
            start=rocket.get_center(), 
            end=rocket.get_center() + UP * 3, 
            color=GREEN, 
            buff=0,
            stroke_width=6
        )
        thrust_text = Text("Thrust (Reaction)", color=GREEN, font_size=24).next_to(thrust_arrow, RIGHT)
        # Downward Exhaust Force (Red)
        exhaust_arrow = Arrow(
            start=rocket.get_center(), 
            end=rocket.get_center() + DOWN * 3, 
            color=RED, 
            buff=0,
            stroke_width=6
        )
        exhaust_text = Text("Exhaust (Action)", color=RED, font_size=24).next_to(exhaust_arrow, RIGHT)
        # 3. Create Exhaust Plume (Yellow Circles)
        # Initial state: small circles at rocket base
        exhaust_particles = VGroup()
        for i in range(5):
            particle = Circle(radius=0.15, color=YELLOW, fill_opacity=0.8)
            particle.move_to(rocket.get_bottom())
            exhaust_particles.add(particle)
        # 4. Animation Sequence
        # Phase 1: Introduction (2 seconds)
        self.play(Create(ground), FadeIn(rocket))
        self.wait(0.5)
        # Phase 2: Force Vectors appearing (2 seconds)
        # Illustrates "Equal Magnitude" by appearing simultaneously with equal length
        self.play(
            Create(thrust_arrow),
            Create(exhaust_arrow),
            Write(thrust_text),
            Write(exhaust_text),
            run_time=1.5
        )
        # Phase 3: The Launch (3 seconds)
        # Illustrates "Opposite Direction" - Rocket goes UP, Exhaust goes DOWN
        # We use a Transform to move the particles to their final state (spread out and down)
        final_particles = VGroup()
        for i in range(5):
            # Target state for particles: moved down and spread out horizontally
            p_target = Circle(radius=0.1, color=YELLOW, fill_opacity=0)
            p_target.move_to(rocket.get_bottom() + DOWN * 3 + RIGHT * (i - 2))
            final_particles.add(p_target)
        self.play(
            # Rocket and attached vectors move UP
            rocket.animate.shift(UP * 3.5),
            thrust_arrow.animate.shift(UP * 3.5),
            thrust_text.animate.shift(UP * 3.5),
            exhaust_arrow.animate.shift(UP * 3.5),
            exhaust_text.animate.shift(UP * 3.5),
            # Exhaust particles move DOWN and fade
            Transform(exhaust_particles, final_particles),
            run_time=3.5,
            rate_func=linear
        )
        self.wait(0.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
