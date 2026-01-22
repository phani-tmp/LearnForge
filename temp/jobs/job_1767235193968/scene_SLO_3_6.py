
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
        # 1. SETUP OBJECTS (BOTTLES & LABELS)
        # ---------------------------------------------------------
        # Helper to create a bottle
        def create_bottle(label_text, liquid_color, pos):
            # Bottle Body
            body = RoundedRectangle(corner_radius=0.2, height=2.5, width=1.5, color=WHITE)
            # Bottle Neck
            neck = Rectangle(height=0.8, width=0.6, color=WHITE).next_to(body, UP, buff=0)
            # Liquid inside
            liquid = Rectangle(height=1.5, width=1.4, color=liquid_color, fill_opacity=0.5, stroke_width=0)
            liquid.move_to(body.get_bottom() + UP * 0.75)
            # Label
            label = MathTex(label_text, font_size=24).next_to(body, DOWN)
            # Group
            bottle_group = VGroup(liquid, body, neck, label)
            bottle_group.move_to(pos)
            return bottle_group, liquid
        # Create Lime Water (Sunnam neeru) - Left
        lime_grp, lime_liq = create_bottle(r"\text{Lime Water}", GREY_A, LEFT * 3)
        # Create Window Cleaner/Shampoo - Right
        cleaner_grp, cleaner_liq = create_bottle(r"\text{Window Cleaner}", TEAL, RIGHT * 3)
        # ---------------------------------------------------------
        # 2. ANIMATION: FADE IN BOTTLES (0s - 3s)
        # ---------------------------------------------------------
        self.play(
            FadeIn(lime_grp, shift=UP),
            FadeIn(cleaner_grp, shift=UP),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        # ---------------------------------------------------------
        # 3. LITMUS TEST ANIMATION (3s - 10s)
        # ---------------------------------------------------------
        # Create Red Litmus Strips
        strip_l = Rectangle(height=1.5, width=0.2, color=RED, fill_opacity=1).next_to(lime_grp[2], UP, buff=0.5)
        strip_r = Rectangle(height=1.5, width=0.2, color=RED, fill_opacity=1).next_to(cleaner_grp[2], UP, buff=0.5)
        litmus_label = MathTex(r"\text{Red Litmus}", color=RED, font_size=30).next_to(strip_l, UP, buff=0.5).shift(RIGHT*3)
        self.play(
            FadeIn(strip_l),
            FadeIn(strip_r),
            Write(litmus_label),
            run_time=1.5
        )
        # Dip the strips
        # Calculate distance to ORIGIN of liquid
        dip_vec = DOWN * 2.2
        self.play(
            strip_l.animate.shift(dip_vec),
            strip_r.animate.shift(dip_vec),
            run_time=2,
            rate_func=linear
        )
        # Change color to Blue (Reaction)
        # We simulate the part touching the liquid turning blue
        self.play(
            strip_l.animate.set_color(BLUE),
            strip_r.animate.set_color(BLUE),
            litmus_label.animate.become(MathTex(r"\text{Turns Blue}", color=BLUE, font_size=30).move_to(litmus_label)),
            run_time=1.5
        )
        # Remove strips upwards
        self.play(
            strip_l.animate.shift(UP * 2.2),
            strip_r.animate.shift(UP * 2.2),
            run_time=1.5,
            rate_func=smooth
        )
        # Clean up strips to make space
        self.play(
            FadeOut(strip_l), 
            FadeOut(strip_r), 
            FadeOut(litmus_label),
            lime_grp.animate.scale(0.8).to_edge(DL),
            cleaner_grp.animate.scale(0.8).to_edge(DR),
            run_time=1.5
        )
        # ---------------------------------------------------------
        # 4. PROPERTIES: SOAPY TOUCH & BITTER TASTE (10s - 18s)
        # ---------------------------------------------------------
        # Title
        base_title = MathTex(r"\text{Bases (Ksharalu)}", font_size=48, color=BLUE).to_edge(UP)
        # Visual for Soapy Touch
        # Two ellipses representing fingertips rubbing
        finger_1 = Ellipse(width=1, height=1.5, color=WHITE, fill_opacity=0.2).move_to(LEFT * 0.5)
        finger_2 = Ellipse(width=1, height=1.5, color=WHITE, fill_opacity=0.2).move_to(RIGHT * 0.5)
        fingers = VGroup(finger_1, finger_2).move_to(ORIGIN)
        # Bubbles to imply soap
        bubbles = VGroup(*[
            Circle(radius=0.05 * i, color=WHITE, fill_opacity=0.5).move_to(
                fingers.get_center() + np.array([np.random.uniform(-0.5, 0.5), np.random.uniform(-0.5, 0.5), 0])
            ) for i in range(1, 6)
        ])
        prop_text_1 = MathTex(r"\text{Soapy Touch}", font_size=36).next_to(fingers, DOWN)
        prop_text_2 = MathTex(r"\text{Bitter Taste}", font_size=36).next_to(prop_text_1, DOWN)
        self.play(Write(base_title), run_time=1)
        self.play(
            FadeIn(fingers),
            FadeIn(bubbles),
            Write(prop_text_1),
            run_time=1.5
        )
        # Rubbing animation loop (simulated)
        for _ in range(2):
            self.play(
                finger_1.animate.shift(UP * 0.2),
                finger_2.animate.shift(DOWN * 0.2),
                bubbles.animate.shift(UP * 0.3).set_opacity(0.8),
                run_time=0.5,
                rate_func=linear
            )
            self.play(
                finger_1.animate.shift(DOWN * 0.2),
                finger_2.animate.shift(UP * 0.2),
                bubbles.animate.shift(DOWN * 0.1).set_opacity(0.4),
                run_time=0.5,
                rate_func=linear
            )
        self.play(Write(prop_text_2), run_time=1.5)
        # Final pause to fill time
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.212
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
