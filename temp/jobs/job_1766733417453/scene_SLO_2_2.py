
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
                # Scene 2: The Architecture: DeepSeekMoE and Mixture-of-Experts - Part 2
        # 1. Setup the Hospital Metaphor
        # Create 3 doors representing different medical departments.
        door_geometry = Rectangle(height=3.5, width=2.0, color=WHITE, stroke_width=4)
        doors = VGroup(*[door_geometry.copy() for _ in range(3)]).arrange(RIGHT, buff=1.5)
        # Labels for the doors (Using MathTex as required)
        label_cardio = MathTex(r"\text{Cardiology}", color=BLUE).scale(0.7).next_to(doors[0], UP)
        label_neuro = MathTex(r"\text{Neurology}", color=TEAL).scale(0.7).next_to(doors[1], UP)
        label_ortho = MathTex(r"\text{Orthopedics}", color=GREEN).scale(0.7).next_to(doors[2], UP)
        door_labels = VGroup(label_cardio, label_neuro, label_ortho)
        # Create the "Receptionist" (Router) and "Patient" (Token)
        receptionist_desk = VGroup(
            Rectangle(width=1.5, height=0.8, color=GREY, fill_opacity=0.5),
            MathTex(r"\text{Reception}", color=WHITE).scale(0.5)
        ).move_to(DOWN * 2.5)
        patient = Dot(color=YELLOW, radius=0.2).move_to(DL * 3 + LEFT) # Start off-screen left-DOWN
        # Animation: Build the Hospital
        self.play(
            Create(doors),
            Write(door_labels),
            FadeIn(receptionist_desk),
            run_time=2,
            rate_func=linear
        )
        # 2. The Patient's Journey (Routing)
        # Narration: "Imagine a massive hospital..."
        self.wait(1)
        # Patient enters and goes to receptionist
        self.play(
            patient.animate(rate_func=smooth).move_to(receptionist_desk.get_center() + UP * 0.5),
            run_time=2
        )
        # Narration: "...broken arm, you see the orthopedist..."
        # Receptionist directs patient to Orthopedics (Rightmost door)
        path_line = Line(patient.get_center(), doors[2].get_bottom() + UP * 0.5, color=YELLOW)
        self.play(Create(path_line), run_time=1)
        self.play(
            MoveAlongPath(patient, path_line),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(FadeOut(path_line), run_time=0.2)
        # Activate Orthopedics Door
        self.play(
            doors[2].animate.set_fill(GREEN, opacity=0.3),
            Flash(doors[2], color=GREEN, line_length=0.5),
            doors[0].animate.set_stroke(opacity=0.3), # Dim others
            doors[1].animate.set_stroke(opacity=0.3),
            door_labels[0].animate.set_opacity(0.3),
            door_labels[1].animate.set_opacity(0.3),
            run_time=1.5
        )
        self.wait(2)
        # 3. Transition to Neural Network Architecture
        # Narration: "DeepSeek-V3 works the same way..."
        # Transform Doors into "Expert Layers" (Clusters of neurons)
        # Create neuron clusters to replace doors
        def create_expert_cluster(color):
            neurons = VGroup(*[Circle(radius=0.15, color=color, fill_opacity=0.5) for _ in range(4)])
            neurons.arrange_in_grid(rows=2, cols=2, buff=0.2)
            box = Rectangle(height=2, width=1.5, color=color)
            return VGroup(box, neurons)
        expert_1 = create_expert_cluster(BLUE).move_to(doors[0])
        expert_2 = create_expert_cluster(TEAL).move_to(doors[1])
        expert_3 = create_expert_cluster(GREEN).move_to(doors[2])
        experts = VGroup(expert_1, expert_2, expert_3)
        # Transform Labels to "Expert 1", "Expert 2", "Expert 3"
        new_labels = VGroup(
            MathTex(r"\text{Expert } 1").scale(0.6).move_to(label_cardio),
            MathTex(r"\text{Expert } 2").scale(0.6).move_to(label_neuro),
            MathTex(r"\text{Expert } 3").scale(0.6).move_to(label_ortho),
        )
        # Transform Receptionist to "Router"
        router_node = Circle(radius=0.5, color=RED, fill_opacity=0.2).move_to(receptionist_desk)
        router_text = MathTex(r"\text{Router}").scale(0.4).move_to(router_node)
        router_group = VGroup(router_node, router_text)
        # Transform Patient to "Token"
        token_text = MathTex(r"\text{Token}").scale(0.5).next_to(router_group, DOWN)
        self.play(
            ReplacementTransform(doors, experts),
            ReplacementTransform(door_labels, new_labels),
            ReplacementTransform(receptionist_desk, router_group),
            ReplacementTransform(patient, token_text),
            run_time=2,
            rate_func=smooth
        )
        # 4. Neural Network Activation Logic
        # Narration: "...selectively activates only the 'experts' relevant..."
        # Create connections from Router to Experts
        lines_to_experts = VGroup(
            Line(router_node.get_top(), expert_1.get_bottom(), color=GREY, stroke_opacity=0.2),
            Line(router_node.get_top(), expert_2.get_bottom(), color=GREY, stroke_opacity=0.2),
            Line(router_node.get_top(), expert_3.get_bottom(), color=GREY, stroke_opacity=0.2),
        )
        self.play(FadeIn(lines_to_experts), run_time=1)
        # Simulate processing a token
        # 1. Token enters Router
        token_dot = Dot(color=YELLOW).move_to(token_text)
        self.play(
            token_dot.animate.move_to(router_node.get_center()),
            run_time=0.8
        )
        # 2. Router selects Expert 3 (The Green one, matching previous logic)
        # Highlight the path
        active_path = lines_to_experts[2].copy().set_color(GOLD).set_stroke(opacity=1, width=4)
        self.play(Create(active_path), run_time=0.5)
        # 3. Token moves to Expert 3
        self.play(
            MoveAlongPath(token_dot, active_path),
            run_time=0.8
        )
        # 4. Expert 3 Lights up (Neurons flash)
        expert_3_neurons = expert_3[1] # Access the VGroup of circles
        self.play(
            LaggedStart(
                *[Indicate(n, color=YELLOW, scale_factor=1.2) for n in expert_3_neurons],
                lag_ratio=0.1
            ),
            run_time=1.5
        )
        # 5. Output generated
        output_arrow = Arrow(expert_3.get_top(), expert_3.get_top() + UP * 1.5, color=GOLD)
        output_label = MathTex(r"\text{Output}").next_to(output_arrow, UP)
        self.play(
            GrowArrow(output_arrow),
            Write(output_label),
            run_time=1
        )
        # Final hold for narration sync
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 25.748
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
