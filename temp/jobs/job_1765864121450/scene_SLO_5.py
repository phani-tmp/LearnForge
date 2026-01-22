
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
        # Create the Noble Gas Atom (Stable, Full Shell)
        # Nucleus
        ng_nucleus = Circle(radius=0.4, color=BLUE, fill_opacity=1)
        ng_label = Text("Ne", font_size=24, color=WHITE).move_to(ng_nucleus.get_center())
        # Shell (Full Octet)
        ng_shell = Circle(radius=1.0, color=BLUE_C)
        ng_electrons = VGroup()
        for i in range(8):
            angle = i * (2 * PI / 8)
            # Using small circles for electrons
            e = Circle(radius=0.12, color=YELLOW, fill_opacity=1)
            e.move_to(ng_shell.point_at_angle(angle))
            ng_electrons.add(e)
        noble_gas = VGroup(ng_nucleus, ng_label, ng_shell, ng_electrons)
        noble_gas.move_to(RIGHT * 1.5)
        # Create the Reactive Atom (Frantic, Missing Electron)
        # Nucleus
        ra_nucleus = Circle(radius=0.35, color=RED, fill_opacity=1)
        ra_label = Text("F", font_size=24, color=WHITE).move_to(ra_nucleus.get_center())
        # Shell (7 electrons, 1 gap)
        ra_shell = Circle(radius=0.9, color=RED_C)
        ra_electrons = VGroup()
        for i in range(7):
            angle = i * (2 * PI / 7)
            e = Circle(radius=0.12, color=WHITE, fill_opacity=1)
            e.move_to(ra_shell.point_at_angle(angle))
            ra_electrons.add(e)
        reactive_atom = VGroup(ra_nucleus, ra_label, ra_shell, ra_electrons)
        reactive_atom.move_to(LEFT * 4)
        # Create Text Label
        inert_text = Text("Chemically Inert", font_size=42, color=YELLOW)
        inert_text.next_to(noble_gas, UP, buff=0.5)
        # SECTION 1: Introduction (0s - 3s)
        # Show Noble Gas calm and stable
        self.play(FadeIn(noble_gas), run_time=1.5)
        self.wait(0.5)
        # Show Reactive atom appearing frantically
        self.play(FadeIn(reactive_atom, shift=RIGHT), run_time=1)
        # SECTION 2: The Attempted Bond (3s - 7s)
        # Reactive atom shakes/rotates to show instability
        self.play(
            Rotate(reactive_atom, angle=PI/4, about_point=reactive_atom.get_center(), rate_func=wiggle),
            run_time=1
        )
        # Reactive atom rushes towards Noble Gas
        # We simulate a "bounce" using rate_func=there_and_back isn't quite right for a bounce off a wall,
        # so we split the movement.
        approach_point = noble_gas.get_left() + LEFT * 1.1 # Stop just before touching
        self.play(
            reactive_atom.animate.move_to(approach_point),
            Rotate(reactive_atom, angle=2*PI, run_time=1.5),
            run_time=1.5,
            rate_func=rush_into
        )
        # The Deflection
        # Noble gas stays firm, maybe a slight shield effect
        shield = Circle(radius=1.3, color=WHITE, stroke_opacity=0.0).move_to(noble_gas.get_center())
        self.play(
            shield.animate.set_stroke(opacity=0.8, width=4).set_color(BLUE_A),
            rate_func=there_and_back,
            run_time=0.5
        )
        # Reactive atom bounces away
        self.play(
            reactive_atom.animate.move_to(LEFT * 5).rotate(PI),
            run_time=1.5,
            rate_func=rush_from
        )
        # SECTION 3: Conclusion (7s - 11.42s)
        # Text appears
        self.play(Write(inert_text), run_time=1.5)
        # Noble gas pulses to show stability
        self.play(
            noble_gas.animate.scale(1.1),
            run_time=0.5
        )
        self.play(
            noble_gas.animate.scale(1/1.1),
            run_time=0.5
        )
        # Final wait to fill time
        self.wait(2.4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.42
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
