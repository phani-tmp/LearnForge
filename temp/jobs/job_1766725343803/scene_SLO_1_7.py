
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
                # --- CONFIGURATION ---
        # Colors
        COLOR_COMPETITOR = RED_E
        COLOR_DEEPSEEK = TEAL_E
        COLOR_MONEY = GOLD
        COLOR_CHIP = GREEN_B
        # --- PART 1: THE COST GRAPH (0s - 7s) ---
        # "The result of all this smart engineering? A total training cost of just under 6 million dollars."
        # Axes
        ax_origin = DL * 2 + LEFT
        x_axis = Line(start=ax_origin, end=ax_origin + RIGHT * 6, color=GREY)
        y_axis = Line(start=ax_origin, end=ax_origin + UP * 5, color=GREY)
        axes = VGroup(x_axis, y_axis)
        # Bars
        # Competitor Bar (Tall)
        bar_comp_height = 4.5
        bar_comp = Rectangle(width=1.5, height=bar_comp_height, fill_color=COLOR_COMPETITOR, fill_opacity=0.9, color=WHITE)
        bar_comp.move_to(ax_origin + RIGHT * 1.5 + UP * (bar_comp_height / 2), coor_mask=np.array([1, 1, 0]))
        bar_comp.align_to(ax_origin, DOWN)
        lbl_comp = MathTex(r"\text{Others}", color=RED_A).next_to(bar_comp, DOWN)
        val_comp = MathTex(r"\approx \$100\text{M}+", color=RED_A).next_to(bar_comp, UP)
        # DeepSeek Bar (Short)
        bar_ds_height = 0.3 # Scale relative to 4.5
        bar_ds = Rectangle(width=1.5, height=bar_ds_height, fill_color=COLOR_DEEPSEEK, fill_opacity=1, color=WHITE)
        bar_ds.move_to(ax_origin + RIGHT * 4.5 + UP * (bar_ds_height / 2), coor_mask=np.array([1, 1, 0]))
        bar_ds.align_to(ax_origin, DOWN)
        lbl_ds = MathTex(r"\text{DeepSeek}", color=TEAL_A).next_to(bar_ds, DOWN)
        val_ds = MathTex(r"\$5.6\text{M}", color=TEAL_A).next_to(bar_ds, UP)
        # Animation Group 1
        self.play(Create(axes), run_time=1)
        self.play(
            GrowFromEdge(bar_comp, DOWN),
            Write(lbl_comp),
            run_time=1.5,
            rate_func=linear
        )
        self.play(FadeIn(val_comp, shift=UP), run_time=0.5)
        self.play(
            GrowFromEdge(bar_ds, DOWN),
            Write(lbl_ds),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(Write(val_ds), run_time=0.5)
        self.wait(2) # "Shockingly affordable"
        # Cleanup Part 1
        graph_group = VGroup(axes, bar_comp, bar_ds, lbl_comp, lbl_ds, val_comp, val_ds)
        # --- PART 2: THE SCALE (7s - 14s) ---
        # "Yet, it performs comparably... tipping towards the brain."
        # Scale parts
        fulcrum = Triangle(color=WHITE, fill_opacity=1, fill_color=GREY).scale(0.5).shift(DOWN * 1)
        beam = Line(start=LEFT*3, end=RIGHT*3, color=WHITE, stroke_width=8).next_to(fulcrum, UP, buff=0)
        # Left Pan (Money)
        pan_l_line = Line(beam.get_start(), beam.get_start() + DOWN*1.5, color=GREY)
        money_bag = VGroup(
            Circle(radius=0.6, fill_color=COLOR_MONEY, fill_opacity=0.8, color=GOLD_E),
            MathTex(r"\$", color=BLACK).scale(1.5)
        ).next_to(pan_l_line, DOWN, buff=0)
        group_left = VGroup(pan_l_line, money_bag)
        # Right Pan (Brain/Chip)
        pan_r_line = Line(beam.get_end(), beam.get_end() + DOWN*1.5, color=GREY)
        chip_body = Square(side_length=1.2, fill_color=COLOR_CHIP, fill_opacity=0.9, color=WHITE)
        chip_lines = VGroup(
            Line(UP*0.4, DOWN*0.4), Line(LEFT*0.4, RIGHT*0.4),
            Circle(radius=0.2, color=WHITE)
        ).move_to(chip_body)
        chip = VGroup(chip_body, chip_lines).next_to(pan_r_line, DOWN, buff=0)
        group_right = VGroup(pan_r_line, chip)
        # Transition to Scale
        self.play(
            ReplacementTransform(graph_group, VGroup(fulcrum, beam)),
            FadeIn(group_left),
            FadeIn(group_right),
            run_time=1.5
        )
        # Tipping Animation (Smart Architecture > Raw Spending)
        # Rotate beam and move pans
        rotation_angle = -20 * DEGREES # Tip right side down
        self.play(
            Rotate(beam, rotation_angle, about_point=beam.get_center()),
            # Calculate manual displacement for pans based on rotation
            group_left.animate.shift(UP * 1.0 + LEFT * 0.2), # Approx visual shift
            group_right.animate.shift(DOWN * 1.0 + LEFT * 0.2),
            money_bag.animate.scale(0.8), # Money looks smaller/less significant
            chip.animate.scale(1.2).set_color(GREEN_A), # Chip glows/grows
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(1)
        # --- PART 3: FINAL BADGE (14s - 21.5s) ---
        # "It proves that smart architecture beats raw spending power."
        scale_group = VGroup(fulcrum, beam, group_left, group_right)
        # Final Logo Elements
        logo_text = MathTex(r"\textbf{DeepSeek-V3}", color=BLUE_C).scale(2)
        # Icons around
        icon_code = MathTex(r"\texttt{</>}", color=YELLOW).scale(1.2).next_to(logo_text, UP, buff=1)
        icon_math = MathTex(r"\int f(x)", color=RED).scale(1.2).next_to(logo_text, DL, buff=1)
        icon_chat = MathTex(r"\dots", color=GREEN).scale(1.5).next_to(logo_text, DR, buff=1)
        # Put chat in a bubble
        chat_bubble = Circle(color=GREEN).surround(icon_chat)
        icon_chat_grp = VGroup(icon_chat, chat_bubble)
        # High Performance Badge
        badge_box = RoundedRectangle(corner_radius=0.2, width=6, height=1, color=GOLD)
        badge_text = MathTex(r"\text{High Performance}", color=GOLD).scale(0.8)
        badge = VGroup(badge_box, badge_text).next_to(logo_text, DOWN, buff=2)
        # Transition
        self.play(
            FadeOut(scale_group, shift=DOWN),
            run_time=1
        )
        self.play(
            Write(logo_text),
            run_time=1.5
        )
        self.play(
            FadeIn(icon_code, shift=DOWN),
            FadeIn(icon_math, shift=UR),
            FadeIn(icon_chat_grp, shift=UL),
            run_time=1.5
        )
        self.play(
            Create(badge_box),
            Write(badge_text),
            run_time=1.5
        )
        # Subtle glow to finish
        self.play(
            Indicate(badge, color=WHITE, scale_factor=1.05),
            run_time=1.5
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
