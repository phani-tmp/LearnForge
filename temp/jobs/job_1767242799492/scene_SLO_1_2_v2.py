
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
                # Scene 1: Introduction to Tastes and Food Substances - Part 2
                # Narration: "Think about the food you eat. Is there a difference in taste between a raw mango and a ripe mango? We can separate them based on taste."
                # 1. SETUP OBJECTS
                # Create stylized Mango shapes using geometry
                def get_mango(color):
                    body = Ellipse(width=1.5, height=2.2, color=color, fill_opacity=0.8)
                    # Give it a slight mango curve/rotation
                    body.rotate(PI / 6)
                    # Stem
                    stem = Line(ORIGIN, UP * 0.4, color="#A52A2A", stroke_width=6)
                    stem.move_to(body.get_top() + DOWN * 0.2 + LEFT * 0.2)
                    return VGroup(body, stem)
                # Raw Mango (Green)
                green_mango = get_mango(GREEN)
                green_mango.move_to(LEFT * 3.5)
                # Ripe Mango (Yellow)
                yellow_mango = get_mango(YELLOW)
                yellow_mango.move_to(RIGHT * 3.5)
                # Labels
                # Using Text for readability, MathTex is strict for equations but Text is allowed for labels
                label_raw = Text("Raw (Pachi)", font_size=24, color=GREEN).next_to(green_mango, DOWN)
                label_ripe = Text("Ripe (Pandina)", font_size=24, color=YELLOW).next_to(yellow_mango, DOWN)
                # Split Screen Line
                separator = Line(UP * 3.5, DOWN * 3.5, color=GREY)
                # Question Mark
                question_mark = MathTex("?").scale(4).set_color(WHITE)
                # Table Structure (Hidden initially)
                # Columns: Sour (Left), Sweet (Right)
                table_h_line = Line(LEFT * 6, RIGHT * 6, color=WHITE).move_to(UP * 1.5)
                table_v_line = Line(UP * 3, DOWN * 3, color=WHITE)
                header_sour = Text("Sour (Pulla)", font_size=36, color=GREEN).move_to(UP * 2.2 + LEFT * 3.5)
                header_sweet = Text("Sweet (Teepi)", font_size=36, color=YELLOW).move_to(UP * 2.2 + RIGHT * 3.5)
                table_group = VGroup(table_h_line, table_v_line, header_sour, header_sweet)
                # 2. ANIMATION SEQUENCE (Total approx 12.4s)
                # Phase 1: Observation (Split Screen) - 0s to 4s
                # "Meeru tine aaharam gurinchi alochinchandi."
                self.play(
                    Create(separator),
                    FadeIn(green_mango, shift=RIGHT),
                    FadeIn(yellow_mango, shift=LEFT),
                    run_time=2,
                    rate_func=smooth
                )
                self.play(
                    Write(label_raw),
                    Write(label_ripe),
                    run_time=1.5,
                    rate_func=linear
                )
                self.wait(0.5)
                # Phase 2: The Question - 4s to 7s
                # "Pachi mamidi mariyu pandina mamidi ruchi lo teda untundi kada?"
                self.play(
                    FadeIn(question_mark, scale=0.5),
                    green_mango.animate.scale(1.1),
                    yellow_mango.animate.scale(1.1),
                    run_time=1.5,
                    rate_func=smooth
                )
                self.play(
                    green_mango.animate.scale(1/1.1),
                    yellow_mango.animate.scale(1/1.1),
                    FadeOut(question_mark),
                    run_time=1.0,
                    rate_func=smooth
                )
                # Phase 3: Classification (Table) - 7s to 12.4s
                # "Vatini ruchi adharanga manam veru cheyavachu."
                # Clear labels and separator to make room for table
                self.play(
                    FadeOut(label_raw),
                    FadeOut(label_ripe),
                    Uncreate(separator),
                    run_time=1.0,
                    rate_func=linear
                )
                # Create table grid
                self.play(
                    Create(table_group),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Move fruits to their categories
                # Green (Raw) -> Sour (Left column)
                # Yellow (Ripe) -> Sweet (Right column)
                self.play(
                    green_mango.animate.move_to(LEFT * 3.5 + DOWN * 0.5),
                    yellow_mango.animate.move_to(RIGHT * 3.5 + DOWN * 0.5),
                    run_time=2.0,
                    rate_func=smooth
                )
                # Final pause to fill time
                self.wait(1.404)
        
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
