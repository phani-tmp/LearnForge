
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
                # Scene 4: A New Way to Learn: Multi-Token Prediction (MTP) - Part 6
        # Duration: ~19.6s
        # 1. SETUP & ASSETS
        # Create the Main Rocket (DeepSeek-V3)
        fuselage = Rectangle(width=1.2, height=3.0, color=BLUE, fill_opacity=1)
        nose_cone = Triangle(color=BLUE_D, fill_opacity=1).scale([1.2, 1, 1]).next_to(fuselage, UP, buff=0)
        rocket_label = MathTex(r"\textbf{DeepSeek-V3}", color=WHITE).rotate(PI/2).scale(0.6).move_to(fuselage)
        main_ship = VGroup(fuselage, nose_cone, rocket_label)
        # Create the Boosters (MTP Modules)
        booster_left = Rectangle(width=0.5, height=2.2, color=GOLD, fill_opacity=0.8).next_to(fuselage, LEFT, buff=0.1).align_to(fuselage, DOWN)
        booster_right = Rectangle(width=0.5, height=2.2, color=GOLD, fill_opacity=0.8).next_to(fuselage, RIGHT, buff=0.1).align_to(fuselage, DOWN)
        mtp_label_l = MathTex(r"\text{MTP}", color=BLACK).rotate(PI/2).scale(0.5).move_to(booster_left)
        mtp_label_r = MathTex(r"\text{MTP}", color=BLACK).rotate(PI/2).scale(0.5).move_to(booster_right)
        booster_group = VGroup(booster_left, booster_right, mtp_label_l, mtp_label_r)
        # Flames
        flame_main = Triangle(color=ORANGE, fill_opacity=1).rotate(PI).scale(0.5).next_to(fuselage, DOWN, buff=0)
        flame_l = Triangle(color=YELLOW, fill_opacity=1).rotate(PI).scale(0.3).next_to(booster_left, DOWN, buff=0)
        flame_r = Triangle(color=YELLOW, fill_opacity=1).rotate(PI).scale(0.3).next_to(booster_right, DOWN, buff=0)
        flames = VGroup(flame_main, flame_l, flame_r)
        # Full Assembly
        full_rocket = VGroup(main_ship, booster_group, flames).move_to(DOWN * 2)
        # Background Stars for parallax effect
        stars = VGroup(*[
            Dot(point=np.array([np.random.uniform(-7, 7), np.random.uniform(-4, 4), 0]), 
                radius=np.random.uniform(0.02, 0.05), color=GREY_A) 
            for _ in range(40)
        ])
        # 2. ANIMATION SEQUENCE
        # Part 1: Launch (Training Phase)
        # Narration: "Here is the clever part: these extra MTP modules are like training wheels."
        self.play(FadeIn(stars), FadeIn(full_rocket))
        # Simulate upward movement by moving stars down
        def update_stars(mob, dt):
            mob.shift(DOWN * 3 * dt)
            for star in mob:
                if star.get_y() < -4:
                    star.move_to(np.array([np.random.uniform(-7, 7), 4, 0]))
        # Add vibration to rocket to simulate thrust
        original_y = full_rocket.get_y()
        full_rocket.add_updater(lambda m: m.set_y(original_y + np.random.uniform(-0.02, 0.02)))
        self.play(
            UpdateFromFunc(stars, update_stars),
            run_time=5,
            rate_func=linear
        )
        # Part 2: Reaching Orbit (Training Complete)
        # Narration: "Once the model is fully trained and ready for use..."
        full_rocket.clear_updaters() # Stop shaking
        full_rocket.move_to(ORIGIN) # ORIGIN it
        training_text = MathTex(r"\text{Training Complete}", color=GREEN).next_to(full_rocket, UP, buff=1)
        self.play(
            stars.animate.set_opacity(0.2), # Dim background
            Write(training_text),
            FadeOut(flames), # Engine cutoff
            run_time=2.5
        )
        # Part 3: Separation (Discarding MTP)
        # Narration: "...we can actually discard them."
        self.wait(0.5)
        # Detach boosters
        self.play(
            booster_group.animate.shift(DOWN * 0.5 + LEFT * 3).set_opacity(0), # Left parts fly left/down
            # Note: Since booster_group is a VGroup, splitting animation directions for sub-mobjects 
            # requires accessing them. To keep it simple in one line, we just fade/drop the group, 
            # but let's do a cleaner split transform.
            FadeOut(training_text),
            run_time=2
        )
        # Part 4: Internalized Wisdom & Efficient Inference
        # Narration: "The main model has already internalized the 'wisdom'..."
        # Main ship transforms to show "Wisdom" (Change color to TEAL/Glowing)
        new_fuselage = fuselage.copy().set_color(TEAL).set_fill(TEAL, opacity=1)
        new_nose = nose_cone.copy().set_color(TEAL_D)
        glow = new_fuselage.copy().set_fill(TEAL, opacity=0.3).scale(1.1)
        # Text for inference
        inference_text = MathTex(r"\text{Efficient Inference}", color=TEAL).next_to(main_ship, DOWN, buff=1)
        self.play(
            Transform(fuselage, new_fuselage),
            Transform(nose_cone, new_nose),
            FadeIn(glow),
            Write(inference_text),
            run_time=3
        )
        # Part 5: Fly Away Smoothly
        # Narration: "...so it stays smart and efficient without the extra computational weight..."
        # Rocket rotates and flies off or just moves up quickly
        self.play(
            VGroup(main_ship, glow).animate.shift(UP * 5),
            inference_text.animate.shift(UP * 5).set_opacity(0),
            stars.animate.shift(DOWN * 2).set_opacity(0),
            run_time=4,
            rate_func=smooth
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.628
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
