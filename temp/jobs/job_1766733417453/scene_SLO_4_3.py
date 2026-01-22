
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
                # Scene 4: A New Way to Learn: Multi-Token Prediction (MTP) - Part 3
        # Duration: ~17.9 Seconds
        # VISUAL PLAN:
        # 1. Split screen: Left (Standard/Blind), Right (MTP/Planning).
        # 2. Left: Nodes appear one by one, linear, no foresight.
        # 3. Right: A decision tree appears (Chess analogy). A path lights up 3 steps ahead.
        # 4. Feedback: Information flows from the future nodes BACK to the current node (Pre-planning).
        # 5. Text: "Pre-planning Representations".
        divider = Line(UP * 3.8, DOWN * 3.8, stroke_width=2, color=GREY)
        self.play(Create(divider), run_time=1.0, rate_func=smooth)
        # Titles
        title_left = MathTex(r"\text{Standard: Reacting}", font_size=36).move_to(LEFT * 3.5 + UP * 3.5)
        title_right = MathTex(r"\text{MTP: Pre-planning}", font_size=36).move_to(RIGHT * 3.5 + UP * 3.5)
        self.play(Write(title_left), Write(title_right), run_time=1.0)
        # --- LEFT SIDE: BLIND WRITING (Linear, Step-by-Step) ---
        # Create nodes for a sentence
        left_nodes = VGroup(*[Circle(radius=0.3, color=GREY, stroke_width=2) for _ in range(4)])
        left_nodes.arrange(RIGHT, buff=1.2).move_to(LEFT * 3.5)
        # Labels for left nodes (w1, w2, w3, w4)
        left_labels = VGroup(*[MathTex(f"w_{i+1}", font_size=24) for i in range(4)])
        for i, label in enumerate(left_labels):
            label.move_to(left_nodes[i].get_center())
        # A "Blinder" box representing limited context
        blinder = Rectangle(width=1.5, height=1.5, color=RED, fill_opacity=0.2).move_to(left_nodes[0])
        blinder_label = MathTex(r"\text{Current}", font_size=20, color=RED).next_to(blinder, UP)
        self.play(
            Create(left_nodes[0]),
            Write(left_labels[0]),
            FadeIn(blinder),
            FadeIn(blinder_label),
            run_time=1.0
        )
        # Animate the "Blind" progression
        for i in range(3):
            arrow = Arrow(left_nodes[i].get_right(), left_nodes[i+1].get_left(), buff=0.1, color=GREY, max_tip_length_to_length_ratio=0.2)
            self.play(
                Create(arrow),
                Create(left_nodes[i+1]),
                Write(left_labels[i+1]),
                blinder.animate.move_to(left_nodes[i+1]),
                blinder_label.animate.next_to(left_nodes[i+1], UP),
                run_time=0.8,
                rate_func=linear
            )
        # --- RIGHT SIDE: CHESS/PLANNING (Tree Structure) ---
        # Root node (Current state)
        root_node = Circle(radius=0.4, color=TEAL, fill_opacity=0.2).move_to(RIGHT * 1.5)
        root_label = MathTex(r"S_0", font_size=28).move_to(root_node)
        # Layer 1 (Possible moves)
        l1_nodes = VGroup(*[Circle(radius=0.25, color=TEAL_E) for _ in range(2)])
        l1_nodes.arrange(UP, buff=1.5).next_to(root_node, RIGHT, buff=1.5)
        # Layer 2 (Responses)
        l2_nodes = VGroup(*[Circle(radius=0.2, color=TEAL_E) for _ in range(4)])
        l2_nodes.arrange(UP, buff=0.6).next_to(l1_nodes, RIGHT, buff=1.5)
        # Layer 3 (3rd move ahead)
        l3_nodes = VGroup(*[Circle(radius=0.15, color=TEAL_E) for _ in range(4)]) # Simplified visual
        l3_nodes.arrange(UP, buff=0.6).next_to(l2_nodes, RIGHT, buff=1.5)
        # Grouping the tree
        tree_nodes = VGroup(root_node, l1_nodes, l2_nodes, l3_nodes)
        # Create connections (Edges)
        edges = VGroup()
        # Root to L1
        for node in l1_nodes:
            edges.add(Line(root_node.get_right(), node.get_left(), stroke_width=1, color=TEAL_E))
        # L1 to L2 (Simplified connections)
        edges.add(Line(l1_nodes[0].get_right(), l2_nodes[0].get_left(), stroke_width=1, color=TEAL_E))
        edges.add(Line(l1_nodes[0].get_right(), l2_nodes[1].get_left(), stroke_width=1, color=TEAL_E))
        edges.add(Line(l1_nodes[1].get_right(), l2_nodes[2].get_left(), stroke_width=1, color=TEAL_E))
        edges.add(Line(l1_nodes[1].get_right(), l2_nodes[3].get_left(), stroke_width=1, color=TEAL_E))
        # L2 to L3
        for i in range(4):
            edges.add(Line(l2_nodes[i].get_right(), l3_nodes[i].get_left(), stroke_width=1, color=TEAL_E))
        # Animation: Reveal the tree (Thinking ahead)
        self.play(
            Create(root_node),
            Write(root_label),
            run_time=0.5
        )
        self.play(
            LaggedStart(
                Create(edges),
                FadeIn(l1_nodes),
                FadeIn(l2_nodes),
                FadeIn(l3_nodes),
                lag_ratio=0.1
            ),
            run_time=2.0,
            rate_func=smooth
        )
        # --- VISUALIZING "PRE-PLANNING" ---
        # Highlight a specific path (The "Grandmaster" line)
        path_nodes = VGroup(root_node, l1_nodes[0], l2_nodes[1], l3_nodes[1])
        path_edges = VGroup(
            Line(root_node.get_right(), l1_nodes[0].get_left()),
            Line(l1_nodes[0].get_right(), l2_nodes[1].get_left()),
            Line(l2_nodes[1].get_right(), l3_nodes[1].get_left())
        )
        path_edges.set_color(GOLD).set_stroke(width=4)
        # Show the path lighting up
        self.play(
            path_nodes.animate.set_color(GOLD),
            Create(path_edges),
            run_time=1.5
        )
        # KEY CONCEPT: Information flowing BACKWARDS to the present
        # Narration: "MTP forces the model to pre-plan... creating a better representation of the present."
        feedback_arrows = VGroup()
        # Arrow from L3 to L2
        feedback_arrows.add(Arrow(l3_nodes[1].get_left(), l2_nodes[1].get_right(), color=YELLOW, buff=0.05, max_tip_length_to_length_ratio=0.4))
        # Arrow from L2 to L1
        feedback_arrows.add(Arrow(l2_nodes[1].get_left(), l1_nodes[0].get_right(), color=YELLOW, buff=0.05, max_tip_length_to_length_ratio=0.4))
        # Arrow from L1 to Root
        feedback_arrows.add(Arrow(l1_nodes[0].get_left(), root_node.get_right(), color=YELLOW, buff=0.05, max_tip_length_to_length_ratio=0.4))
        self.play(
            LaggedStart(*[Create(a) for a in feedback_arrows], lag_ratio=0.2),
            run_time=1.5
        )
        # Root node evolves (gets filled) to show "Better Representation"
        self.play(
            root_node.animate.set_fill(GOLD, opacity=1.0),
            root_label.animate.set_color(BLACK),
            Flash(root_node, color=GOLD, line_length=0.3, num_lines=8),
            run_time=1.0
        )
        # Final Text Overlay
        final_text = MathTex(r"\text{Pre-planning Representations}", color=YELLOW, font_size=40)
        final_text.to_edge(DOWN, buff=1.0)
        final_bg = SurroundingRectangle(final_text, color=BLACK, fill_opacity=0.8, buff=0.2)
        self.play(
            FadeIn(final_bg),
            Write(final_text),
            run_time=1.5
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.9
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
