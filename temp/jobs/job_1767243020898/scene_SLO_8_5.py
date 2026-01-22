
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
                # Scene 8: The Process of Neutralization: Mixing Acids and Bases - Part 5
        # Duration: ~11.8 seconds
        # 1. Define the chemical equation
        equation = MathTex(
            r"HCl", r" + ", r"NaOH", r" \rightarrow ", r"NaCl", r" + ", r"H_2O"
        )
        equation.scale(1.2)
        # Color coding: Acid (Red), Base (Blue), Salt (Green/White), Water (Teal)
        equation.set_color_by_tex("HCl", RED)
        equation.set_color_by_tex("NaOH", BLUE)
        equation.set_color_by_tex("NaCl", GREEN) 
        equation.set_color_by_tex("H_2O", TEAL)
        # 2. Create the Salt Crystal (Sodium Chloride Lattice)
        # Na+ (small, purple/grey), Cl- (large, green)
        crystal_group = VGroup()
        rows = 4
        cols = 4
        spacing = 0.6
        for i in range(rows):
            for j in range(cols):
                # Alternate ions
                if (i + j) % 2 == 0:
                    # Chloride Ion (Cl-)
                    atom = Circle(radius=0.25, color=GREEN, fill_opacity=0.6)
                    label = MathTex("Cl^-", color=WHITE).scale(0.4)
                else:
                    # Sodium Ion (Na+)
                    atom = Circle(radius=0.18, color=GREY, fill_opacity=0.8)
                    label = MathTex("Na^+", color=BLACK).scale(0.3)
                ion = VGroup(atom, label)
                # Position centered
                ion.move_to(
                    RIGHT * (j - (cols-1)/2) * spacing + 
                    UP * (i - (rows-1)/2) * spacing
                )
                crystal_group.add(ion)
        crystal_group.move_to(DOWN * 0.5)
        # 3. Final Text
        final_text = MathTex(r"\text{Neutralization Complete}")
        final_text.set_color(YELLOW)
        final_text.next_to(crystal_group, DOWN, buff=0.5)
        # --- ANIMATION SEQUENCE ---
        # T=0.0s: Write the equation
        self.play(Write(equation), run_time=2.0, rate_func=linear)
        self.wait(1.0)
        # T=3.0s: Move equation up to make room for crystal
        self.play(
            equation.animate.to_edge(UP, buff=1.0),
            run_time=1.0,
            rate_func=smooth
        )
        # T=4.0s: Form the salt crystal
        # We highlight the NaCl part of the equation then form the crystal
        box = SurroundingRectangle(equation[4], color=YELLOW, buff=0.1)
        self.play(Create(box), run_time=0.5)
        # Animate ions coming together
        self.play(
            FadeIn(crystal_group, shift=UP, scale=0.5),
            run_time=3.0,
            rate_func=smooth
        )
        self.play(FadeOut(box), run_time=0.5)
        # T=8.0s: Show result text
        self.play(Write(final_text), run_time=1.5, rate_func=linear)
        # T=9.5s: Hold for narration
        self.wait(2.328)
        # Total time approx 11.828s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.828
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
