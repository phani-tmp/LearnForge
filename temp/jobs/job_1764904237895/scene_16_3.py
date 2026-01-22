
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
        # Setup the User Interface (Left Side)
        ui_bg = Rectangle(width=4, height=5, color=GREY, fill_opacity=0.1).to_edge(LEFT, buff=1)
        ui_title = Text("Streamlit App", font_size=24, color=WHITE).next_to(ui_bg, UP, buff=0.1)
        # Input fields representation
        field_lines = VGroup(*[
            Line(start=LEFT, end=RIGHT).set_length(3).set_color(TEAL) 
            for _ in range(3)
        ]).arrange(DOWN, buff=0.8).move_to(ui_bg.get_center() + UP * 0.5)
        field_labels = VGroup(*[
            Text(label, font_size=16, color=GREY_A) 
            for label in ["Age", "Income", "Credit Score"]
        ]).arrange(DOWN, buff=0.8)
        for i, label in enumerate(field_labels):
            label.next_to(field_lines[i], UP, buff=0.1, aligned_edge=LEFT)
        # The Button
        predict_btn = RoundedRectangle(corner_radius=0.2, width=2.5, height=0.6, color=GREEN, fill_opacity=0.5)
        predict_text = Text("Generate Prediction", font_size=18, color=WHITE).move_to(predict_btn)
        button_group = VGroup(predict_btn, predict_text).next_to(field_lines, DOWN, buff=1.0)
        ui_group = VGroup(ui_bg, field_lines, field_labels, button_group)
        # Setup the Model Visualization (Right Side)
        # Central Hub
        model_hub = Circle(radius=0.8, color=BLUE, fill_opacity=0.2).to_edge(RIGHT, buff=2)
        model_icon = Text("Random\nForest", font_size=20, color=BLUE).move_to(model_hub)
        # Abstract Decision Trees (surrounding the hub)
        trees = VGroup()
        tree_offsets = [UP * 2.5, DR * 2.5, DL * 2.5]
        for offset in tree_offsets:
            # Create a mini tree structure
            root = Dot(radius=0.08, color=WHITE)
            l_child = Dot(radius=0.08, color=WHITE).move_to(DL * 0.5 + LEFT * 0.2)
            r_child = Dot(radius=0.08, color=WHITE).move_to(DR * 0.5 + RIGHT * 0.2)
            ll_child = Dot(radius=0.06, color=WHITE).move_to(l_child.get_center() + DL * 0.4)
            lr_child = Dot(radius=0.06, color=WHITE).move_to(l_child.get_center() + DR * 0.4)
            rl_child = Dot(radius=0.06, color=WHITE).move_to(r_child.get_center() + DL * 0.4)
            rr_child = Dot(radius=0.06, color=WHITE).move_to(r_child.get_center() + DR * 0.4)
            edges = VGroup(
                Line(root.get_center(), l_child.get_center()),
                Line(root.get_center(), r_child.get_center()),
                Line(l_child.get_center(), ll_child.get_center()),
                Line(l_child.get_center(), lr_child.get_center()),
                Line(r_child.get_center(), rl_child.get_center()),
                Line(r_child.get_center(), rr_child.get_center())
            ).set_stroke(width=2, color=GREY)
            nodes = VGroup(root, l_child, r_child, ll_child, lr_child, rl_child, rr_child)
            tree = VGroup(edges, nodes).move_to(model_hub.get_center() + offset)
            trees.add(tree)
        # Connections from Hub to Trees
        hub_links = VGroup(*[
            Line(model_hub.get_center(), tree.get_center(), color=BLUE_E).set_stroke(opacity=0.5)
            for tree in trees
        ])
        # Animation Sequence ----------------------------------------------------------
        # 1. Show UI (0s - 2s)
        self.play(
            FadeIn(ui_bg),
            Write(ui_title),
            Create(field_lines),
            Write(field_labels),
            FadeIn(button_group),
            run_time=2
        )
        # 2. Click Interaction (2s - 4s)
        # Create a cursor
        cursor = Arrow(start=DR, end=UL, color=RED).scale(0.5).move_to(button_group.get_bottom() + DR)
        self.play(cursor.animate.move_to(button_group.get_center()), run_time=1)
        self.play(
            button_group.animate.scale(0.95).set_color(GREEN_E),
            rate_func=there_and_back,
            run_time=0.5
        )
        self.play(FadeOut(cursor), run_time=0.5)
        # 3. Data Flow (4s - 7s)
        # "Packets" appearing at input lines
        packets = VGroup(*[
            Square(side_length=0.15, color=YELLOW, fill_opacity=1).move_to(line.get_left())
            for line in field_lines
        ])
        self.play(FadeIn(packets), run_time=0.5)
        # Animate packets moving to the button then to the model
        self.play(
            packets.animate.arrange(RIGHT, buff=0.1).move_to(button_group.get_center()),
            run_time=0.8
        )
        # Reveal Model
        self.play(
            Create(model_hub),
            Write(model_icon),
            FadeIn(trees),
            Create(hub_links),
            run_time=1.5
        )
        # Move packets to model hub
        self.play(
            packets.animate.move_to(model_hub.get_center()).scale(0.5),
            run_time=1
        )
        self.play(FadeOut(packets))
        # 4. Processing / Decision Trees Lighting Up (7s - 12s)
        # Flash paths in the trees to simulate logic
        path_animations = []
        # Define a helper to get a random path in a tree (Hardcoded for this specific tree structure)
        # Structure: edges[0]=L, edges[1]=R. edges[2,3] are children of L. edges[4,5] are children of R.
        for i in range(3): # 3 flashes
            for tree_idx, tree in enumerate(trees):
                edges = tree[0] # The edges VGroup
                nodes = tree[1] # The nodes VGroup
                # Pick a path: Root -> Left -> RightChild (example)
                # Path 1: Root(nodes[0]), Edge(edges[0]), Node(nodes[1]), Edge(edges[3]), Node(nodes[4])
                path_group = VGroup(
                    nodes[0], edges[0], nodes[1], edges[3], nodes[4]
                )
                # Alternative Path
                if i % 2 == 0:
                     path_group = VGroup(nodes[0], edges[1], nodes[2], edges[4], nodes[5])
                path_animations.append(
                    ShowPassingFlash(path_group.copy().set_color(YELLOW).set_stroke(width=4), time_width=0.5, run_time=1.0)
                )
        # Play the flashing processing animations rapidly
        self.play(AnimationGroup(*path_animations, lag_ratio=0.2), run_time=4)
        # 5. Result (12s - 15s)
        # Output box
        result_box = Rectangle(width=3, height=1, color=WHITE).next_to(model_hub, DOWN, buff=1.5)
        result_label = Text("Risk Probability:", font_size=20, color=WHITE).move_to(result_box.get_top() + DOWN * 0.3)
        result_val = Text("85.4% (High)", font_size=28, color=RED).move_to(result_box.get_bottom() + UP * 0.3)
        result_group = VGroup(result_box, result_label, result_val)
        # Data flows from trees back to hub then to result
        final_pulse = Circle(radius=0.8, color=YELLOW).move_to(model_hub)
        self.play(
            Transform(model_hub, final_pulse),
            run_time=0.5
        )
        self.play(
            FadeIn(result_group, shift=UP),
            run_time=1.5
        )
        # Final pause to fill time
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.068
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
