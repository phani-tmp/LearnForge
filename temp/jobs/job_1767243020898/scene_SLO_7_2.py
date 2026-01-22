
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
                # 1. SETUP VISUALS
        # Factory Construction
        factory_body = Rectangle(width=4, height=1.5, color=GREY_E, fill_opacity=1)
        chimney_1 = Rectangle(width=0.6, height=1.5, color=GREY_D, fill_opacity=1)
        chimney_2 = Rectangle(width=0.6, height=1.5, color=GREY_D, fill_opacity=1)
        chimney_1.next_to(factory_body, UP, aligned_edge=LEFT, buff=0.5)
        chimney_2.next_to(factory_body, UP, aligned_edge=RIGHT, buff=0.5)
        factory_group = VGroup(factory_body, chimney_1, chimney_2).to_edge(DOWN)
        # Cloud Construction
        c1 = Circle(radius=0.8, color=WHITE, fill_opacity=0.8)
        c2 = Circle(radius=1.0, color=WHITE, fill_opacity=0.8).next_to(c1, RIGHT, buff=-0.5)
        c3 = Circle(radius=0.7, color=WHITE, fill_opacity=0.8).next_to(c2, RIGHT, buff=-0.4)
        c4 = Circle(radius=0.9, color=WHITE, fill_opacity=0.8).next_to(c1, LEFT, buff=-0.4)
        cloud_group = VGroup(c1, c2, c3, c4).move_to(UP * 2.5)
        # 2. ANIMATION START: Factory and Clouds
        self.play(
            FadeIn(factory_group, shift=UP),
            FadeIn(cloud_group, shift=DOWN),
            run_time=1.5
        )
        # 3. SMOKE & GAS EMISSION
        # Create smoke particles (circles) and Gas Labels
        smoke_particles = VGroup()
        for i in range(6):
            p = Circle(radius=0.1 + i*0.05, color=GREY, fill_opacity=0.5)
            p.move_to(chimney_1.get_top() if i % 2 == 0 else chimney_2.get_top())
            smoke_particles.add(p)
        gas_labels = VGroup(
            MathTex(r"SO_2", color=YELLOW),
            MathTex(r"NO_2", color=RED),
            MathTex(r"CO_2", color=GREY_B)
        ).arrange(RIGHT, buff=1).scale(0.8)
        # Position labels near chimneys initially
        gas_labels.move_to(factory_group.get_top() + UP)
        # Animate smoke rising and expanding
        self.play(
            smoke_particles.animate.arrange(RIGHT, buff=0.2).move_to(cloud_group.get_center() + DOWN*0.5).scale(3),
            FadeIn(gas_labels, shift=UP),
            run_time=2.5,
            rate_func=linear
        )
        # 4. REACTION & CLOUD CHANGE
        # Narration: "Gases react with moisture..."
        # Move gas labels into the cloud
        self.play(
            gas_labels.animate.move_to(cloud_group.get_center()),
            FadeOut(smoke_particles, run_time=1), # Smoke merges into cloud
            run_time=1.5
        )
        # Change cloud color to indicate acidity (Yellowish/Grey)
        acid_cloud = cloud_group.copy().set_color(YELLOW_E).set_opacity(0.9)
        self.play(
            Transform(cloud_group, acid_cloud),
            run_time=1.5
        )
        # 5. CHEMICAL EQUATION DISPLAY
        # Narration: "...turn into acids."
        # Dim the background visuals to focus on the chemistry
        self.play(
            factory_group.animate.set_opacity(0.3),
            cloud_group.animate.set_opacity(0.3),
            FadeOut(gas_labels)
        )
        # Define Equations
        # SO2 + H2O -> H2SO4
        eq1 = MathTex(r"SO_2", r" + ", r"H_2O", r" \rightarrow ", r"H_2SO_4")
        eq1[0].set_color(YELLOW) # SO2
        eq1[2].set_color(BLUE)   # H2O
        eq1[4].set_color(RED)    # Acid
        # NOx + H2O -> HNO3
        eq2 = MathTex(r"3NO_2", r" + ", r"H_2O", r" \rightarrow ", r"2HNO_3 + NO")
        eq2[0].set_color(RED)    # NO2
        eq2[2].set_color(BLUE)   # H2O
        eq2[4].set_color(MAROON) # Acid
        equations = VGroup(eq1, eq2).arrange(DOWN, buff=0.8).scale(0.9).move_to(UP * 0.5)
        # Create a background box for equations for readability
        eq_bg = Rectangle(width=7, height=3.5, color=WHITE, fill_color=BLACK, fill_opacity=0.8)
        eq_bg.move_to(equations.get_center())
        self.play(FadeIn(eq_bg), Write(equations), run_time=3)
        # 6. ACID RAIN FALLING
        # Create rain drops under the cloud (behind the equations box)
        raindrops = VGroup()
        for x in range(-3, 4):
            drop = Line(start=ORIGIN, end=DOWN*0.5, color=YELLOW_E).move_to(UP*1.5 + RIGHT*x*0.5)
            raindrops.add(drop)
        # Animate rain falling
        self.play(
            raindrops.animate.shift(DOWN * 3),
            run_time=2,
            rate_func=linear
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
