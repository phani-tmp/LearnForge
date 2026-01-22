
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Demonstrate the accretion proc", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: The Sun forming in the center
        sun = Circle(radius=1.0, color=YELLOW, fill_opacity=1)
        sun_glow = Circle(radius=1.2, color=YELLOW, fill_opacity=0.3)
        sun_label = Text("Sun", font_size=32, color=YELLOW).next_to(sun, UP)
        # Setup: Dust particles (Solar Nebula) scattered around
        dust_particles = VGroup()
        # Manually creating a scatter of particles to avoid complex imports
        offsets = [
            [2.5, 0.5, 0], [3.0, -0.5, 0], [3.5, 0.2, 0], [2.8, 1.0, 0],
            [3.2, -1.2, 0], [4.0, 0.0, 0], [3.8, 0.8, 0], [2.2, -0.8, 0],
            [3.5, -0.5, 0], [2.9, 0.6, 0], [3.3, -0.2, 0], [3.7, 0.5, 0]
        ]
        for pos in offsets:
            particle = Circle(radius=0.05, color=WHITE, fill_opacity=0.8)
            particle.move_to(pos)
            dust_particles.add(particle)
        title = Text("Solar Nebula Accretion", font_size=40, color=WHITE).to_edge(UP)
        # Setup: The resulting Protoplanet Earth
        earth = Circle(radius=0.5, color=BLUE, fill_opacity=1).move_to([3.2, 0, 0])
        earth_label = Text("Protoplanet Earth", font_size=24, color=BLUE).next_to(earth, DOWN)
        # Animation Phase 1: Formation of Sun and Nebula (2.5 seconds)
        self.play(
            Write(title),
            FadeIn(sun),
            FadeIn(sun_glow),
            Write(sun_label),
            Create(dust_particles),
            run_time=2.5
        )
        # Animation Phase 2: Accretion - Dust coalescing (2.5 seconds)
        # Particles move together to form the planet mass
        self.play(
            dust_particles.animate.arrange_in_grid(rows=3, buff=0.05).move_to(earth.get_center()),
            title.animate.become(Text("Coalescence", font_size=40, color=WHITE).to_edge(UP)),
            run_time=2.5
        )
        # Animation Phase 3: Formation of Earth (2 seconds)
        # Transform the clump of dust into the blue planet
        self.play(
            Transform(dust_particles, earth),
            Write(earth_label),
            run_time=2.0
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
