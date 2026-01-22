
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
                # Scene 4: Chemical Indicators (Methyl Orange)
        # Length: ~11.42 seconds
        # 1. Setup Objects
        # Define colors
        glass_color = GREY_A
        acid_final_color = RED
        base_final_color = YELLOW
        indicator_color = ORANGE # Methyl Orange
        # Create Test Tubes (Simple RoundedRect abstraction)
        tube_height = 4.0
        tube_width = 1.2
        corner_rad = 0.6
        # Left Tube (Acid)
        tube_l = RoundedRectangle(
            corner_radius=corner_rad, 
            height=tube_height, 
            width=tube_width, 
            stroke_color=glass_color, 
            stroke_width=4
        ).move_to(LEFT * 3)
        # Right Tube (Base)
        tube_r = RoundedRectangle(
            corner_radius=corner_rad, 
            height=tube_height, 
            width=tube_width, 
            stroke_color=glass_color, 
            stroke_width=4
        ).move_to(RIGHT * 3)
        # Create Liquids (Initially clear/water-like)
        liquid_height = 1.5
        liquid_y_offset = -1.0
        liquid_l = RoundedRectangle(
            corner_radius=corner_rad - 0.1,
            height=liquid_height,
            width=tube_width - 0.2,
            stroke_width=0,
            fill_color=BLUE_A, # Clear liquid representation
            fill_opacity=0.3
        ).move_to(tube_l.get_bottom() + UP * (liquid_height/2 + 0.1))
        liquid_r = liquid_l.copy().move_to(tube_r.get_bottom() + UP * (liquid_height/2 + 0.1))
        # Labels for Acid and Base
        label_acid = MathTex(r"\text{Acid}").next_to(tube_l, DOWN)
        label_base = MathTex(r"\text{Base}").next_to(tube_r, DOWN)
        # Indicator Drops (Methyl Orange)
        drop_l = Circle(radius=0.15, color=indicator_color, fill_opacity=1).move_to(tube_l.get_top() + UP * 1.5)
        drop_r = Circle(radius=0.15, color=indicator_color, fill_opacity=1).move_to(tube_r.get_top() + UP * 1.5)
        # Narration Text (Telugu)
        # Note: Rendering non-English text depends on system fonts. 
        # Using a VGroup of Text objects to ensure placement.
        narration_text = Text(
            "ముందుగా మిథైల్ ఆరెంజ్ గురించి చూద్దాం.", 
            font_size=24
        ).to_edge(UP)
        narration_sub = Text(
            "Acid: Red | Base: Yellow",
            font_size=24,
            color=GREY_B
        ).next_to(narration_text, DOWN)
        # Grouping
        scene_objects = VGroup(tube_l, tube_r, liquid_l, liquid_r, label_acid, label_base)
        # 2. Animation Sequence
        # Phase 1: Intro (2s)
        self.play(
            Create(tube_l),
            Create(tube_r),
            FadeIn(liquid_l),
            FadeIn(liquid_r),
            Write(label_acid),
            Write(label_base),
            Write(narration_text),
            run_time=2,
            rate_func=smooth
        )
        self.play(FadeIn(narration_sub), run_time=1)
        # Phase 2: Adding Indicator (Drops Fall) (2.5s)
        self.play(
            FadeIn(drop_l, shift=DOWN*0.5),
            FadeIn(drop_r, shift=DOWN*0.5),
            run_time=1,
            rate_func=linear
        )
        self.play(
            drop_l.animate.move_to(liquid_l.get_center()),
            drop_r.animate.move_to(liquid_r.get_center()),
            run_time=1.5,
            rate_func=linear # Gravity-like linear fall for simplicity in this style
        )
        # Phase 3: Chemical Reaction (Color Change) (3s)
        # Flash/Transform drops into the liquid color change
        self.play(
            FadeOut(drop_l),
            FadeOut(drop_r),
            liquid_l.animate.set_fill(acid_final_color, opacity=0.8),
            liquid_r.animate.set_fill(base_final_color, opacity=0.8),
            run_time=2,
            rate_func=smooth
        )
        # Phase 4: Result Labels & Hold (2.9s)
        result_acid = MathTex(r"\text{Turns Red}", color=acid_final_color).next_to(liquid_l, UP)
        result_base = MathTex(r"\text{Turns Yellow}", color=base_final_color).next_to(liquid_r, UP)
        self.play(
            Write(result_acid),
            Write(result_base),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(1.42) # Filling remaining time to reach ~11.42s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.42
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
