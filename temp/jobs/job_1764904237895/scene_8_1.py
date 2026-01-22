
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Setup positions for the tree structure
        root_pos = UP * 2.5
        level1_left = LEFT * 3 + UP * 0.5
        level1_right = RIGHT * 3 + UP * 0.5
        level2_r_left = RIGHT * 1.5 + DOWN * 1.5
        level2_r_right = RIGHT * 4.5 + DOWN * 1.5
        # Create Nodes (Stylized Circles)
        # Using TEAL for standard nodes, RED for high risk
        node_radius = 0.35
        root_node = Circle(radius=node_radius, color=BLUE, fill_opacity=0.5, fill_color=BLACK).move_to(root_pos)
        node_l1_l = Circle(radius=node_radius, color=BLUE, fill_opacity=0.5, fill_color=BLACK).move_to(level1_left)
        node_l1_r = Circle(radius=node_radius, color=BLUE, fill_opacity=0.5, fill_color=BLACK).move_to(level1_right)
        node_l2_rl = Circle(radius=node_radius, color=GREEN, fill_opacity=0.5, fill_color=BLACK).move_to(level2_r_left) # Low Risk
        node_l2_rr = Circle(radius=node_radius, color=RED, fill_opacity=0.8, fill_color=RED_E).move_to(level2_r_right)   # High Risk
        # Group nodes for easier animation
        nodes = VGroup(root_node, node_l1_l, node_l1_r, node_l2_rl, node_l2_rr)
        # Create Edges (Lines)
        edge_root_l = Line(root_node.get_bottom(), node_l1_l.get_top(), color=GREY)
        edge_root_r = Line(root_node.get_bottom(), node_l1_r.get_top(), color=GREY)
        edge_r_l = Line(node_l1_r.get_bottom(), node_l2_rl.get_top(), color=GREY)
        edge_r_r = Line(node_l1_r.get_bottom(), node_l2_rr.get_top(), color=GREY)
        edges = VGroup(edge_root_l, edge_root_r, edge_r_l, edge_r_r)
        # Create Text Labels (No LaTeX, strictly Text)
        # Using background rectangles to make text pop against lines if needed
        title_text = Text("Decision Tree: Risk Assessment", font_size=36, color=BLUE).to_edge(UL)
        # Condition Labels
        cond_glucose = Text("Glucose > 180?", font_size=20, color=YELLOW).next_to(root_node, RIGHT)
        cond_age = Text("Age > 60?", font_size=20, color=YELLOW).next_to(node_l1_r, RIGHT)
        # Result Labels
        res_high_risk = Text("High Risk", font_size=20, color=RED).next_to(node_l2_rr, DOWN)
        res_low_risk = Text("Monitor", font_size=20, color=GREEN).next_to(node_l2_rl, DOWN)
        # Data Particle representing a patient
        patient_data = Dot(radius=0.15, color=YELLOW)
        patient_data.move_to(root_pos + UP) # Start above root
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total approx 14.5s)
        # ---------------------------------------------------------
        # 1. Intro: Draw Tree Structure (3s)
        self.play(Write(title_text), run_time=1)
        self.play(
            Create(nodes),
            Create(edges),
            run_time=2
        )
        # 2. Narration: "Diagnostic flowchart..." -> Show Root Logic (3s)
        self.play(
            FadeIn(patient_data),
            patient_data.animate.move_to(root_node.get_center()),
            FadeIn(cond_glucose),
            root_node.animate.set_color(YELLOW), # Highlight active node
            run_time=2
        )
        self.wait(1)
        # 3. Narration: "Splits based on features..." -> Move to next branch (3.5s)
        # Path: Root -> Right (Glucose High)
        path_1 = Line(root_node.get_center(), node_l1_r.get_center())
        self.play(
            MoveAlongPath(patient_data, path_1),
            edge_root_r.animate.set_color(YELLOW).set_stroke(width=5), # Highlight path
            run_time=1.5
        )
        self.play(
            node_l1_r.animate.set_color(YELLOW),
            FadeIn(cond_age),
            run_time=1
        )
        self.wait(1)
        # 4. Narration: "Assess risk." -> Final Decision (4s)
        # Path: Node 1 Right -> Node 2 Right (Age High)
        path_2 = Line(node_l1_r.get_center(), node_l2_rr.get_center())
        self.play(
            MoveAlongPath(patient_data, path_2),
            edge_r_r.animate.set_color(RED).set_stroke(width=5), # Highlight path
            run_time=1.5
        )
        # Highlight Leaf
        self.play(
            node_l2_rr.animate.scale(1.2).set_color(RED_A),
            FadeIn(res_high_risk),
            Flash(node_l2_rr, color=RED, line_length=0.2),
            run_time=1.5
        )
        # Final pause to fill time
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.42
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
