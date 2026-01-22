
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
                # Scene 2: The Magic Map for the Guessing Game - Part 2
        # Duration: ~8.66 seconds
        # 1. Create Schrödinger Character (Geometric/Cartoon style)
        # Head
        head = Circle(radius=0.4, color=WHITE, fill_opacity=1, fill_color=GREY_A)
        head.move_to(LEFT * 4 + UP * 1)
        # Glasses
        glasses_l = Circle(radius=0.1, color=BLACK).move_to(head.get_center() + LEFT*0.15 + UP*0.05)
        glasses_r = Circle(radius=0.1, color=BLACK).move_to(head.get_center() + RIGHT*0.15 + UP*0.05)
        bridge = Line(glasses_l.get_right(), glasses_r.get_left(), color=BLACK, stroke_width=2)
        glasses = VGroup(glasses_l, glasses_r, bridge)
        # Body
        body = Line(head.get_bottom(), head.get_bottom() + DOWN * 1.5, color=WHITE, stroke_width=4)
        arms = Line(body.get_center() + UP*0.2 + LEFT*0.5, body.get_center() + UP*0.2 + RIGHT*0.5, color=WHITE, stroke_width=4)
        legs = VGroup(
            Line(body.get_bottom(), body.get_bottom() + DOWN*0.8 + LEFT*0.3, color=WHITE, stroke_width=4),
            Line(body.get_bottom(), body.get_bottom() + DOWN*0.8 + RIGHT*0.3, color=WHITE, stroke_width=4)
        )
        erwin = VGroup(head, glasses, body, arms, legs)
        # 2. Create the Scroll (Rolled State)
        scroll_color = GOLD_A
        rolled_scroll = Rectangle(height=0.3, width=1.2, color=scroll_color, fill_opacity=1, fill_color=scroll_color)
        rolled_scroll.move_to(arms.get_right() + RIGHT * 0.2) # In hand
        # 3. Create the Scroll (Unrolled/Map State)
        # The parchment
        map_bg = Rectangle(height=4.5, width=6, color=scroll_color, fill_opacity=0.9, fill_color=GREY_A)
        map_bg.move_to(ORIGIN)
        # The "Grid" of the playroom
        grid = NumberPlane(
            x_range=[-3, 3, 1],
            y_range=[-2, 2, 1],
            background_line_style={"stroke_color": BLUE_E, "stroke_width": 2, "stroke_opacity": 0.5}
        )
        grid.match_height(map_bg).scale(0.9)
        grid.move_to(map_bg.get_center())
        # The "Glowing Treasure" (Probability Density Cloud)
        # Represented by concentric circles fading out
        glow_center = grid.c2p(1, 0.5)
        glow_1 = Circle(radius=0.2, color=TEAL, fill_opacity=0.8, fill_color=TEAL).move_to(glow_center)
        glow_2 = Circle(radius=0.6, color=TEAL, fill_opacity=0.4, fill_color=TEAL).move_to(glow_center)
        glow_3 = Circle(radius=1.2, color=TEAL, fill_opacity=0.1, fill_color=TEAL).move_to(glow_center)
        glow_group = VGroup(glow_3, glow_2, glow_1)
        # Combined Map Group
        magic_map = VGroup(map_bg, grid, glow_group)
        # 4. Math Symbols (floating dust motes)
        # Using MathTex as per Critical Requirements
        sym_psi = MathTex(r"\Psi", color=BLUE).scale(0.8)
        sym_int = MathTex(r"\int", color=BLUE).scale(0.8)
        sym_hbar = MathTex(r"\hbar", color=BLUE).scale(0.8)
        sym_prob = MathTex(r"|\Psi|^2", color=TEAL).scale(0.8)
        symbols = VGroup(sym_psi, sym_int, sym_hbar, sym_prob)
        # Position them randomly around the map center initially
        for sym in symbols:
            sym.move_to(glow_center)
        # ANIMATION SEQUENCE
        # 0.0s - 1.5s: Introduce Erwin and the rolled scroll
        self.play(
            FadeIn(erwin),
            FadeIn(rolled_scroll),
            run_time=1.5,
            rate_func=smooth
        )
        # 1.5s - 3.5s: Unroll the scroll into the map
        # We move Erwin slightly to the left to make room
        self.play(
            erwin.animate.shift(LEFT * 1),
            ReplacementTransform(rolled_scroll, magic_map),
            run_time=2.0,
            rate_func=smooth
        )
        # 3.5s - 5.5s: The map glows (The "Treasure" reveals itself)
        # Pulse the glow circles
        self.play(
            glow_1.animate.scale(1.2).set_opacity(1),
            glow_2.animate.scale(1.1).set_opacity(0.6),
            run_time=2.0,
            rate_func=linear # Continuous pulse feel
        )
        # 5.5s - 8.66s: Math symbols float out like dust motes
        # Define target positions for symbols
        targets = [
            glow_center + UP * 1.5 + RIGHT * 0.5,
            glow_center + UP * 1.0 + LEFT * 1.0,
            glow_center + DOWN * 1.2 + RIGHT * 1.0,
            glow_center + UP * 2.0
        ]
        anims = []
        for sym, target in zip(symbols, targets):
            anims.append(
                Create(sym, rate_func=smooth)
            )
            anims.append(
                sym.animate.move_to(target).set_opacity(0.8)
            )
        self.play(
            *anims,
            run_time=3.0,
            rate_func=smooth
        )
        # Slight pause to fill time to exactly 8.66s if needed
        self.wait(0.16)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 8.66
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
