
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
                # ---------------------------------------------------------
        # SEGMENT 1: The Massive Network (Dormant)
        # Narration: "The secret sauce is something called 'Mixture-of-Experts,' or MoE."
        # ---------------------------------------------------------
        # Create a grid of nodes representing the 671B parameters
        rows, cols = 10, 16
        nodes = VGroup()
        for _ in range(rows * cols):
            nodes.add(Dot(radius=0.06, color=GREY_D))
        nodes.arrange_in_grid(rows=rows, cols=cols, buff=0.25)
        # Title text
        title = MathTex(r"\text{Mixture of Experts (MoE)}").scale(1.2).to_edge(UP)
        param_text = MathTex(r"671\text{ Billion Parameters (Total)}").next_to(title, DOWN).scale(0.8).set_color(BLUE_B)
        self.play(
            Write(title),
            Create(nodes, run_time=3, rate_func=linear),
        )
        self.play(FadeIn(param_text))
        self.wait(1)
        # ---------------------------------------------------------
        # SEGMENT 2: The Query & Specific Activation
        # Narration: "Think of traditional AI as a single generalist... DeepSeek-V3 acts more like a massive consulting firm..."
        # "...for any specific question, it only wakes up the 37 billion 'experts'..."
        # ---------------------------------------------------------
        # A user query enters (represented by a math expression)
        query = MathTex(r"\int x^2 dx").scale(0.8).set_color(WHITE)
        query.move_to(nodes.get_left() + LEFT * 1.5)
        query_arrow = Arrow(start=query.get_right(), end=nodes.get_left(), color=WHITE, buff=0.1)
        self.play(
            FadeIn(query),
            GrowArrow(query_arrow),
            run_time=1.5
        )
        # Identify "Expert" nodes (a specific cluster) to light up
        # We pick indices roughly in the center-right to simulate a specialized region
        expert_indices = [
            56, 57, 58, 
            71, 72, 73, 74,
            87, 88, 89, 
            103, 104
        ]
        active_nodes = VGroup()
        dormant_nodes = VGroup()
        for i, node in enumerate(nodes):
            if i in expert_indices:
                active_nodes.add(node)
            else:
                dormant_nodes.add(node)
        # Create lines connecting the active experts to show processing flow
        connections = VGroup()
        for i in range(len(active_nodes) - 1):
            line = Line(active_nodes[i].get_center(), active_nodes[i+1].get_center(), color=GOLD, stroke_width=1)
            connections.add(line)
        # Text for active params
        active_text = MathTex(r"37\text{ Billion Active}").set_color(GOLD).scale(0.8).move_to(param_text.get_center())
        # Animation: Light up experts, dim others slightly, show connection
        self.play(
            ReplacementTransform(param_text, active_text),
            active_nodes.animate.set_color(GOLD).scale(1.5),
            dormant_nodes.animate.set_color(GREY_E).set_opacity(0.3),
            Create(connections),
            run_time=2
        )
        self.wait(2)
        # ---------------------------------------------------------
        # SEGMENT 3: The Analogy (Generalist vs Specialists)
        # Narration: "...one person struggling with many books vs a team where only the mathematician steps forward."
        # ---------------------------------------------------------
        # Clean slate
        self.play(
            FadeOut(nodes), FadeOut(connections), FadeOut(active_text), 
            FadeOut(title), FadeOut(query), FadeOut(query_arrow)
        )
        # --- LEFT SIDE: The Generalist ---
        generalist_group = VGroup()
        gen_head = Circle(radius=0.5, color=BLUE, fill_opacity=0.5)
        gen_body = Line(gen_head.get_bottom(), gen_head.get_bottom() + DOWN*1)
        gen_arms = Line(gen_head.get_bottom() + DOWN*0.3 + LEFT*0.5, gen_head.get_bottom() + DOWN*0.3 + RIGHT*0.5)
        generalist_icon = VGroup(gen_head, gen_body, gen_arms)
        # Books stack
        books = VGroup()
        for i in range(4):
            rect = Rectangle(height=0.15, width=1.0, color=WHITE, fill_opacity=0.8)
            books.add(rect)
        books.arrange(UP, buff=0).next_to(generalist_icon, RIGHT, buff=0.2)
        generalist_group.add(generalist_icon, books)
        generalist_group.move_to(LEFT * 3.5)
        gen_label = MathTex(r"\text{Traditional AI}").next_to(generalist_group, UP).scale(0.7)
        gen_sub = MathTex(r"\text{Generalist}").next_to(generalist_group, DOWN).scale(0.6)
        # --- RIGHT SIDE: The Specialists (MoE) ---
        specialists_group = VGroup()
        # Create 4 distinct experts
        colors = [RED, GREEN, GOLD, TEAL]
        labels = [r"\text{Lit}", r"\text{Bio}", r"\text{Math}", r"\text{Code}"]
        experts_list = []
        for i in range(4):
            expert = VGroup()
            head = Circle(radius=0.4, color=colors[i], fill_opacity=0.5)
            # Simple icon representation
            label = MathTex(labels[i]).scale(0.4).move_to(head.get_center())
            expert.add(head, label)
            experts_list.append(expert)
            specialists_group.add(expert)
        specialists_group.arrange(RIGHT, buff=0.5).move_to(RIGHT * 3.5)
        spec_label = MathTex(r"\text{DeepSeek-V3}").next_to(specialists_group, UP).scale(0.7)
        spec_sub = MathTex(r"\text{Mixture of Experts}").next_to(specialists_group, DOWN).scale(0.6)
        # Show both sides
        self.play(
            FadeIn(generalist_group), Write(gen_label), Write(gen_sub),
            FadeIn(specialists_group), Write(spec_label), Write(spec_sub),
            run_time=2
        )
        # Action: A specific math problem appears
        math_problem = MathTex(r"2 + 2 = ?").scale(0.8).move_to(ORIGIN)
        self.play(FadeIn(math_problem, shift=UP))
        # Animation: Generalist looks overwhelmed (wiggles), Math Expert steps forward
        math_expert = experts_list[2] # The Gold one
        other_experts = VGroup(experts_list[0], experts_list[1], experts_list[3])
        self.play(
            # Generalist shakes slightly
            generalist_group.animate.rotate(0.1).set_rate_func(wiggle),
            # Math problem moves to experts
            math_problem.animate.next_to(math_expert, UP),
            # Math expert steps up (scales and moves up)
            math_expert.animate.shift(UP * 0.5).scale(1.2),
            # Others fade back slightly
            other_experts.animate.set_opacity(0.3),
            run_time=2.5
        )
        # Highlight the efficiency
        efficiency_text = MathTex(r"\text{Low Cost, High Speed}").set_color(GOLD).scale(0.8).move_to(DOWN * 2.5)
        self.play(Write(efficiency_text))
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 24.74
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
