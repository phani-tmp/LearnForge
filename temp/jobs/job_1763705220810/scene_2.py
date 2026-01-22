
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Illustrate the cooling of the ", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Phase: The Hot Big Bang (Red Chaos)
        title = Text("Hot Universe", color=RED, font_size=40).to_edge(UP)
        particles = VGroup(*[
            Circle(radius=0.15, color=RED, fill_opacity=1).move_to([
                (i % 5 - 2) * 1.5 + (j % 2) * 0.5, 
                (i // 5 - 1) * 1.0, 
                0
            ]) 
            for i, j in enumerate(range(15))
        ])
        # Animate initial heat
        self.play(Write(title), FadeIn(particles), run_time=1.5)
        # 2. Phase: Cooling & Subatomic Particles (Blue)
        cool_title = Text("Cooling...", color=BLUE, font_size=40).to_edge(UP)
        # Particles turn blue and shrink (subatomic formation)
        self.play(
            Transform(title, cool_title),
            particles.animate.set_color(BLUE).scale(0.8),
            run_time=1.5
        )
        # 3. Phase: Atoms Form (Green Shells)
        atom_title = Text("Atoms Form", color=GREEN, font_size=40).to_edge(UP)
        # Create electron shells around particles
        shells = VGroup(*[
            Circle(radius=0.3, color=GREEN, stroke_width=2).move_to(p.get_center())
            for p in particles
        ])
        self.play(
            Transform(title, atom_title),
            Create(shells),
            run_time=1.5
        )
        # 4. Phase: Gravity & First Stars (Yellow)
        star_title = Text("First Stars Born", color=YELLOW, font_size=40).to_edge(UP)
        # All atoms collapse into a center point to form a star
        star = Circle(radius=1.5, color=YELLOW, fill_opacity=1)
        rays = VGroup(*[
            Line(start=star.get_center(), end=star.get_center() + np.array([np.cos(a), np.sin(a), 0])*2.5, color=YELLOW)
            for a in np.linspace(0, 6.28, 8, endpoint=False)
        ])
        # Collapse animation
        self.play(
            Transform(title, star_title),
            Transform(VGroup(particles, shells), star),
            FadeIn(rays),
            run_time=2.0
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
