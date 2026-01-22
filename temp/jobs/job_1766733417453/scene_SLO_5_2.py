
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
                # --- 1. SETUP ASSETS ---
        # The Router (Robot Character)
        router_body = Square(side_length=1.2, color=BLUE, fill_opacity=0.5)
        router_head = Circle(radius=0.4, color=GREY_B, fill_opacity=0.8).next_to(router_body, UP, buff=0)
        router_eyes = VGroup(
            Dot(color=WHITE).shift(LEFT * 0.15),
            Dot(color=WHITE).shift(RIGHT * 0.15)
        ).move_to(router_head)
        router_label = Text("Router", font_size=20).next_to(router_body, DOWN)
        router = VGroup(router_body, router_head, router_eyes, router_label).to_edge(LEFT, buff=1)
        # The Experts
        # Expert 1: The "Busy" Math Expert
        expert_math_box = Rectangle(height=2, width=2.5, color=TEAL, fill_opacity=0.2)
        expert_math_icon = MathTex(r"\sum", font_size=48, color=TEAL).move_to(expert_math_box)
        expert_math_label = Text("Math Expert", font_size=20).next_to(expert_math_box, UP)
        expert_math = VGroup(expert_math_box, expert_math_icon, expert_math_label).to_edge(RIGHT, buff=1).shift(UP * 2)
        # Expert 2: The "Poetry" Expert (Idle)
        expert_poet_box = Rectangle(height=2, width=2.5, color=MAROON, fill_opacity=0.2)
        expert_poet_icon = Text("ABC", font_size=36, color=MAROON).move_to(expert_poet_box)
        expert_poet_label = Text("Poetry Expert", font_size=20).next_to(expert_poet_box, UP)
        expert_poet = VGroup(expert_poet_box, expert_poet_icon, expert_poet_label).to_edge(RIGHT, buff=1).shift(DOWN * 2)
        # The "Auxiliary Loss" Warning Light
        light_bulb = Circle(radius=0.5, color=RED, fill_opacity=0.1, stroke_width=4).to_edge(UP, buff=0.5)
        light_text = Text("Aux Loss Penalty", font_size=24, color=RED).next_to(light_bulb, DOWN)
        warning_light = VGroup(light_bulb, light_text)
        # The Workload (Math Problem)
        task = MathTex(r"\int_{-\infty}^{\infty} e^{-x^2} dx", color=YELLOW, font_size=36)
        task.move_to(router_body.get_center())
        # Main Title
        title_text = Text("Old Method: Auxiliary Loss (The Penalty System)", font_size=32, color=GREY_A)
        title_text.to_edge(DOWN, buff=0.5)
        # --- 2. ANIMATION SEQUENCE ---
        # Intro: Show setup
        self.play(
            FadeIn(router),
            FadeIn(expert_math),
            FadeIn(expert_poet),
            Create(warning_light),
            run_time=2
        )
        self.wait(1)
        # Step 1: Router generates a math task
        self.play(Write(task), run_time=1)
        # Step 2: Router attempts to send to Math Expert (The "Correct" choice)
        path_to_math = Line(router_body.get_right(), expert_math_box.get_left(), color=YELLOW)
        self.play(
            task.animate.move_to(path_to_math.get_center()),
            Create(path_to_math),
            run_time=1.5
        )
        # Step 3: The Penalty (Aux Loss) triggers because Math expert is "busy" (simulated)
        # Flash the light red
        self.play(
            light_bulb.animate.set_fill(RED, opacity=1.0).set_stroke(width=8),
            Wiggle(warning_light, scale_value=1.2, rotation_angle=0.05 * TAU),
            run_time=1
        )
        # Step 4: Router gets nervous (Shakes) and pulls back
        self.play(
            router.animate.rotate(0.1).set_color(RED),
            rate_func=linear,
            run_time=0.2
        )
        self.play(
            router.animate.rotate(-0.2).set_color(BLUE),
            rate_func=linear,
            run_time=0.2
        )
        self.play(router.animate.rotate(0.1), run_time=0.1)
        # Pull task back
        self.play(
            task.animate.move_to(router_body.get_center()),
            Uncreate(path_to_math),
            light_bulb.animate.set_fill(RED, opacity=0.1).set_stroke(width=4), # Light dims slightly but stays threatening
            run_time=1.5
        )
        # Step 5: The Bad Decision (Sending Math to Poetry Expert to avoid penalty)
        path_to_poet = Line(router_body.get_right(), expert_poet_box.get_left(), color=YELLOW)
        self.play(
            Create(path_to_poet),
            task.animate.move_to(expert_poet_box.get_center()),
            run_time=2
        )
        # Step 6: Consequence
        # Light turns off (Penalty avoided)
        self.play(
            light_bulb.animate.set_fill(BLACK, opacity=0),
            FadeOut(light_text),
            run_time=1
        )
        # But Poetry expert is confused
        confusion = MathTex(r"?", color=RED, font_size=60).move_to(expert_poet_box.get_center() + UP*0.5 + RIGHT*0.5)
        self.play(
            Write(confusion),
            expert_poet_box.animate.set_stroke(color=RED),
            run_time=1
        )
        # Step 7: Text Overlay explanation
        explanation = Text("Load Balanced, but Intelligence Compromised.", font_size=24, color=YELLOW)
        explanation.next_to(title_text, UP)
        self.play(
            Write(title_text),
            FadeIn(explanation),
            run_time=2
        )
        # Final hold to match 25s
        self.wait(5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 25.484
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
