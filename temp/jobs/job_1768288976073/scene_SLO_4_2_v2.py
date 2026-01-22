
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
                # Scene 4: Neutralization, Salts, and Acid Rain - Part 2
                # Focus: Acid Rain formation and effect on Taj Mahal
                # 1. Setup Objects
                # -----------------
                # --- Factories (Source of pollution) ---
                factory_body = Rectangle(width=2, height=1.5, color=GREY, fill_opacity=1).to_corner(DL).shift(RIGHT * 0.5)
                chimney_1 = Rectangle(width=0.4, height=1.5, color=GREY_E, fill_opacity=1).next_to(factory_body, UP, aligned_edge=LEFT, buff=0)
                chimney_2 = Rectangle(width=0.4, height=1.0, color=GREY_E, fill_opacity=1).next_to(factory_body, UP, aligned_edge=RIGHT, buff=0)
                factories = VGroup(factory_body, chimney_1, chimney_2)
                # --- Clouds ---
                cloud_circs = VGroup(
                    Circle(radius=0.8, color=WHITE, fill_opacity=0.8).shift(LEFT),
                    Circle(radius=1.0, color=WHITE, fill_opacity=0.8),
                    Circle(radius=0.8, color=WHITE, fill_opacity=0.8).shift(RIGHT),
                    Circle(radius=0.6, color=WHITE, fill_opacity=0.8).shift(UP*0.5),
                )
                cloud = cloud_circs.center().to_edge(UP).shift(LEFT * 2)
                cloud.set_color(GREY_A) # Initially light
                # --- Gases (MathTex) ---
                so2_text = MathTex(r"SO_2", color=YELLOW).scale(0.7)
                no2_text = MathTex(r"NO_2", color=ORANGE).scale(0.7)
                gases = VGroup(so2_text, no2_text)
                # --- The Monument (Taj Mahal simplified) ---
                # Base
                base = Rectangle(width=3.5, height=0.5, color=WHITE, fill_opacity=1)
                # Main building
                building = Rectangle(width=2.5, height=1.5, color=WHITE, fill_opacity=1).next_to(base, UP, buff=0)
                # Dome
                dome = Arc(radius=1.25, start_angle=0, angle=PI, color=WHITE, fill_opacity=1).next_to(building, UP, buff=0)
                # Minarets
                minaret_l = Rectangle(width=0.2, height=2.5, color=WHITE, fill_opacity=1).next_to(base, UP, buff=0).align_to(base, LEFT)
                minaret_r = Rectangle(width=0.2, height=2.5, color=WHITE, fill_opacity=1).next_to(base, UP, buff=0).align_to(base, RIGHT)
                taj_mahal = VGroup(base, building, dome, minaret_l, minaret_r)
                taj_mahal.to_corner(DR).shift(LEFT * 0.5)
                # --- Stains (Yellowing effect) ---
                # We create a copy that is yellow and fade it in
                stains = taj_mahal.copy().set_color(GOLD).set_opacity(0) 
                # --- Rain Drops ---
                # Create a grid of drops
                rain_rows = 5
                rain_cols = 8
                drops = VGroup()
                for i in range(rain_rows):
                    for j in range(rain_cols):
                        drop = Line(ORIGIN, UP * 0.2, stroke_width=2)
                        # Randomize positions slightly within a box area under the cloud
                        x_pos = (j - rain_cols/2) * 0.5 
                        y_pos = (i - rain_rows/2) * 0.5
                        drop.move_to(cloud.get_center() + RIGHT * x_pos + DOWN * (1 + y_pos))
                        drops.add(drop)
                drops.set_color(BLUE) # Initially blue (water)
                # Text Label
                title_text = Text("Acid Rain", font_size=36, color=RED).to_edge(UP, buff=1.5).shift(RIGHT * 2)
                # 2. Animation Sequence (Target ~16.5s)
                # -------------------------------------
                # A. Factories appear (2s)
                self.play(FadeIn(factories), Create(cloud), run_time=1.5)
                # B. Emission of Gases (3s)
                so2_text.move_to(chimney_1.get_top())
                no2_text.move_to(chimney_2.get_top())
                self.play(
                    so2_text.animate.move_to(cloud.get_center() + LEFT*0.5),
                    no2_text.animate.move_to(cloud.get_center() + RIGHT*0.5),
                    run_time=2.5,
                    rate_func=linear
                )
                # C. Mixing and Acid Formation (2.5s)
                # Cloud turns dark, gases disappear into it, rain turns red
                acid_cloud_color = GREY_D
                self.play(
                    FadeOut(gases, scale=0.5),
                    cloud.animate.set_color(acid_cloud_color),
                    run_time=1.5
                )
                drops.set_color(RED) # Change color before falling to represent acid formation
                self.add(drops) # Add drops at top
                self.play(FadeIn(drops), run_time=1.0)
                # D. Rain Falls and Monument Appears (4s)
                # We animate drops moving down towards the monument position
                self.play(
                    FadeIn(taj_mahal),
                    run_time=1.5
                )
                # Simulate rain falling
                # We move the drops down and loop them slightly to simulate continuous rain
                def rain_fall(mob, dt):
                    mob.shift(DOWN * 3 * dt)
                    # If drop goes below screen or hits ground, reset to cloud
                    if mob.get_y() < -3:
                        # Fixed: Use np.array instead of Vector for coordinate arithmetic
                        mob.move_to(cloud.get_center() + np.array([np.random.uniform(-2, 2), np.random.uniform(-0.5, 0.5), 0]))
                # Apply updater to simulate continuous rain
                drops.add_updater(rain_fall)
                self.wait(2.5) # Watch the rain fall on the empty space/monument
                # E. Damage/Staining (3s)
                # Stains appear on the Taj Mahal
                stains.move_to(taj_mahal.get_center())
                # Animate the stains fading in (simulating corrosion)
                self.play(
                    stains.animate.set_opacity(0.5), # Yellow tint
                    Write(title_text),
                    run_time=3
                )
                # F. Conclusion (2s)
                # Remove updater to stop processing
                drops.remove_updater(rain_fall)
                self.wait(2.0)
                # Cleanup
                self.play(FadeOut(VGroup(factories, cloud, taj_mahal, stains, drops, title_text)), run_time=1)
        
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
