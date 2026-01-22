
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
        # INNER LOGIC ONLY
        # Scene: SLO 1: The Biological Inspiration
        # Duration: ~13 seconds
        # 1. Setup the Biological Neuron Geometry
        # We build a stylized geometric neuron using standard shapes (Circles, Lines, RoundedRectangles)
        # to fit the "Clean, geometric" 3b1b style while representing biological parts.
        # --- SOMA (Cell Body) ---
        # Main body with a nucleus
        soma_body = Circle(radius=1.0, color=BLUE).set_fill(BLUE, opacity=0.4)
        soma_nucleus = Circle(radius=0.3, color=WHITE).set_fill(WHITE, opacity=0.9)
        soma_glow = Circle(radius=1.2, color=BLUE_A).set_stroke(width=0).set_fill(BLUE, opacity=0.1)
        soma_group = VGroup(soma_glow, soma_body, soma_nucleus)
        soma_group.move_to(LEFT * 1.5)
        # --- AXON (Transmission Line) ---
        # A long path extending to the right with myelin sheaths
        axon_path = Line(start=soma_group.get_right(), end=soma_group.get_right() + RIGHT * 5, stroke_width=4, color=GREY)
        # Create Myelin Sheaths (insulation) using rounded rectangles
        sheaths = VGroup()
        num_sheaths = 5
        start_x = soma_group.get_right()[0]
        for i in range(num_sheaths):
            sheath = RoundedRectangle(corner_radius=0.1, height=0.4, width=0.7, color=YELLOW)
            sheath.set_fill(YELLOW, opacity=0.3)
            # Position along the axon line
            sheath_x = start_x + 0.6 + (i * 0.9)
            sheath.move_to([sheath_x, soma_group.get_y(), 0])
            sheaths.add(sheath)
        axon_terminals = VGroup()
        # Small branches at the end of the axon
        end_point = axon_path.get_end()
        t1 = Line(end_point, end_point + UR * 0.5, color=GREY)
        t2 = Line(end_point, end_point + DR * 0.5, color=GREY)
        axon_terminals.add(t1, t2)
        axon_group = VGroup(axon_path, sheaths, axon_terminals)
        # --- DENDRITES (Input Receivers) ---
        # Branching lines from the left side of the Soma
        dendrites_group = VGroup()
        # Angles roughly pointing left (90 to 270 degrees)
        dendrite_angles = [100, 130, 160, 200, 230, 260] 
        center = soma_group.get_center()
        for angle in dendrite_angles:
            rad = angle * DEGREES
            # Start slightly inside soma
            start = center + np.array([np.cos(rad), np.sin(rad), 0]) * 0.8
            # End further out
            end = center + np.array([np.cos(rad), np.sin(rad), 0]) * 2.2
            main_branch = Line(start, end, color=TEAL_C, stroke_width=3)
            # Small sub-branches for detail
            sub_end_1 = end + np.array([np.cos(rad + 0.2), np.sin(rad + 0.2), 0]) * 0.5
            sub_end_2 = end + np.array([np.cos(rad - 0.2), np.sin(rad - 0.2), 0]) * 0.5
            sub1 = Line(end, sub_end_1, color=TEAL_C, stroke_width=2)
            sub2 = Line(end, sub_end_2, color=TEAL_C, stroke_width=2)
            dendrites_group.add(main_branch, sub1, sub2)
        # Combine full neuron (Layering: Axon and Dendrites behind Soma)
        neuron = VGroup(axon_group, dendrites_group, soma_group)
        # --- LABELS ---
        label_dendrites = Text("Dendrites", font_size=24, color=TEAL).to_edge(UP).shift(LEFT * 3)
        line_dendrites = Arrow(label_dendrites.get_bottom(), dendrites_group.get_top() + DOWN*0.5, color=TEAL, stroke_width=2)
        label_soma = Text("Soma", font_size=24, color=BLUE).next_to(soma_group, UP, buff=1.0)
        line_soma = Arrow(label_soma.get_bottom(), soma_group.get_top(), color=BLUE, stroke_width=2)
        label_axon = Text("Axon", font_size=24, color=YELLOW).next_to(sheaths, DOWN, buff=1.0)
        line_axon = Arrow(label_axon.get_top(), sheaths.get_bottom(), color=YELLOW, stroke_width=2)
        # Group labels for easy management
        labels_group = VGroup(label_dendrites, line_dendrites, label_soma, line_soma, label_axon, line_axon)
        # 2. Animation Sequence
        # Narration: "To understand deep learning, we start with the human brain."
        self.play(FadeIn(neuron, shift=UP), run_time=2)
        self.wait(1)
        # Narration: "A biological neuron consists of dendrites to receive signals..."
        # Highlight Dendrites
        self.play(
            FadeIn(label_dendrites, shift=DOWN),
            Create(line_dendrites),
            dendrites_group.animate.set_color(GREEN).set_stroke(width=5),
            run_time=1.5
        )
        self.play(dendrites_group.animate.set_color(TEAL_C).set_stroke(width=3), run_time=0.5)
        # Narration: "...a cell body called the soma to process them..."
        # Highlight Soma
        self.play(
            FadeIn(label_soma, shift=DOWN),
            Create(line_soma),
            soma_body.animate.set_fill(BLUE_E, opacity=0.8),
            soma_nucleus.animate.scale(1.2),
            run_time=1.5
        )
        self.play(
            soma_body.animate.set_fill(BLUE, opacity=0.4),
            soma_nucleus.animate.scale(1/1.2),
            run_time=0.5
        )
        # Narration: "...and an axon to transmit the result."
        # Highlight Axon
        self.play(
            FadeIn(label_axon, shift=UP),
            Create(line_axon),
            sheaths.animate.set_color(GOLD).set_fill(GOLD, opacity=0.6),
            run_time=1.5
        )
        # Subtle pulse to finish the scene (representing transmission)
        pulse = Circle(radius=0.1, color=WHITE, fill_opacity=1).move_to(soma_group.get_center())
        self.play(
            MoveAlongPath(pulse, axon_path),
            rate_func=linear,
            run_time=1.5
        )
        self.play(FadeOut(pulse), run_time=0.1)
        # Final hold to reach ~13s
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.052
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
