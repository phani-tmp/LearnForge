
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
        # 1. Setup Title
        title = Text("Order: Primates", font_size=48, color=BLUE)
        title.to_edge(UP)
        # 2. Define Tree Geometry
        # Coordinates
        root_start = UP * 1.5
        split_y = UP * 0.0
        leaf_y = DOWN * 2.0
        # X-positions for branches
        x_lemur = -4.5
        x_monkey = 0
        x_human = 4.5
        # Create Lines
        trunk = Line(root_start, [0, split_y[1], 0], color=GREY_B)
        # The horizontal connector
        connector = Line(
            [x_lemur, split_y[1], 0], 
            [x_human, split_y[1], 0], 
            color=GREY_B
        )
        # Vertical drops to leaves
        drop_lemur = Line([x_lemur, split_y[1], 0], [x_lemur, leaf_y[1], 0], color=GREY_B)
        drop_monkey = Line([x_monkey, split_y[1], 0], [x_monkey, leaf_y[1], 0], color=GREY_B)
        drop_human = Line([x_human, split_y[1], 0], [x_human, leaf_y[1], 0], color=GREY_B)
        tree_structure = VGroup(trunk, connector, drop_lemur, drop_monkey, drop_human)
        # 3. Create Leaf Nodes (Visual representations)
        # Helper to make a node
        def create_node(label_text, icon_char, color, pos):
            # Frame
            frame = Circle(radius=1.3, color=color, stroke_width=4)
            frame.set_fill(color, opacity=0.1)
            # Label
            label = Text(label_text, font_size=24, color=WHITE)
            label.next_to(frame, DOWN, buff=0.2)
            # Icon (Using simple text as placeholder for image)
            icon = Text(icon_char, font_size=40, color=color)
            group = VGroup(frame, icon, label)
            group.move_to([pos, leaf_y[1], 0])
            return group
        # Lemur Node (Representing Prosimians)
        lemur_group = create_node("Lemur", "ʕ•ᴥ•ʔ", GREEN, x_lemur)
        # Monkey Node (Representing Anthropoids)
        monkey_group = create_node("Monkey", "@(o.o)@", TEAL, x_monkey)
        # Human Node (Geometric Silhouette Construction)
        # Constructing a simple geometric human icon instead of text
        h_head = Circle(radius=0.3, color=YELLOW, fill_opacity=0.5).move_to([x_human, leaf_y[1] + 0.3, 0])
        h_body = Arc(radius=0.6, start_angle=PI, angle=-PI, color=YELLOW).move_to([x_human, leaf_y[1] - 0.3, 0])
        h_frame = Circle(radius=1.3, color=YELLOW, stroke_width=4)
        h_frame.move_to([x_human, leaf_y[1], 0])
        h_label = Text("Human", font_size=24, color=WHITE).next_to(h_frame, DOWN, buff=0.2)
        human_group = VGroup(h_frame, h_head, h_body, h_label)
        all_nodes = VGroup(lemur_group, monkey_group, human_group)
        # 4. Shared Connection Highlight
        connection_arc = ArcBetweenPoints(
            lemur_group.get_left(), 
            human_group.get_right(), 
            angle=-PI/4, 
            color=BLUE
        )
        shared_text = Text("Shared Anatomy & Genetics", font_size=32, color=BLUE)
        shared_text.next_to(connection_arc, DOWN)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total approx 14s)
        # ---------------------------------------------------------
        # 1. Intro Title (Narrator: "To understand where we fit...")
        self.play(Write(title), run_time=2.0)
        # 2. Draw Tree (Narrator: "...look at the Order Primates.")
        self.play(Create(tree_structure), run_time=3.0)
        # 3. Reveal Nodes (Narrator: "...alongside lemurs, monkeys, and apes...")
        self.play(
            FadeIn(lemur_group, shift=UP),
            FadeIn(monkey_group, shift=UP),
            FadeIn(human_group, shift=UP),
            run_time=3.0
        )
        # 4. Highlight Connection (Narrator: "...based on shared anatomy and genetics.")
        self.play(
            Create(connection_arc),
            Write(shared_text),
            lemur_group.animate.scale(1.1),
            monkey_group.animate.scale(1.1),
            human_group.animate.scale(1.1),
            run_time=3.0
        )
        # 5. Hold for conclusion
        self.wait(3.036)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.036
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
