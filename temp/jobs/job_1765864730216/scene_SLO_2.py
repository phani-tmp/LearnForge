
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
        # Import numpy for geometry calculations (standard in Manim)
                # --- SCENE SETUP ---
                # 1. Define the Biological Neuron Structure
                soma_center = LEFT * 2
                # Soma (Cell Body)
                soma = Circle(radius=0.9, color=BLUE, fill_opacity=0.5, stroke_width=4).move_to(soma_center)
                nucleus = Circle(radius=0.3, color=WHITE, fill_opacity=0.8).move_to(soma_center)
                # Dendrites: Create lines radiating inward from the left
                dendrites = VGroup()
                dendrite_paths = [] # Store lines to use as paths for pulses
                dendrite_angles = [110, 130, 150, 170, 190, 210, 230, 250]
                for angle in dendrite_angles:
                    rad = angle * PI / 180
                    # Start on soma surface
                    inner_point = soma.point_at_angle(rad)
                    # End further out
                    outer_point = inner_point + np.array([np.cos(rad), np.sin(rad), 0]) * 1.8
                    # Line defined from Outer -> Inner for the pulse direction
                    d_line = Line(outer_point, inner_point, color=BLUE_A, stroke_width=4)
                    dendrites.add(d_line)
                    dendrite_paths.append(d_line)
                # Axon: Long structure extending to the right
                axon_start = soma.get_right()
                axon_end = RIGHT * 5
                axon_line = Line(axon_start, axon_end, color=BLUE_E, stroke_width=10)
                # Myelin Sheaths: Geometric blocks along the axon
                myelin_sheaths = VGroup()
                num_segments = 6
                segment_len = (axon_end[0] - axon_start[0]) / num_segments
                for i in range(num_segments):
                    # Calculate segment bounds with small gaps
                    seg_x_start = axon_start[0] + i * segment_len + 0.15
                    seg_x_end = axon_start[0] + (i + 1) * segment_len - 0.15
                    if seg_x_end > seg_x_start:
                        width = seg_x_end - seg_x_start
                        rect = Rectangle(width=width, height=0.5, color=TEAL, fill_opacity=0.4)
                        rect.move_to([ (seg_x_start + seg_x_end)/2, axon_start[1], 0 ])
                        myelin_sheaths.add(rect)
                # Labels
                label_soma = Text("Soma", font_size=20, color=BLUE).next_to(soma, UP)
                label_dendrites = Text("Dendrites", font_size=20, color=BLUE_A).next_to(dendrites, UP).shift(LEFT)
                label_axon = Text("Axon", font_size=20, color=TEAL).next_to(myelin_sheaths, UP)
                neuron_group = VGroup(dendrites, axon_line, myelin_sheaths, soma, nucleus)
                # --- ANIMATION SEQUENCE ---
                # 0. Intro: Fade in structure (1.5s)
                self.play(
                    FadeIn(neuron_group),
                    Write(label_soma),
                    Write(label_dendrites),
                    Write(label_axon),
                    run_time=1.5
                )
                self.wait(0.5)
                # 1. Incoming Signals: Pulses travel down dendrites (3.0s)
                # "Functionally, the neuron operates on a threshold..."
                input_pulses = VGroup()
                pulse_animations = []
                for path in dendrite_paths:
                    pulse = Dot(color=YELLOW, radius=0.08)
                    pulse.move_to(path.get_start())
                    input_pulses.add(pulse)
                    # Move along path from outer tip to soma
                    pulse_animations.append(MoveAlongPath(pulse, path, rate_func=linear, run_time=3.0))
                self.play(*pulse_animations)
                # Pulses disappear into the soma
                self.remove(input_pulses)
                # 2. Accumulation: Soma glows (2.0s)
                # "If the incoming electrical signals... are strong enough..."
                glowing_soma = soma.copy().set_fill(YELLOW, opacity=0.9).set_stroke(YELLOW, width=6)
                threshold_text = Text("Threshold Reached", font_size=28, color=YELLOW).next_to(soma, DOWN)
                self.play(
                    Transform(soma, glowing_soma),
                    FadeIn(threshold_text),
                    run_time=1.5
                )
                self.wait(0.5)
                # 3. Firing: Action Potential down the Axon (2.0s)
                # "...the neuron 'fires' an impulse down the axon..."
                action_pulse = Dot(color=RED, radius=0.15).move_to(axon_line.get_start())
                # Add a trail to the pulse
                trace = TracedPath(action_pulse.get_center, stroke_color=RED, stroke_width=5, dissipating_time=0.4)
                self.add(trace, action_pulse)
                self.play(
                    MoveAlongPath(action_pulse, axon_line),
                    run_time=1.5,
                    rate_func=rush_from # Starts slow, accelerates
                )
                # Flash at the end of the axon
                terminal_flash = Circle(radius=0.6, color=RED, fill_opacity=0.8).move_to(axon_line.get_end())
                self.play(
                    FadeIn(terminal_flash, run_time=0.1),
                    FadeOut(action_pulse),
                    FadeOut(trace)
                )
                self.play(FadeOut(terminal_flash, run_time=0.4))
                # 4. Reset/Refractory Period (2.5s)
                # Neuron returns to resting state
                self.play(
                    soma.animate.set_fill(BLUE, opacity=0.5).set_stroke(BLUE, width=4),
                    FadeOut(threshold_text),
                    run_time=2.0
                )
                self.wait(1.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.02
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
