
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
                # SETUP: Visual Elements
                # ---------------------------------------------------------
                # 1. The Particle (Electron)
                # Using a glowing effect with concentric circles
                particle_core = Circle(radius=0.15, color=WHITE, fill_opacity=1)
                particle_glow_1 = Circle(radius=0.25, color=YELLOW, fill_opacity=0.4).set_stroke(width=0)
                particle_glow_2 = Circle(radius=0.4, color=YELLOW, fill_opacity=0.2).set_stroke(width=0)
                particle_label = MathTex(r"e^-", color=BLACK).scale(0.8).move_to(particle_core)
                particle_group = VGroup(particle_glow_2, particle_glow_1, particle_core, particle_label)
                # 2. The Waves (Ripples)
                # We will create a VGroup of circles that will replace the particle
                # They start small and will expand
                waves = VGroup(*[
                    Circle(radius=0.1, color=color).set_stroke(width=3)
                    for color in [BLUE_E, BLUE, TEAL, TEAL_A]
                ])
                # 3. Narration Text
                text_1 = Text("Instead of being hard and still,", font_size=32).to_edge(DOWN, buff=1.0)
                text_2 = Text("these tiny things act like a splash in a puddle.", font_size=32).to_edge(DOWN, buff=1.0)
                text_3 = Text("They turn into a wobbly wave", font_size=32).to_edge(DOWN, buff=1.5)
                text_4 = Text("that spreads out in every direction at once.", font_size=32).next_to(text_3, DOWN)
                text_group_2 = VGroup(text_3, text_4)
                # ---------------------------------------------------------
                # ANIMATION SEQUENCE (Total ~10.1s)
                # ---------------------------------------------------------
                # [0s - 3s] Introduction of the static particle
                self.play(
                    FadeIn(particle_group, scale=0.5),
                    Write(text_1),
                    run_time=2,
                    rate_func=smooth
                )
                self.wait(1)
                # [3s - 5s] Transformation to "Splash"
                # Remove text_1, show text_2
                # Transform particle into the initial small ripples
                # Prepare waves for the splash animation
                # We want them to start at center and expand
                for i, wave in enumerate(waves):
                    wave.move_to(ORIGIN)
                    wave.set_stroke(opacity=1)
                    # Stagger initial sizes slightly so they don't overlap perfectly
                    wave.scale(0.1 * (i + 1))
                self.play(
                    FadeOut(text_1),
                    FadeIn(text_2),
                    ReplacementTransform(particle_group, waves),
                    run_time=1.5,
                    rate_func=smooth
                )
                # [5s - 10.1s] Wobbly Wave Expansion
                # We define an updater to make the waves expand continuously
                # simulating the "spread out in every direction"
                def wave_updater(mob, dt):
                    # Expansion speed
                    expansion_rate = 1.5
                    for i, wave in enumerate(mob):
                        # Increase radius
                        # FIX: Use .width property instead of deprecated get_width()
                        current_radius = wave.width / 2
                        new_radius = current_radius + expansion_rate * dt
                        # FIX: Use .width setter instead of deprecated set_width()
                        wave.width = new_radius * 2
                        # Wobbly effect: Vary stroke width based on time and radius
                        # This gives a shimmering/wobbly look
                        wobble = np.sin(self.time * 5 + i) * 2 + 4
                        wave.set_stroke(width=wobble)
                        # Fade out as it gets larger
                        # Max radius before reset approx 4.5
                        max_radius = 5.0
                        opacity = 1 - (current_radius / max_radius)
                        if opacity < 0:
                            opacity = 0
                        wave.set_stroke(opacity=opacity)
                        # Loop the waves: if one fades out, reset it to center
                        if opacity <= 0.05:
                             # FIX: Use .width setter here as well
                             wave.width = 0.1
                             wave.set_stroke(opacity=1)
                waves.add_updater(wave_updater)
                # Transition text
                self.play(
                    FadeOut(text_2),
                    Write(text_group_2),
                    run_time=2
                )
                # Let the waves expand for the remaining time
                # Total time needed approx 10.1s. 
                # So far: 2 + 1 + 1.5 + 2 = 6.5s. Need ~3.6s more.
                self.wait(3.6)
                # Clean up updater to stop animation gracefully if scene continues
                waves.remove_updater(wave_updater)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
