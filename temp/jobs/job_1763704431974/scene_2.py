
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 2: Illustrate Stellar Nu", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Star Core background
        star_core = Circle(radius=2.5, color=YELLOW, fill_opacity=0.1)
        core_label = Text("Star Core", font_size=24, color=YELLOW).next_to(star_core, UP)
        # Phase 1: Hydrogen Atoms (Blue)
        h1 = Circle(radius=0.4, color=BLUE, fill_opacity=0.8).move_to(LEFT * 1.5)
        t1 = Text("H", font_size=24, color=WHITE).move_to(h1)
        h2 = Circle(radius=0.4, color=BLUE, fill_opacity=0.8).move_to(RIGHT * 1.5)
        t2 = Text("H", font_size=24, color=WHITE).move_to(h2)
        atoms_group = VGroup(h1, t1, h2, t2)
        # Phase 2: Helium Atom (Green)
        he = Circle(radius=0.6, color=GREEN, fill_opacity=0.8)
        he_t = Text("He", font_size=32, color=WHITE).move_to(he)
        helium_group = VGroup(he, he_t)
        # Phase 3: Iron Atom (Red)
        fe = Circle(radius=0.9, color=RED, fill_opacity=0.8)
        fe_t = Text("Iron", font_size=32, color=WHITE).move_to(fe)
        iron_group = VGroup(fe, fe_t)
        # Pressure visualization
        arrow_l = Arrow(start=LEFT * 3.5, end=LEFT * 0.8, color=RED)
        arrow_r = Arrow(start=RIGHT * 3.5, end=RIGHT * 0.8, color=RED)
        pressure_arrows = VGroup(arrow_l, arrow_r)
        # Explanatory text
        txt_pressure = Text("Heat & Pressure", font_size=32, color=WHITE).next_to(star_core, DOWN)
        txt_fusion = Text("Fuses Elements", font_size=32, color=GREEN).next_to(star_core, DOWN)
        txt_final = Text("Up to Iron", font_size=32, color=RED).next_to(star_core, DOWN)
        # Animation Sequence (approx 7 seconds)
        # 1. Intro Core and Hydrogen (1.5s)
        self.play(
            Create(star_core), 
            Write(core_label), 
            FadeIn(atoms_group), 
            run_time=1.5
        )
        # 2. Apply Pressure and Fuse H -> He (2s)
        self.play(
            FadeIn(pressure_arrows),
            Write(txt_pressure),
            h1.animate.move_to(ORIGIN), t1.animate.move_to(ORIGIN),
            h2.animate.move_to(ORIGIN), t2.animate.move_to(ORIGIN),
            run_time=1.5
        )
        self.play(
            Transform(atoms_group, helium_group),
            Transform(txt_pressure, txt_fusion),
            FadeOut(pressure_arrows),
            run_time=0.5
        )
        # 3. Evolve He -> Iron (2.5s)
        self.play(
            Transform(atoms_group, iron_group),
            Transform(txt_pressure, txt_final),
            run_time=2.0
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
