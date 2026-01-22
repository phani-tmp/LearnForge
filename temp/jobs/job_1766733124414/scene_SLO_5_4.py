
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
                # --- Setup ---
        # Title
        title = Text("DeepSeek MTP: Causal Chain vs. Independent", font_size=36).to_edge(UP)
        self.play(Write(title), run_time=1.5)
        # --- Part 1: Independent Prediction (The "Bad" Way - Darts) ---
        # Narration: "Unlike some other approaches that might try to guess future tokens independently—like throwing three darts at once..."
        # Left side container for "Independent"
        left_group = VGroup()
        # The "Thrower" (Current State)
        current_state_bad = Circle(radius=0.5, color=GREY, fill_opacity=0.5).shift(LEFT * 4 + DOWN * 2)
        current_label_bad = MathTex(r"h_t", font_size=24).move_to(current_state_bad)
        # The Targets (Future Tokens)
        targets_bad = VGroup(*[Square(side_length=0.6, color=RED_B) for _ in range(3)])
        targets_bad.arrange(RIGHT, buff=0.8).shift(LEFT * 4 + UP * 1.5)
        target_labels = VGroup()
        for i, target in enumerate(targets_bad):
            lbl = MathTex(fr"t_{{+{i+1}}}?", font_size=24, color=RED_A).move_to(target)
            target_labels.add(lbl)
        label_independent = Text("Independent Prediction", font_size=24, color=RED).next_to(targets_bad, UP)
        self.play(
            Create(current_state_bad),
            Write(current_label_bad),
            Create(targets_bad),
            Write(target_labels),
            Write(label_independent),
            run_time=2
        )
        # The "Darts" (Arrows)
        darts = VGroup()
        for target in targets_bad:
            # Create arrows that start at current state and end near targets
            arrow = Arrow(
                start=current_state_bad.get_top(), 
                end=target.get_bottom() + DOWN*0.1, 
                buff=0.1, 
                color=RED, 
                max_tip_length_to_length_ratio=0.15
            )
            darts.add(arrow)
        # Animate darts appearing and moving simultaneously
        # We make them wiggle slightly to look "chaotic"
        self.play(GrowArrow(darts[0]), GrowArrow(darts[1]), GrowArrow(darts[2]), run_time=1.0, rate_func=linear)
        # Make them "miss" or wobble to show lack of coordination
        self.play(
            darts[0].animate.rotate(0.1, about_point=darts[0].get_start()),
            darts[1].animate.rotate(-0.1, about_point=darts[1].get_start()),
            darts[2].animate.shift(RIGHT * 0.1),
            run_time=1.0,
            rate_func=linear
        )
        cross_out = Line(start=targets_bad.get_corner(DL), end=targets_bad.get_corner(UR), color=RED, stroke_width=5).scale(1.2)
        self.play(Create(cross_out), run_time=0.5)
        # Fade out the "bad" example slightly to focus on the right
        bad_group = VGroup(current_state_bad, current_label_bad, targets_bad, target_labels, darts, label_independent, cross_out)
        self.play(bad_group.animate.set_opacity(0.3), run_time=1)
        # --- Part 2: Sequential Prediction (The DeepSeek Way - Chain) ---
        # Narration: "DeepSeek connects them. The prediction for the second future token depends on the prediction of the first."
        # Right side container
        start_pos_good = RIGHT * 3 + DOWN * 2
        current_state_good = Circle(radius=0.5, color=TEAL, fill_opacity=0.5).move_to(start_pos_good)
        current_label_good = MathTex(r"h_t", font_size=24).move_to(current_state_good)
        label_sequential = Text("Causal Chain", font_size=24, color=TEAL).move_to(RIGHT * 4 + UP * 2.5)
        self.play(
            Create(current_state_good),
            Write(current_label_good),
            Write(label_sequential),
            run_time=1.5
        )
        # Chain Links
        # Link 1
        link1_pos = RIGHT * 3 + DOWN * 0.5
        link1_box = RoundedRectangle(corner_radius=0.2, height=0.8, width=1.2, color=TEAL_B)
        link1_box.move_to(link1_pos)
        link1_txt = MathTex(r"t_{+1}", font_size=28).move_to(link1_box)
        arrow1 = Arrow(start=current_state_good.get_top(), end=link1_box.get_bottom(), color=TEAL, buff=0.1)
        self.play(GrowArrow(arrow1), run_time=0.8)
        self.play(Create(link1_box), Write(link1_txt), run_time=0.8)
        # "Locking" animation (flash)
        self.play(link1_box.animate.set_fill(TEAL, opacity=0.3), run_time=0.4)
        self.play(link1_box.animate.set_fill(TEAL, opacity=0.0), run_time=0.4)
        # Link 2 (Depends on Link 1)
        # Narration: "...we don't pick the third word of a sentence without knowing what the second word is..."
        link2_pos = RIGHT * 3 + UP * 1.0
        link2_box = RoundedRectangle(corner_radius=0.2, height=0.8, width=1.2, color=TEAL_B)
        link2_box.move_to(link2_pos)
        link2_txt = MathTex(r"t_{+2}", font_size=28).move_to(link2_box)
        # Arrow originates FROM Link 1, not from the bottom
        arrow2 = Arrow(start=link1_box.get_top(), end=link2_box.get_bottom(), color=TEAL, buff=0.1)
        self.play(GrowArrow(arrow2), run_time=0.8)
        self.play(Create(link2_box), Write(link2_txt), run_time=0.8)
        # Lock Link 2
        self.play(link2_box.animate.set_fill(TEAL, opacity=0.3), run_time=0.4)
        self.play(link2_box.animate.set_fill(TEAL, opacity=0.0), run_time=0.4)
        # --- Part 3: Technical Visualization (MTP Modules) ---
        # Narration: "This sequential dependency ensures the future plan is coherent."
        # Clear the board for the technical detail view
        self.play(
            FadeOut(bad_group),
            FadeOut(current_state_good), FadeOut(current_label_good),
            FadeOut(arrow1), FadeOut(arrow2),
            FadeOut(link1_box), FadeOut(link1_txt),
            FadeOut(link2_box), FadeOut(link2_txt),
            label_sequential.animate.to_edge(UP).shift(DOWN*0.5),
            FadeOut(title),
            run_time=1.5
        )
        # Setup MTP Module Logic
        # Shared Representation
        shared_rep = Rectangle(height=0.5, width=4, color=BLUE, fill_opacity=0.5).move_to(DOWN * 2)
        shared_txt = Text("Shared Transformer Output", font_size=20).move_to(shared_rep)
        # Modules
        m1 = Square(side_length=1.5, color=GREEN).move_to(LEFT * 2)
        m1_label = Text("MTP\nHead 1", font_size=20).move_to(m1)
        m2 = Square(side_length=1.5, color=GREEN).move_to(RIGHT * 2)
        m2_label = Text("MTP\nHead 2", font_size=20).move_to(m2)
        # Inputs from Shared
        arrow_up_1 = Arrow(shared_rep.get_top() + LEFT*2, m1.get_bottom(), color=BLUE)
        arrow_up_2 = Arrow(shared_rep.get_top() + RIGHT*2, m2.get_bottom(), color=BLUE)
        self.play(
            Create(shared_rep), Write(shared_txt),
            Create(m1), Write(m1_label),
            Create(m2), Write(m2_label),
            GrowArrow(arrow_up_1), GrowArrow(arrow_up_2),
            run_time=2
        )
        # The Critical Connection: Output of M1 feeds M2
        # Output token 1
        out_tok1 = MathTex(r"t_{+1}", color=YELLOW).next_to(m1, UP)
        self.play(Write(out_tok1), run_time=1)
        # Highlight the dependency: A line from out_tok1 curving into m2
        dependency_arrow = Arrow(
            start=out_tok1.get_right(),
            end=m2.get_left(),
            path_arc=-1.0, # Curve down
            color=YELLOW,
            stroke_width=4
        )
        dep_label = Text("Causal Connection", font_size=16, color=YELLOW).next_to(dependency_arrow, UP, buff=0.1)
        self.play(GrowArrow(dependency_arrow), Write(dep_label), run_time=2)
        # Show equation for M2
        eq_m2 = MathTex(r"P(t_{+2} | t_{+1}, h_t)", font_size=32, color=YELLOW)
        eq_m2.next_to(m2, UP)
        self.play(
            ReplacementTransform(VGroup(out_tok1.copy()), eq_m2), # Morph token 1 into the equation condition
            m2.animate.set_fill(GREEN, opacity=0.2),
            run_time=2
        )
        # Hold final state
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 29.684
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
