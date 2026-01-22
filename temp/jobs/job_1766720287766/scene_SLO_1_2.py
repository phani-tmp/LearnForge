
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
                # Scene 1: How Tiny Things Move Like Water Waves - Part 2
        # Creates a visual metaphor comparing a boot splashing in a puddle 
        # to the wave-like behavior of atomic particles.
        water_level = DOWN * 1.5
        boot_start = UP * 2
        impact_point = water_level
        # 1. Create Visual Elements
        # A simple geometric representation of a boot
        boot = VGroup(
            Rectangle(height=1.5, width=1.2, fill_color=GREY, fill_opacity=1, color=WHITE),
            Rectangle(height=0.5, width=1.4, fill_color=GREY, fill_opacity=1, color=WHITE).shift(DOWN*0.75 + RIGHT*0.1)
        ).move_to(boot_start)
        # The puddle/water surface
        puddle = Line(start=LEFT*5, end=RIGHT*5, color=BLUE_E, stroke_width=5).move_to(water_level)
        # Narration Text
        narration_1 = MathTex(r"\text{But tiny things...}", color=WHITE).to_edge(UP)
        narration_2 = MathTex(r"\text{...move like ripples.}", color=BLUE).next_to(narration_1, DOWN)
        wave_symbol = MathTex(r"\Psi", color=TEAL, font_size=72).move_to(ORIGIN) # Wave function symbol
        # 2. Animation Sequence
        # Setup Scene
        self.play(
            FadeIn(puddle),
            FadeIn(boot),
            Write(narration_1),
            run_time=1.5
        )
        # Action: Boot Splash
        self.play(
            boot.animate.move_to(impact_point + UP*0.5),
            rate_func=linear,
            run_time=0.5
        )
        # Reaction: Create Ripples
        # We create a group of concentric circles that will expand
        ripples = VGroup(*[
            Circle(radius=0.1, color=BLUE_C, stroke_width=4, stroke_opacity=1).move_to(impact_point)
            for _ in range(5)
        ])
        # Animate ripples expanding outwards
        # We use LaggedStart to make them appear one after another
        self.add(ripples)
        self.play(
            LaggedStart(
                *[
                    r.animate.scale(40).set_stroke(opacity=0, width=1) 
                    for r in ripples
                ],
                lag_ratio=0.3,
                run_time=3.0,
                rate_func=linear
            ),
            FadeOut(boot, run_time=1), # Boot disappears into the 'water'
            FadeOut(puddle, run_time=2), # Water surface fades, leaving abstract waves
            Write(narration_2, run_time=1.5)
        )
        # 3. Transition to Energy Waves
        # Create the "Glowing Energy" representation (Quantum Wave Function)
        energy_waves = VGroup(*[
            Circle(radius=0.5 + i*0.4, color=TEAL, stroke_width=3, stroke_opacity=0.8 - i*0.1) 
            for i in range(6)
        ]).move_to(ORIGIN)
        # Glow effect (thicker, transparent lines)
        glow = VGroup(*[
            Circle(radius=0.5 + i*0.4, color=BLUE, stroke_width=10, stroke_opacity=0.2) 
            for i in range(6)
        ]).move_to(ORIGIN)
        quantum_group = VGroup(energy_waves, glow, wave_symbol)
        # Transform the fading physical ripples into the abstract quantum waves
        self.play(
            FadeIn(quantum_group),
            FadeOut(narration_1),
            narration_2.animate.to_edge(UP),
            run_time=1.5
        )
        # 4. Idle/Pulse Animation
        # The energy waves breathe/pulse to show they are dynamic
        self.play(
            energy_waves.animate.scale(1.1).set_color(BLUE_A),
            glow.animate.scale(1.1),
            Wiggle(wave_symbol, scale_value=1.1, rotation_angle=0.1),
            rate_func=smooth,
            run_time=2.0
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 8.036
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
