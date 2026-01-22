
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
        # ASSETS SETUP
        # ---------------------------------------------------------
        # 1. The Thali (Plate)
        plate = Circle(radius=3.2, color=WHITE, fill_opacity=0.1, stroke_width=4)
        # 2. Rice (Central Texture)
        # Create a pile of rice using small ellipses
        rice_grains = VGroup()
        for _ in range(80):
            # Random distribution within a radius
            r = np.random.uniform(0, 1.2)
            theta = np.random.uniform(0, 2 * PI)
            pos = np.array([r * np.cos(theta), r * np.sin(theta), 0])
            grain = Ellipse(width=0.15, height=0.08, color=WHITE, fill_opacity=0.8)
            grain.move_to(pos)
            grain.rotate(np.random.uniform(0, PI))
            rice_grains.add(grain)
        rice_bg = Circle(radius=1.3, color=WHITE, fill_opacity=0.2).set_stroke(width=0)
        rice_group = VGroup(rice_bg, rice_grains)
        # 3. The Bowls (Katoris) - Arranged circularly
        # Definitions: (Color, Name/Type)
        # Sweet (Gold), Sour (Red/Pickle), Bitter (Green), Curd (White), Dal (Yellow)
        bowl_radius = 0.6
        bowl_distance = 2.3
        def create_bowl(color, label_tex, angle):
            pos = np.array([bowl_distance * np.cos(angle), bowl_distance * np.sin(angle), 0])
            bowl_circle = Circle(radius=bowl_radius, color=WHITE, stroke_width=2, fill_color=color, fill_opacity=1)
            # Add some texture/shading lines inside
            texture = Line(start=bowl_circle.get_left(), end=bowl_circle.get_right(), color=BLACK, stroke_opacity=0.1)
            group = VGroup(bowl_circle, texture).move_to(pos)
            return group
        # Angles for 5 items
        angles = [PI/2, PI/2 - 2*PI/5, PI/2 - 4*PI/5, PI/2 - 6*PI/5, PI/2 - 8*PI/5]
        # Item 1: Sweet (Laddu/Payasam) - GOLD
        sweet_bowl = create_bowl(GOLD, "Sweet", angles[0])
        # Item 2: Dal (Salty/Savory) - YELLOW
        dal_bowl = create_bowl(YELLOW, "Dal", angles[1])
        # Item 3: Sour (Pickle/Chutney) - RED
        sour_bowl = create_bowl(RED, "Sour", angles[2])
        # Item 4: Curd (Neutral/Cooling) - GREY_A (White-ish)
        curd_bowl = create_bowl(GREY_A, "Curd", angles[3])
        # Item 5: Bitter (Karela/Leafy) - GREEN
        bitter_bowl = create_bowl(GREEN, "Bitter", angles[4])
        all_food = VGroup(plate, rice_group, sweet_bowl, dal_bowl, sour_bowl, curd_bowl, bitter_bowl)
        # 4. Text and Labels
        # Telugu Title: 'Ruchulu'
        # Note: Ensure a font supporting Telugu is available, or this might render boxes. 
        # Using standard Text class. 
        title_telugu = Text("రుచులు", font_size=48, color=TEAL).to_edge(UP)
        title_english = Text("(Ruchulu - Tastes)", font_size=24, color=TEAL).next_to(title_telugu, DOWN, buff=0.1)
        title_group = VGroup(title_telugu, title_english)
        # MathTex Labels for scientific categorization style
        label_sweet = MathTex(r"\text{Sweet}", color=GOLD).next_to(sweet_bowl, UP)
        label_sour = MathTex(r"\text{Sour}", color=RED).next_to(sour_bowl, DR)
        label_bitter = MathTex(r"\text{Bitter}", color=GREEN).next_to(bitter_bowl, UL)
        # ---------------------------------------------------------
        # ANIMATION SCRIPT (Target: ~14.8s)
        # ---------------------------------------------------------
        # 1. Intro: Serve the Thali (0s - 3s)
        self.play(
            Create(plate, rate_func=smooth),
            FadeIn(rice_group, shift=UP, rate_func=smooth),
            run_time=1.5
        )
        self.play(
            LaggedStart(
                FadeIn(sweet_bowl, shift=DOWN),
                FadeIn(dal_bowl, shift=LEFT),
                FadeIn(sour_bowl, shift=UL),
                FadeIn(curd_bowl, shift=UR),
                FadeIn(bitter_bowl, shift=RIGHT),
                lag_ratio=0.1
            ),
            run_time=1.5
        )
        # 2. Title Appearance (3s - 5s)
        # "Manam roju tinetappudu..." (As we eat daily...)
        self.play(
            Write(title_group, rate_func=smooth),
            all_food.animate.shift(DOWN * 0.5).scale(0.9),
            run_time=2.0
        )
        # 3. Categorizing Tastes (5s - 13s)
        # "Konni teeyaga..." (Some are sweet)
        # Highlight Sweet
        self.play(
            sweet_bowl.animate.scale(1.3),
            FadeIn(label_sweet, shift=DOWN),
            plate.animate.set_stroke(opacity=0.3), # Dim others slightly
            rice_group.animate.set_opacity(0.5),
            run_time=1.5
        )
        self.wait(0.5)
        self.play(
            sweet_bowl.animate.scale(1/1.3),
            FadeOut(label_sweet),
            run_time=0.8
        )
        # "Konni pulupu ga..." (Some are sour)
        # Highlight Sour
        self.play(
            sour_bowl.animate.scale(1.3),
            FadeIn(label_sour, shift=UL),
            run_time=1.5
        )
        self.wait(0.5)
        self.play(
            sour_bowl.animate.scale(1/1.3),
            FadeOut(label_sour),
            run_time=0.8
        )
        # "Mari konni chedu ga..." (Some are bitter)
        # Highlight Bitter
        self.play(
            bitter_bowl.animate.scale(1.3),
            FadeIn(label_bitter, shift=DR),
            run_time=1.5
        )
        self.wait(0.5)
        # 4. Conclusion (13s - 14.8s)
        # "Prati padarthaniki oka pratyeka ruchi untundi." (Every substance has a unique taste)
        # Restore everything
        self.play(
            bitter_bowl.animate.scale(1/1.3),
            FadeOut(label_bitter),
            plate.animate.set_stroke(opacity=1),
            rice_group.animate.set_opacity(1),
            all_food.animate.scale(1/0.9).move_to(ORIGIN).shift(DOWN*0.2), # Re-center slightly
            run_time=1.7
        )
        # Final hold to reach ~14.876s
        self.wait(0.176)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.876
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
