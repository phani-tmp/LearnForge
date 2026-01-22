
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
                # --- SCENE CONFIGURATION ---
        # Duration: ~23.4 seconds
        # Theme: Blue/Teal/Dark Grey
        # --- PART 1: THE GHOST TYPING (Approx 8s) ---
        # Setup Text Area
        screen_rect = Rectangle(width=10, height=2, color=BLUE, fill_opacity=0.1)
        screen_rect.to_edge(UP, buff=1)
        # Text components
        # Using Tex for text mode, MathTex for math symbols later
        t1 = Tex(r"The model ").scale(1.2)
        t2 = Tex(r"plans ").scale(1.2)
        t3 = Tex(r"ahead.").scale(1.2)
        # Arrange them visually
        text_group = VGroup(t1, t2, t3).arrange(RIGHT, buff=0.15)
        text_group.move_to(screen_rect.get_center())
        # Align properly
        t2.align_to(t1, DOWN)
        t3.align_to(t1, DOWN)
        # Cursor
        cursor = Rectangle(width=0.05, height=0.6, color=YELLOW, fill_opacity=1)
        cursor.next_to(t1, RIGHT, buff=0.05)
        # Animation Sequence
        self.play(Create(screen_rect), run_time=1, rate_func=smooth)
        # Type "The model "
        self.play(
            Write(t1),
            cursor.animate.next_to(t1, RIGHT, buff=0.05),
            run_time=1.5,
            rate_func=linear
        )
        # Ghost Effect: Show "plans ahead" semi-transparently and colored
        t2_ghost = t2.copy().set_opacity(0.4).set_color(TEAL)
        t3_ghost = t3.copy().set_opacity(0.4).set_color(TEAL)
        self.play(
            FadeIn(t2_ghost, shift=RIGHT*0.2),
            FadeIn(t3_ghost, shift=RIGHT*0.2),
            run_time=1,
            rate_func=smooth
        )
        # Cursor moves through ghost text, turning it solid White
        self.play(
            ReplacementTransform(t2_ghost, t2),
            cursor.animate.next_to(t2, RIGHT, buff=0.05),
            run_time=0.8,
            rate_func=smooth
        )
        self.play(
            ReplacementTransform(t3_ghost, t3),
            cursor.animate.next_to(t3, RIGHT, buff=0.05),
            run_time=0.8,
            rate_func=smooth
        )
        # Cursor blinks then fades
        self.play(
            FadeOut(cursor),
            FadeOut(screen_rect),
            run_time=0.5
        )
        # --- PART 2: THE TOKEN DIAGRAM (Approx 10s) ---
        # Transition text to nodes
        # t1 ("The model") -> Current Token node
        # t2, t3 -> Future Token nodes
        current_node = Circle(radius=0.6, color=BLUE, fill_opacity=0.2)
        current_label = MathTex(r"t_0").move_to(current_node)
        current_group = VGroup(current_node, current_label).move_to(LEFT * 4)
        future_node_1 = Circle(radius=0.6, color=TEAL, fill_opacity=0.2)
        future_label_1 = MathTex(r"t_1").move_to(future_node_1)
        future_group_1 = VGroup(future_node_1, future_label_1).move_to(LEFT * 1)
        future_node_2 = Circle(radius=0.6, color=TEAL, fill_opacity=0.2)
        future_label_2 = MathTex(r"t_2").move_to(future_node_2)
        future_group_2 = VGroup(future_node_2, future_label_2).move_to(RIGHT * 2)
        future_node_3 = Circle(radius=0.6, color=TEAL, fill_opacity=0.2)
        future_label_3 = MathTex(r"t_3").move_to(future_node_3)
        future_group_3 = VGroup(future_node_3, future_label_3).move_to(RIGHT * 5)
        # Transform text to nodes
        self.play(
            ReplacementTransform(t1, current_group),
            ReplacementTransform(t2, future_group_1),
            ReplacementTransform(t3, future_group_2),
            FadeIn(future_group_3),
            run_time=2,
            rate_func=smooth
        )
        # Labels
        lbl_current = Tex("Current Token").scale(0.6).next_to(current_node, DOWN)
        lbl_mtp = Tex("Multi-Token Prediction").scale(0.6).next_to(future_group_2, DOWN).shift(LEFT * 1.5)
        self.play(Write(lbl_current), Write(lbl_mtp), run_time=1)
        # Draw connections
        # 1. Standard connection (t0 -> t1)
        arrow_main = Arrow(current_node.get_right(), future_node_1.get_left(), color=GREY, buff=0.1)
        # 2. MTP connections (t0 -> t2, t0 -> t3) - Curved arrows representing parallel prediction heads
        arrow_skip_1 = CurvedArrow(
            current_node.get_top(), 
            future_node_2.get_top(), 
            angle=-PI/4, 
            color=GOLD
        )
        arrow_skip_2 = CurvedArrow(
            current_node.get_top(), 
            future_node_3.get_top(), 
            angle=-PI/3, 
            color=GOLD
        )
        # Animate arrows
        self.play(Create(arrow_main), run_time=1)
        self.play(
            Create(arrow_skip_1),
            Create(arrow_skip_2),
            run_time=2,
            rate_func=smooth
        )
        # Highlight the "Planning" aspect
        # Flash the future nodes simultaneously
        self.play(
            Indicate(future_group_1, color=YELLOW),
            Indicate(future_group_2, color=YELLOW),
            Indicate(future_group_3, color=YELLOW),
            run_time=1.5
        )
        # --- PART 3: DEEPER STRUCTURE (Approx 5.4s) ---
        # Add a brace to show they are learned together
        brace = Brace(VGroup(future_group_1, future_group_3), UP, buff=1.5)
        brace_text = brace.get_text("Deeper Structure / Planning")
        self.play(
            GrowFromCenter(brace),
            FadeIn(brace_text),
            run_time=1.5,
            rate_func=smooth
        )
        # Final glow/pulse on the source node showing it contains this info
        self.play(
            current_node.animate.set_fill(YELLOW, opacity=0.5),
            Wiggle(current_group),
            run_time=2
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 23.396
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
