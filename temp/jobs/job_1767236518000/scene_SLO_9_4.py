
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
                # Scene 9: Uses of Acids, Bases, and Salts in Daily Life - Part 4
        # Duration: ~15.644 seconds
        # 1. SETUP: Define Objects for Scene 1 (Bathroom Cleaner)
        # Geometric representation of a cleaner bottle
        bottle_body = RoundedRectangle(corner_radius=0.4, height=3, width=1.5, color=BLUE, fill_opacity=0.5)
        bottle_neck = Rectangle(height=0.8, width=0.5, color=BLUE, fill_opacity=0.5).next_to(bottle_body, UP, buff=0)
        bottle_cap = Rectangle(height=0.4, width=0.7, color=RED, fill_opacity=1).next_to(bottle_neck, UP, buff=0)
        label_text = Text("Cleaner", font_size=20, color=WHITE).move_to(bottle_body.get_center())
        bottle_group = VGroup(bottle_body, bottle_neck, bottle_cap, label_text).move_to(LEFT * 3)
        # Chemical Formula for Cleaner
        hcl_text = MathTex(r"HCl", color=YELLOW).scale(1.5).next_to(bottle_group, RIGHT, buff=1)
        hcl_name = Text("Hydrochloric Acid", font_size=24, color=YELLOW).next_to(hcl_text, DOWN)
        # Fumes effect (Circles fading up)
        fume1 = Circle(radius=0.1, color=GREY, fill_opacity=0.3).move_to(bottle_cap.get_top() + UP * 0.2)
        fume2 = Circle(radius=0.15, color=GREY, fill_opacity=0.3).move_to(bottle_cap.get_top() + UP * 0.5 + RIGHT * 0.1)
        fume3 = Circle(radius=0.1, color=GREY, fill_opacity=0.3).move_to(bottle_cap.get_top() + UP * 0.8 + LEFT * 0.1)
        fumes = VGroup(fume1, fume2, fume3)
        # 2. SETUP: Define Objects for Scene 2 (Battery)
        # Geometric representation of a car battery
        battery_box = Rectangle(height=2.5, width=3.5, color=GREY, fill_opacity=0.8).move_to(RIGHT * 3)
        terminal_pos = Square(side_length=0.4, color=RED, fill_opacity=1).next_to(battery_box, UP, buff=0).shift(LEFT * 1)
        terminal_neg = Square(side_length=0.4, color=BLACK, fill_opacity=1).next_to(battery_box, UP, buff=0).shift(RIGHT * 1)
        plus_sign = MathTex(r"+", color=WHITE).move_to(terminal_pos)
        minus_sign = MathTex(r"-", color=WHITE).move_to(terminal_neg)
        battery_group = VGroup(battery_box, terminal_pos, terminal_neg, plus_sign, minus_sign)
        # Chemical Formula for Battery Acid
        h2so4_text = MathTex(r"H_2SO_4", color=GREEN).scale(1.5).move_to(hcl_text.get_center())
        h2so4_name = Text("Sulphuric Acid", font_size=24, color=GREEN).next_to(h2so4_text, DOWN)
        # 3. SETUP: Molecule Visualization (H2SO4)
        # Central Sulfur
        atom_s = Circle(radius=0.4, color=YELLOW, fill_opacity=1).move_to(ORIGIN)
        label_s = Text("S", font_size=24, color=BLACK).move_to(atom_s)
        # Oxygens
        atom_o_up = Circle(radius=0.3, color=RED, fill_opacity=1).next_to(atom_s, UP, buff=0.5)
        atom_o_down = Circle(radius=0.3, color=RED, fill_opacity=1).next_to(atom_s, DOWN, buff=0.5)
        atom_o_left = Circle(radius=0.3, color=RED, fill_opacity=1).next_to(atom_s, LEFT, buff=0.5)
        atom_o_right = Circle(radius=0.3, color=RED, fill_opacity=1).next_to(atom_s, RIGHT, buff=0.5)
        # Hydrogens
        atom_h_left = Circle(radius=0.2, color=WHITE, fill_opacity=1).next_to(atom_o_left, LEFT, buff=0.2)
        atom_h_right = Circle(radius=0.2, color=WHITE, fill_opacity=1).next_to(atom_o_right, RIGHT, buff=0.2)
        # Bonds
        bond_up = Line(atom_s.get_top(), atom_o_up.get_bottom())
        bond_down = Line(atom_s.get_bottom(), atom_o_down.get_top())
        bond_left = Line(atom_s.get_left(), atom_o_left.get_right())
        bond_right = Line(atom_s.get_right(), atom_o_right.get_left())
        bond_h_left = Line(atom_o_left.get_left(), atom_h_left.get_right())
        bond_h_right = Line(atom_o_right.get_right(), atom_h_right.get_left())
        molecule_group = VGroup(
            bond_up, bond_down, bond_left, bond_right, bond_h_left, bond_h_right,
            atom_s, label_s, atom_o_up, atom_o_down, atom_o_left, atom_o_right, atom_h_left, atom_h_right
        ).scale(0.7).move_to(UP * 1.5)
        # Safety Warning
        warning_tri = Triangle(color=YELLOW, fill_opacity=0.2).scale(0.5).move_to(DOWN * 2)
        warning_mark = Text("!", color=YELLOW, font_size=40).move_to(warning_tri)
        safety_text = Text("Strong Acid: Use Gloves", color=RED, font_size=24).next_to(warning_tri, RIGHT)
        safety_group = VGroup(warning_tri, warning_mark, safety_text)
        # --- ANIMATION SEQUENCE ---
        # Part 1: Bathroom Cleaner (HCl) [0s - 5s]
        self.play(DrawBorderThenFill(bottle_group), run_time=1.5)
        self.play(
            Write(hcl_text),
            FadeIn(hcl_name, shift=UP),
            run_time=1.5
        )
        # Fumes animation to show volatility/strength
        self.play(
            FadeIn(fumes, shift=UP * 0.5, scale=1.2),
            rate_func=linear,
            run_time=1.5
        )
        self.play(FadeOut(fumes), run_time=0.5)
        # Part 2: Transition to Battery (H2SO4) [5s - 10s]
        # Move HCL out, transform text, bring battery in
        self.play(
            FadeOut(bottle_group, shift=LEFT),
            FadeOut(hcl_name),
            ReplacementTransform(hcl_text, h2so4_text),
            FadeIn(battery_group, shift=LEFT),
            run_time=2.0
        )
        self.play(Write(h2so4_name), run_time=1.0)
        self.wait(2.0)
        # Part 3: Structure and Safety [10s - 15.6s]
        # Show molecular structure and safety warning
        self.play(
            battery_group.animate.to_edge(DL).scale(0.6),
            h2so4_text.animate.to_edge(UL).scale(0.8),
            h2so4_name.animate.next_to(h2so4_text.get_corner(DR), RIGHT).scale(0.8),
            run_time=1.5
        )
        self.play(Create(molecule_group), run_time=2.0)
        self.play(
            FadeIn(safety_group, shift=UP),
            Flash(warning_tri, color=RED, line_length=0.2),
            run_time=1.5
        )
        self.wait(0.644)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.644
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
