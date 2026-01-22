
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
        # ASSETS & SETUP
        # ---------------------------------------------------------
        # 1. Chemical Equation
        # HCl + NaOH -> NaCl + H2O
        equation = MathTex(
            r"HCl", r"+", r"NaOH", r"\rightarrow", r"NaCl", r"+", r"H_2O"
        ).scale(1.2)
        # Color coding
        equation.set_color_by_tex("HCl", RED)       # Acid
        equation.set_color_by_tex("NaOH", BLUE)     # Base
        equation.set_color_by_tex("NaCl", WHITE)    # Salt
        equation.set_color_by_tex("H_2O", TEAL)     # Water
        # 2. Conceptual Icons
        # Lemon (Acid)
        lemon_body = Circle(radius=0.4, color=YELLOW, fill_opacity=0.8)
        lemon_leaf = Ellipse(width=0.2, height=0.1, color=GREEN, fill_opacity=1).move_to(lemon_body.get_top())
        lemon_icon = VGroup(lemon_body, lemon_leaf)
        # Soap (Base)
        soap_icon = RoundedRectangle(corner_radius=0.1, width=0.8, height=0.5, color=BLUE_D, fill_opacity=0.8)
        # Salt Pile (Product)
        salt_crystals_icon = VGroup()
        for i in range(6):
            sq = Square(side_length=0.15, color=WHITE, fill_opacity=0.9)
            sq.move_to(ORIGIN + RIGHT * (i % 3 * 0.1) + UP * (i // 3 * 0.1))
            salt_crystals_icon.add(sq)
        salt_crystals_icon.ORIGIN()
        # Water Drop (Product)
        water_drop = VGroup(
            Triangle(color=TEAL, fill_opacity=0.8).scale(0.2).rotate(PI),
            Circle(radius=0.21, color=TEAL, fill_opacity=0.8).shift(DOWN*0.1)
        ).ORIGIN()
        # Group icons for alignment
        icons = VGroup(lemon_icon, soap_icon, salt_crystals_icon, water_drop)
        # 3. Beaker Setup
        beaker_glass = VGroup(
            Line(UL, DL),
            Line(DL, DR),
            Line(DR, UR)
        ).set_stroke(width=4, color=GREY_A).scale(1.5)
        beaker_glass.move_to(DOWN * 1.5)
        # Initial Liquid (Mixture of HCl and NaOH - Neutralizing)
        liquid_height_start = 1.8
        liquid = Rectangle(
            width=beaker_glass.width - 0.1, 
            height=liquid_height_start, 
            color=TEAL_E, 
            fill_opacity=0.6,
            stroke_width=0
        )
        liquid.move_to(beaker_glass.get_bottom() + UP * (liquid_height_start / 2 + 0.05))
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # Scene Start: Beaker is present (continuation logic)
        self.add(beaker_glass, liquid)
        self.wait(1)
        # Narration: "Oka Acid mariyu oka Base kalisinappudu..."
        # Action: Show Equation appearing above
        equation.to_edge(UP)
        self.play(Write(equation), run_time=2, rate_func=linear)
        # Action: Show Icons appearing below specific parts of the equation
        # Position icons relative to equation parts
        lemon_icon.next_to(equation[0], DOWN, buff=0.5)
        soap_icon.next_to(equation[2], DOWN, buff=0.5)
        salt_crystals_icon.next_to(equation[4], DOWN, buff=0.5)
        water_drop.next_to(equation[6], DOWN, buff=0.5)
        self.play(
            FadeIn(lemon_icon, shift=UP),
            FadeIn(soap_icon, shift=UP),
            run_time=1.5,
            rate_func=smooth
        )
        # Narration: "...Chemical Reaction jaripi Salt ni tayaru chestayi."
        # Show result icons
        self.play(
            TransformFromCopy(lemon_icon, salt_crystals_icon), # Abstract transform idea
            TransformFromCopy(soap_icon, water_drop),
            FadeIn(salt_crystals_icon),
            FadeIn(water_drop),
            run_time=2,
            rate_func=smooth
        )
        # Narration: "Udaharanaki, Hydrochloric Acid ni Caustic Soda tho kalipithe..."
        # Highlight HCl and NaOH in equation
        self.play(
            Indicate(equation[0], color=RED),
            Indicate(equation[2], color=BLUE),
            run_time=2
        )
        # Clean up icons to focus on beaker
        self.play(
            FadeOut(icons),
            run_time=1
        )
        # Narration: "...manam roju tine uppu, ante 'Sodium Chloride' tayaravtundi."
        # Action: Evaporation in the beaker
        # Create salt crystals at the DOWN of the beaker (initially invisible)
        real_salt = VGroup(*[
            Square(side_length=0.1, color=WHITE, fill_opacity=0.8)
            .rotate(angle)
            .move_to(beaker_glass.get_bottom() + UP * 0.15 + RIGHT * x_pos)
            for x_pos, angle in zip(
                [-0.8, -0.5, -0.2, 0.1, 0.4, 0.7, -0.6, -0.3, 0, 0.3, 0.6], 
                [0, 0.2, -0.1, 0.3, -0.2, 0.1, 0.5, -0.3, 0.1, -0.1, 0]
            )
        ])
        # Target liquid (very low level)
        liquid_height_end = 0.2
        target_liquid = Rectangle(
            width=beaker_glass.width - 0.1, 
            height=liquid_height_end, 
            color=TEAL_E, 
            fill_opacity=0.3, # Fading out
            stroke_width=0
        )
        target_liquid.move_to(beaker_glass.get_bottom() + UP * (liquid_height_end / 2 + 0.05))
        # Steam lines
        steam_lines = VGroup()
        for i in range(5):
            line = Line(UP*0.2, UP*0.8).set_stroke(color=WHITE, opacity=0.5)
            line.move_to(liquid.get_top() + RIGHT * (i*0.5 - 1))
            steam_lines.add(line)
        # Animation: Liquid lowers, Steam rises, Salt appears
        self.play(
            Transform(liquid, target_liquid),
            FadeIn(real_salt, shift=DOWN),
            FadeIn(steam_lines, shift=UP),
            run_time=4,
            rate_func=linear
        )
        # Steam fading out loop (short visual effect)
        self.play(
            steam_lines.animate.shift(UP * 0.5).set_opacity(0),
            run_time=1.5,
            rate_func=smooth
        )
        # Final emphasis on the Salt equation part and the beaker crystals
        box = SurroundingRectangle(equation[4], color=YELLOW, buff=0.1)
        self.play(
            Create(box),
            real_salt.animate.set_color(YELLOW),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1.9)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.908
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
