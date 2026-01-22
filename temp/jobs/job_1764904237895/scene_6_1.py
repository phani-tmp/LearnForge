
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
        # Setup the Medical Record (Left Side)
        record_rect = Rectangle(height=4.5, width=4, color=BLUE, fill_color=BLACK, fill_opacity=0.7)
        record_header = Text("MEDICAL RECORD", font_size=24, color=BLUE).next_to(record_rect.get_top(), DOWN, buff=0.2)
        line_sep = Line(LEFT, RIGHT, color=BLUE).match_width(record_rect).scale(0.9).next_to(record_header, DOWN, buff=0.1)
        # Text Content inside Record
        # Using MarkupText or Text for coloring parts
        txt_id = Text("ID: 10245", font_size=24, color=GREY_B).next_to(line_sep, DOWN, buff=0.4).to_edge(LEFT, buff=0)
        # Key variables to highlight
        lbl_gender = Text("Gender:", font_size=28, color=WHITE)
        val_gender = Text("Male", font_size=28, color=YELLOW)
        row_gender = VGroup(lbl_gender, val_gender).arrange(RIGHT, buff=0.2)
        lbl_comp = Text("Complication:", font_size=28, color=WHITE)
        val_comp = Text("Sepsis", font_size=28, color=YELLOW)
        row_comp = VGroup(lbl_comp, val_comp).arrange(RIGHT, buff=0.2)
        # Grouping text rows
        text_content = VGroup(txt_id, row_gender, row_comp).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        text_content.move_to(record_rect.get_center())
        medical_group = VGroup(record_rect, record_header, line_sep, text_content).to_edge(LEFT, buff=1)
        # Setup the AI Brain (Right Side) - Geometric Representation
        # Creating a stylized neural net using standard shapes
        layers = VGroup()
        positions = [
            [UP*1.5, ORIGIN, DOWN*1.5],  # Input layer
            [UP*2, UP*0.66, DOWN*0.66, DOWN*2], # Hidden layer
            [UP*1, DOWN*1] # Output layer
        ]
        nodes = VGroup()
        edges = VGroup()
        # Create nodes based on positions
        for i, layer_pos in enumerate(positions):
            layer_nodes = VGroup()
            for pos in layer_pos:
                node = Circle(radius=0.15, color=GREEN, fill_opacity=1, stroke_color=WHITE, stroke_width=2)
                node.move_to(pos)
                layer_nodes.add(node)
            nodes.add(layer_nodes)
            layers.add(layer_nodes)
        # Adjust spacing
        layers.arrange(RIGHT, buff=1.5)
        brain_center = layers.get_center()
        layers.move_to(RIGHT * 3.5)
        # Create edges connecting layers
        for i in range(len(layers)-1):
            curr_layer = layers[i]
            next_layer = layers[i+1]
            for n1 in curr_layer:
                for n2 in next_layer:
                    edge = Line(n1.get_center(), n2.get_center(), stroke_width=1, color=GREY, stroke_opacity=0.5)
                    edges.add(edge)
        # Container for the AI
        brain_bg = RoundedRectangle(corner_radius=0.5, height=5, width=4.5, color=GREEN_E, fill_opacity=0.2)
        brain_bg.move_to(layers.get_center())
        brain_label = Text("Random Forest / AI", font_size=24, color=GREEN).next_to(brain_bg, UP, buff=0.2)
        ai_group = VGroup(brain_bg, edges, nodes, brain_label)
        # Setup the Processing Arrow and Error
        process_arrow = Arrow(start=medical_group.get_right(), end=ai_group.get_left(), color=WHITE, buff=0.2, stroke_width=6)
        # Define the X symbol
        cross_line1 = Line(UL, DR, color=RED, stroke_width=8).scale(0.5)
        cross_line2 = Line(UR, DL, color=RED, stroke_width=8).scale(0.5)
        error_x = VGroup(cross_line1, cross_line2).move_to(process_arrow.get_end())
        # Explanation Text
        error_text = Text("Input Error: String ≠ Math", font_size=24, color=RED).next_to(error_x, UP)
        # --- ANIMATION SEQUENCE (approx 14s) ---
        # 1. Introduce the Data (3s)
        self.play(
            FadeIn(medical_group, shift=RIGHT),
            run_time=2
        )
        self.wait(1)
        # 2. Introduce the AI (3s)
        self.play(
            Create(brain_bg),
            FadeIn(nodes),
            Create(edges, lag_ratio=0.1),
            Write(brain_label),
            run_time=3
        )
        # 3. Attempt Connection (Arrow moves) (2s)
        self.play(GrowArrow(process_arrow), run_time=1.5)
        self.wait(0.5)
        # 4. Rejection/Bounce (4s)
        # Flash the X and shake the arrow
        self.play(
            Create(error_x),
            process_arrow.animate.set_color(RED),
            run_time=0.5
        )
        self.play(
            Wiggle(error_x, scale_value=1.2, rotation_angle=0.1 * PI),
            Flash(error_x, color=RED, line_length=0.3),
            run_time=1
        )
        # Arrow recoils slightly
        self.play(
            process_arrow.animate.scale(0.8, about_point=process_arrow.get_start()),
            FadeIn(error_text, shift=UP),
            run_time=1.5
        )
        # 5. Highlight the problem (Text vs Math) (2s)
        # Highlight specific text in the record and the nodes
        self.play(
            val_gender.animate.scale(1.2).set_color(RED),
            val_comp.animate.scale(1.2).set_color(RED),
            nodes.animate.set_color(GREEN_A), # Nodes expect numbers
            run_time=2
        )
        self.wait(0.324) # Pad to exact timing
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.324
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
