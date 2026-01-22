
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
        # --- PART 1: HIGH LEVEL SCHEMATIC ---
        # Create the main blocks of the Encoder Layer
        # Multi-Head Attention Block
        att_rect = Rectangle(width=5, height=1.2, color=BLUE, fill_opacity=0.5)
        att_text = Text("Multi-Head Attention", font_size=24, color=WHITE)
        att_block = VGroup(att_rect, att_text)
        # Feed Forward Block (placed above)
        ff_rect = Rectangle(width=5, height=1.2, color=BLUE, fill_opacity=0.5)
        ff_text = Text("Feed Forward", font_size=24, color=WHITE)
        ff_block = VGroup(ff_rect, ff_text)
        # Initial positioning
        att_block.move_to(DOWN * 1.0)
        ff_block.move_to(UP * 2.0)
        # Arrows for flow
        arrow_in = Arrow(start=DOWN * 3, end=att_rect.get_bottom(), buff=0)
        arrow_mid = Arrow(start=att_rect.get_top(), end=ff_rect.get_bottom(), buff=0.8) # Gap for Add & Norm
        arrow_out = Arrow(start=ff_rect.get_top(), end=UP * 3.5, buff=0)
        schematic_group = VGroup(att_block, ff_block, arrow_in, arrow_mid, arrow_out)
        # Narration: "In the Transformer architecture..."
        self.play(
            FadeIn(att_block, shift=UP),
            FadeIn(ff_block, shift=UP),
            Create(arrow_in),
            Create(arrow_mid),
            Create(arrow_out),
            run_time=3
        )
        # --- PART 2: INTRODUCING ADD & NORM ---
        # The Add & Norm Block
        an_rect = Rectangle(width=5, height=0.6, color=YELLOW, fill_opacity=0.8)
        an_text = Text("Add & Norm", font_size=20, color=BLACK)
        an_block = VGroup(an_rect, an_text)
        # Position it right after Attention (covering the middle arrow shaft)
        an_block.move_to(arrow_mid.get_center())
        # Narration: "...followed by a component known as 'Add and Norm'."
        self.play(
            FadeIn(an_block, scale=0.5),
            att_block.animate.set_color(TEAL), # Highlight attention
            run_time=2
        )
        self.wait(1)
        # --- PART 3: ZOOM AND DETAIL ---
        # We will focus on the connection between Attention and the next step
        # Create the detailed view components
        # Fade out irrelevant parts
        self.play(
            FadeOut(ff_block),
            FadeOut(arrow_out),
            FadeOut(arrow_in),
            FadeOut(arrow_mid), # Replaced by detail lines
            att_block.animate.to_edge(LEFT, buff=1).shift(DOWN),
            an_block.animate.to_edge(RIGHT, buff=1).shift(UP),
            run_time=2
        )
        # Create the Detailed Structure Elements
        # 1. The Residual Connection (Curved line)
        # 2. The Addition Operation
        # 3. The Layer Norm
        # Redefining positions for clarity in the zoomed view
        # Input node (imaginary) below Attention
        start_point = att_block.get_bottom() + DOWN * 0.5
        # Path 1: Through Attention
        line_to_att = Line(start_point, att_block.get_bottom())
        line_from_att = Line(att_block.get_top(), att_block.get_top() + UP * 1.5)
        # The Addition Circle
        add_circle = Circle(radius=0.3, color=YELLOW, fill_opacity=0)
        add_sign = Text("+", font_size=30, color=YELLOW)
        add_node = VGroup(add_circle, add_sign)
        add_node.move_to(line_from_att.get_end())
        # Path 2: Residual Connection (Bypassing Attention)
        # It needs to go around. We use a curved path.
        # Start at start_point, curve left/around, end at add_node
        path_points = [
            start_point,
            start_point + RIGHT * 3.5, # Move right
            add_node.get_right() + RIGHT * 0.5, # Move up/right
            add_node.get_right() # Connect to add node
        ]
        # Drawing the residual line using cubic bezier logic manually with Line/Arc or just simple lines
        # Let's use simple orthogonal lines for a schematic look
        res_line_1 = Line(start_point, start_point + RIGHT * 4)
        res_line_2 = Line(start_point + RIGHT * 4, add_node.get_center() + RIGHT * 4 + UP * 0) # Just a vertical shift helper
        # Actually, let's make it a nice C-shape around the block
        # Better visual:
        # Input splits:
        # 1. Straight up to Attention
        # 2. Curves around to Add Node
        # Re-layout for the "Zoomed" look
        detailed_att = att_block.copy() # Keep the one on screen
        # The Norm Box (The "Norm" part of Add & Norm)
        norm_rect_detail = Rectangle(width=3, height=0.8, color=YELLOW, fill_opacity=0.5)
        norm_txt_detail = Text("Layer Norm", font_size=20)
        norm_detail_block = VGroup(norm_rect_detail, norm_txt_detail)
        norm_detail_block.next_to(add_node, UP, buff=0.5)
        # Connection from Add to Norm
        line_add_to_norm = Line(add_node.get_top(), norm_detail_block.get_bottom())
        # Visualizing the transformation from the simple "Add & Norm" box to this detailed system
        # Group representing the internal logic of "Add & Norm"
        # The residual line starts before attention, but visually we often show it wrapping around
        residual_arrow = CurvedArrow(
            start_point, 
            add_node.get_left(), 
            angle=PI/2, 
            color=YELLOW
        )
        # Narration: "Zoom in to show this structure..."
        # Transform the simple 'an_block' into the 'norm_detail_block' + 'add_node'
        # And show the lines appearing
        self.play(
            ReplacementTransform(an_block, VGroup(norm_detail_block, add_node)),
            Create(line_to_att),
            Create(line_from_att),
            Create(line_add_to_norm),
            run_time=2
        )
        # Animate the Residual Connection specifically
        res_label = Text("Residual Connection", font_size=18, color=YELLOW).next_to(residual_arrow, LEFT)
        self.play(
            Create(residual_arrow),
            Write(res_label),
            run_time=2
        )
        # Highlight the flow: Input -> Attention + Residual -> Norm
        flow_dot_main = Dot(color=WHITE).move_to(start_point)
        flow_dot_res = Dot(color=YELLOW).move_to(start_point)
        self.play(
            flow_dot_main.animate.move_to(add_node.get_bottom()),
            MoveAlongPath(flow_dot_res, residual_arrow),
            run_time=2
        )
        self.play(
            FadeOut(flow_dot_main),
            FadeOut(flow_dot_res),
            Indicate(norm_detail_block, color=WHITE),
            run_time=1
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.852
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
