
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
                # Scene 2: The Litmus Test: Defining Acids and Bases (Blue and Red Litmus) - Part 1
        # VISUAL PLAN:
        # 1. Background: Close up of a lab table surface.
        # 2. Text: Bilingual Header 'Litmus Test / లిట్మస్ పరీక్ష'.
        # 3. Object 1: Packet of Blue Litmus paper strips.
        # 4. Object 2: Packet of Red Litmus paper strips.
        # 5. Labels: MathTex labels for the packets.
        # NARRATION TIMING (Approx 11.9s total):
        # 0s-4s: "Manam roju vade vasthuvalu Acid ah leda Base ah ani telusukovadaniki 'Litmus Test' chestam."
        # 4s-11.9s: "Indulo manaku Blue mariyu Red litmus papers untayi."
        # IMPORTS (Implicit in Manim environment, but logic provided below)
        title_text = Text("Litmus Test / లిట్మస్ పరీక్ష", font_size=42)
        title_text.to_edge(UP)
        # Create the Lab Table Surface
        table_surface = Rectangle(
            width=16, 
            height=4, 
            color=GREY_D, 
            fill_opacity=1, 
            fill_color=GREY_E
        )
        table_surface.to_edge(DOWN, buff=0)
        table_edge = Line(start=LEFT*8, end=RIGHT*8, color=GREY_C, stroke_width=4)
        table_edge.move_to(table_surface.get_top())
        # --- BLUE LITMUS PACKET CONSTRUCTION ---
        # Create individual strips
        b_strip1 = Rectangle(width=0.4, height=2.0, color=BLUE_D, fill_opacity=1, fill_color=BLUE_C)
        b_strip2 = b_strip1.copy().rotate(10 * DEGREES, about_point=b_strip1.get_bottom()).shift(LEFT*0.1)
        b_strip3 = b_strip1.copy().rotate(-10 * DEGREES, about_point=b_strip1.get_bottom()).shift(RIGHT*0.1)
        b_strips = VGroup(b_strip2, b_strip3, b_strip1) # Order for layering
        # Create the packet cover
        b_cover = Rectangle(width=1.5, height=1.2, color=GREY_A, fill_opacity=1, fill_color=WHITE)
        b_cover.move_to(b_strip1.get_bottom() + UP*0.2)
        b_label_on_cover = Rectangle(width=1.0, height=0.3, color=BLUE, fill_opacity=1, fill_color=BLUE)
        b_label_on_cover.move_to(b_cover.get_center())
        blue_packet = VGroup(b_strips, b_cover, b_label_on_cover)
        blue_packet.move_to(DL * 2 + UP * 1.5 + RIGHT * 1) # Position on left side of table
        # Label for Blue Packet (Using MathTex as requested)
        blue_label = MathTex(r"\text{Blue Litmus}", color=BLUE)
        blue_label.next_to(blue_packet, UP)
        # --- RED LITMUS PACKET CONSTRUCTION ---
        # Create individual strips
        r_strip1 = Rectangle(width=0.4, height=2.0, color=RED_D, fill_opacity=1, fill_color=RED_C)
        r_strip2 = r_strip1.copy().rotate(10 * DEGREES, about_point=r_strip1.get_bottom()).shift(LEFT*0.1)
        r_strip3 = r_strip1.copy().rotate(-10 * DEGREES, about_point=r_strip1.get_bottom()).shift(RIGHT*0.1)
        r_strips = VGroup(r_strip2, r_strip3, r_strip1)
        # Create the packet cover
        r_cover = Rectangle(width=1.5, height=1.2, color=GREY_A, fill_opacity=1, fill_color=WHITE)
        r_cover.move_to(r_strip1.get_bottom() + UP*0.2)
        r_label_on_cover = Rectangle(width=1.0, height=0.3, color=RED, fill_opacity=1, fill_color=RED)
        r_label_on_cover.move_to(r_cover.get_center())
        red_packet = VGroup(r_strips, r_cover, r_label_on_cover)
        red_packet.move_to(DR * 2 + UP * 1.5 + LEFT * 1) # Position on right side of table
        # Label for Red Packet
        red_label = MathTex(r"\text{Red Litmus}", color=RED)
        red_label.next_to(red_packet, UP)
        # Grouping for clean animations
        table_group = VGroup(table_surface, table_edge)
        # --- ANIMATION SEQUENCE (Total ~11.9s) ---
        # 1. Setup Scene & Title (0s - 2s)
        # Narration starts: "Manam roju vade vasthuvalu..."
        self.play(
            Write(title_text),
            FadeIn(table_group, shift=UP),
            run_time=2,
            rate_func=smooth
        )
        # 2. Context buffer (2s - 4s)
        # Narration: "...Acid ah leda Base ah ani telusukovadaniki 'Litmus Test' chestam."
        # Show a subtle pulse on the title to emphasize "Litmus Test"
        self.play(
            title_text.animate.scale(1.1),
            run_time=1,
            rate_func=linear
        )
        self.play(
            title_text.animate.scale(1/1.1),
            run_time=1,
            rate_func=linear
        )
        # 3. Introduce Blue Litmus (4s - 7.5s)
        # Narration: "Indulo manaku Blue..."
        self.play(
            Create(blue_packet),
            run_time=2,
            rate_func=smooth
        )
        self.play(
            Write(blue_label),
            run_time=1.5,
            rate_func=linear
        )
        # 4. Introduce Red Litmus (7.5s - 11s)
        # Narration: "...mariyu Red litmus papers untayi."
        self.play(
            Create(red_packet),
            run_time=2,
            rate_func=smooth
        )
        self.play(
            Write(red_label),
            run_time=1.5,
            rate_func=linear
        )
        # 5. Final Hold (11s - 11.9s)
        self.wait(0.9)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.9
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
