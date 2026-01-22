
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
                # Scene 3: Balancing the Workload - Auxiliary-Loss-Free Strategy - Part 4
        # Duration: Approx 26.5 seconds
        # 1. Setup Expert Node (Right side)
        expert_node = Square(side_length=3.0, color=TEAL, fill_opacity=0.2)
        expert_node.shift(RIGHT * 3)
        expert_label = Text("Expert Node", font_size=24, color=TEAL).next_to(expert_node, UP)
        # 2. Setup Data Token (The "Pure" Data)
        token_radius = 0.5
        token_circle = Circle(radius=token_radius, color=BLUE, fill_opacity=0.8)
        token_text = MathTex(r"S", color=WHITE).scale(1.2) # S for Score/Signal
        token_group = VGroup(token_circle, token_text)
        # 3. Setup Bias Layer (The "Artificial Nudge")
        # Represented as a shell around the token
        bias_ring = Annulus(
            inner_radius=token_radius + 0.05, 
            outer_radius=token_radius + 0.25, 
            color=YELLOW, 
            fill_opacity=0.6
        )
        bias_text = MathTex(r"+B", color=YELLOW).scale(0.8).next_to(bias_ring, UP, buff=0.1)
        bias_group = VGroup(bias_ring, bias_text)
        # 4. Combine into the "Routing Packet"
        packet = VGroup(token_group, bias_group)
        packet.move_to(LEFT * 5)
        # 5. Path
        path_line = Line(start=LEFT * 6, end=expert_node.get_left(), color=GREY_B)
        # 6. Equation displays
        routing_eq = MathTex(r"\text{Routing} = S + B", color=WHITE).to_edge(UP).shift(LEFT * 2)
        comp_eq = MathTex(r"\text{Computation} = S", color=WHITE).next_to(routing_eq, DOWN, aligned_edge=LEFT)
        # ANIMATION SEQUENCE
        # Intro: Show path and Expert (2s)
        self.play(
            Create(expert_node),
            Write(expert_label),
            Create(path_line),
            run_time=2,
            rate_func=smooth
        )
        # Create the packet (Data + Bias) (2s)
        self.play(
            FadeIn(packet),
            Write(routing_eq),
            run_time=2
        )
        # Move packet along the path towards the expert (Routing Phase) (4s)
        # "Here is the genius part: this bias is only used for the routing decision..."
        self.play(
            packet.animate.move_to(expert_node.get_left() + LEFT * 0.8),
            run_time=4,
            rate_func=linear
        )
        # Pause briefly at the "Gate" (1s)
        self.wait(1)
        # The Separation / Dissolve (The Core Mechanic) (4s)
        # "...Once the data arrives at the expert, the bias disappears."
        # Token enters, Bias expands and fades out
        self.play(
            token_group.animate.move_to(expert_node.get_center()), # Token enters
            bias_ring.animate.scale(1.5).set_opacity(0),           # Bias peels away
            FadeOut(bias_text),                                    # Label fades
            FadeOut(routing_eq),                                   # Remove routing equation
            run_time=4,
            rate_func=smooth
        )
        # Processing Phase (Pure Math) (4s)
        # "The expert performs its calculation based on pure raw talent..."
        # Expert pulses, Token glows
        self.play(
            expert_node.animate.set_fill(TEAL, opacity=0.4),
            token_circle.animate.set_color(TEAL_A),
            Write(comp_eq),
            run_time=2
        )
        # Visualize the calculation happening inside
        calc_lines = VGroup(*[
            Line(token_circle.get_center(), token_circle.get_center() + 1.2 * vector, color=WHITE, stroke_width=2)
            for vector in [UP, UR, RIGHT, DR, DOWN, DL, LEFT, UL]
        ])
        self.play(
            Create(calc_lines),
            run_time=1
        )
        self.play(
            Rotate(calc_lines, angle=PI),
            FadeOut(calc_lines),
            run_time=1
        )
        # Summary Text Overlay (5s)
        # "...ensures the math remains precise..."
        summary_routing = Text("Routing: Biased", font_size=36, color=YELLOW).move_to(UP * 2 + LEFT * 3)
        summary_compute = Text("Computation: Pure", font_size=36, color=BLUE).next_to(summary_routing, DOWN)
        summary_group = VGroup(summary_routing, summary_compute)
        self.play(
            FadeIn(summary_group),
            expert_node.animate.set_stroke(width=5), # Highlight the expert
            run_time=2
        )
        self.wait(3.5) # Final hold to reach ~26.5s total
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.492
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
