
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
        # SETUP: Split Screen & Titles
        # ---------------------------------------------------------
        divider = Line(UP * 4, DOWN * 4, color=GREY)
        left_title = Text("Standard (Next-Token)", font_size=24, color=BLUE).to_edge(UP).shift(LEFT * 3.5)
        right_title = Text("Multi-Token Prediction", font_size=24, color=TEAL).to_edge(UP).shift(RIGHT * 3.5)
        self.play(
            Create(divider),
            Write(left_title),
            Write(right_title),
            run_time=1.5,
            rate_func=smooth
        )
        # ---------------------------------------------------------
        # LEFT SIDE: The "Robot" (Sequential Processing)
        # ---------------------------------------------------------
        # Visual: A geometric robot head
        robot_head = RoundedRectangle(corner_radius=0.2, height=1.5, width=1.5, color=BLUE)
        robot_eyes = VGroup(
            Circle(radius=0.15, color=BLUE_A, fill_opacity=1).shift(UL * 0.3),
            Circle(radius=0.15, color=BLUE_A, fill_opacity=1).shift(UR * 0.3)
        )
        robot_mouth = Line(DL * 0.3, DR * 0.3, color=BLUE_A)
        robot = VGroup(robot_head, robot_eyes, robot_mouth).shift(LEFT * 3.5, UP * 0.5)
        # Visual: Text box for typing
        output_box = Rectangle(height=0.8, width=3, color=GREY).next_to(robot, DOWN, buff=0.5)
        # Tokens to be typed one by one
        token1 = MathTex(r"w_{t+1}", color=WHITE).scale(0.8).move_to(output_box).shift(LEFT * 0.8)
        token2 = MathTex(r"w_{t+2}", color=WHITE).scale(0.8).move_to(output_box)
        token3 = MathTex(r"w_{t+3}", color=WHITE).scale(0.8).move_to(output_box).shift(RIGHT * 0.8)
        self.play(Create(robot), Create(output_box), run_time=1.5)
        # Animation: Robot "thinks" then produces one token, stops, produces next
        # Narration: "Instead of just asking the model to guess the immediate next word..."
        self.play(Flash(robot, color=YELLOW, line_length=0.2), run_time=0.5)
        self.play(Write(token1), run_time=1)
        self.wait(0.5)
        self.play(Flash(robot, color=YELLOW, line_length=0.2), run_time=0.5)
        self.play(Write(token2), run_time=1)
        self.wait(0.5)
        self.play(Flash(robot, color=YELLOW, line_length=0.2), run_time=0.5)
        self.play(Write(token3), run_time=1)
        # ---------------------------------------------------------
        # RIGHT SIDE: The "Chess Player" (Lookahead/Parallel)
        # ---------------------------------------------------------
        # Visual: A geometric "Brain" / Player
        brain_outline = Circle(radius=0.8, color=TEAL).shift(RIGHT * 3.5, UP * 0.5)
        brain_nodes = VGroup(*[
            Dot(radius=0.05, color=TEAL_A).move_to(brain_outline.get_center() + np.array([np.cos(theta)*0.4, np.sin(theta)*0.4, 0]))
            for theta in np.linspace(0, 2*PI, 6, endpoint=False)
        ])
        connections = VGroup(*[
            Line(brain_nodes[i].get_center(), brain_nodes[(i+2)%6].get_center(), stroke_width=1, color=TEAL_E)
            for i in range(6)
        ])
        player = VGroup(brain_outline, connections, brain_nodes)
        # Visual: A mini chess board representation (3x3 grid)
        board = VGroup(*[Square(side_length=0.4, color=WHITE, stroke_width=1) for _ in range(9)])
        board.arrange_in_grid(3, 3, buff=0).next_to(player, DOWN, buff=0.5)
        self.play(Create(player), Create(board), run_time=1.5)
        # Narration: "It’s like a chess player who visualizes the next three moves..."
        # Ghost pieces (Circles) appearing in a sequence path
        move1 = Circle(radius=0.15, color=GOLD, fill_opacity=0.5).move_to(board[6]) # DOWN Left
        move2 = Circle(radius=0.15, color=GOLD, fill_opacity=0.5).move_to(board[4]) # ORIGIN
        move3 = Circle(radius=0.15, color=GOLD, fill_opacity=0.5).move_to(board[2]) # UP Right
        path_arrow1 = Arrow(move1.get_center(), move2.get_center(), buff=0, color=GOLD, stroke_width=2, max_tip_length_to_length_ratio=0.2)
        path_arrow2 = Arrow(move2.get_center(), move3.get_center(), buff=0, color=GOLD, stroke_width=2, max_tip_length_to_length_ratio=0.2)
        # Key difference: The Plan appears ALL AT ONCE (or extremely fast sequence)
        thought_bubble = VGroup(move1, move2, move3, path_arrow1, path_arrow2)
        self.play(
            FadeIn(thought_bubble, shift=UP * 0.2),
            player.animate.set_color(YELLOW),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(1)
        # ---------------------------------------------------------
        # OVERLAY: Diagrammatic Explanation
        # ---------------------------------------------------------
        # Narration: "...predict the next word, and the one after that... all at the same time."
        # Fade out purely illustrative elements
        self.play(
            FadeOut(robot), FadeOut(output_box), FadeOut(token1), FadeOut(token2), FadeOut(token3),
            FadeOut(player), FadeOut(board), FadeOut(thought_bubble),
            FadeOut(divider), FadeOut(left_title), FadeOut(right_title),
            run_time=1
        )
        # Create the technical diagram
        # Central Input Node
        input_node = Circle(radius=0.6, color=WHITE, fill_color=BLACK, fill_opacity=1).move_to(DOWN * 2)
        input_label = MathTex(r"w_t", font_size=40).move_to(input_node)
        input_group = VGroup(input_node, input_label)
        # Output Nodes (Branching)
        out_node_1 = Circle(radius=0.5, color=TEAL).move_to(UP * 1.5 + LEFT * 2.5)
        out_node_2 = Circle(radius=0.5, color=TEAL).move_to(UP * 1.5)
        out_node_3 = Circle(radius=0.5, color=TEAL).move_to(UP * 1.5 + RIGHT * 2.5)
        out_label_1 = MathTex(r"w_{t+1}", font_size=36).move_to(out_node_1)
        out_label_2 = MathTex(r"w_{t+2}", font_size=36).move_to(out_node_2)
        out_label_3 = MathTex(r"w_{t+3}", font_size=36).move_to(out_node_3)
        out_group = VGroup(out_node_1, out_node_2, out_node_3, out_label_1, out_label_2, out_label_3)
        # Arrows connecting Input to ALL outputs
        arrow1 = Arrow(input_node.get_top(), out_node_1.get_bottom(), color=GREY)
        arrow2 = Arrow(input_node.get_top(), out_node_2.get_bottom(), color=GREY)
        arrow3 = Arrow(input_node.get_top(), out_node_3.get_bottom(), color=GREY)
        arrows = VGroup(arrow1, arrow2, arrow3)
        # Animate the appearance
        self.play(FadeIn(input_group, shift=UP), run_time=1)
        # "Branching" animation - Simultaneous prediction
        self.play(
            GrowArrow(arrow1),
            GrowArrow(arrow2),
            GrowArrow(arrow3),
            run_time=1,
            rate_func=linear
        )
        self.play(
            FadeIn(out_group, scale=0.8),
            run_time=1
        )
        # Highlight the "Parallel" nature
        highlight_rect = SurroundingRectangle(out_group, color=YELLOW, buff=0.2)
        label_mtp = Text("Simultaneous Loss Calculation", font_size=32, color=YELLOW).next_to(highlight_rect, UP)
        self.play(
            Create(highlight_rect),
            Write(label_mtp),
            run_time=2
        )
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 22.988
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
