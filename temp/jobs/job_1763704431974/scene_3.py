
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 3: Depict a Supernova ex", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Scene 3: Supernova and Element Creation
        # 1. Initial State: The collapsing star core
        core = Circle(radius=0.4, color=BLUE, fill_opacity=1)
        core_label = Text("Dense Core", font_size=24, color=WHITE).next_to(core, UP)
        self.play(
            FadeIn(core), 
            Write(core_label), 
            run_time=1
        )
        # 2. The Explosion: Core expands rapidly into a shockwave
        shockwave = Circle(radius=3.5, color=RED, stroke_width=15)
        explosion_text = Text("SUPERNOVA SHOCKWAVE", font_size=36, color=RED).to_edge(UP)
        self.play(
            FadeOut(core_label),
            Transform(core, shockwave), # The core becomes the explosion ring
            Write(explosion_text),
            run_time=1
        )
        # 3. Synthesis: Heavy elements form in the pressure
        gold_atom = Square(side_length=0.8, color=YELLOW, fill_opacity=0.8).move_to(LEFT * 0.5)
        uranium_atom = Square(side_length=0.8, color=GREEN, fill_opacity=0.8).move_to(RIGHT * 0.5)
        gold_text = Text("Gold", font_size=20, color=YELLOW).next_to(gold_atom, DOWN)
        uranium_text = Text("Uranium", font_size=20, color=GREEN).next_to(uranium_atom, DOWN)
        process_text = Text("Heavy Elements Created", font_size=28, color=WHITE).move_to(DOWN * 2)
        self.play(
            FadeIn(gold_atom), Write(gold_text),
            FadeIn(uranium_atom), Write(uranium_text),
            Write(process_text),
            run_time=2
        )
        # 4. Scattering: Elements are pushed out into the cosmos
        # Arrows indicate movement
        arrow_g = Arrow(start=LEFT, end=LEFT*3, color=YELLOW)
        arrow_u = Arrow(start=RIGHT, end=RIGHT*3, color=GREEN)
        self.play(
            Create(arrow_g),
            Create(arrow_u),
            gold_atom.animate.move_to(LEFT * 3.5 + UP),
            gold_text.animate.move_to(LEFT * 3.5 + UP * 0.5),
            uranium_atom.animate.move_to(RIGHT * 3.5 + DOWN),
            uranium_text.animate.move_to(RIGHT * 3.5 + DOWN * 0.5),
            FadeOut(core), # Fades out the shockwave ring
            FadeOut(explosion_text),
            FadeOut(process_text),
            run_time=2
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
