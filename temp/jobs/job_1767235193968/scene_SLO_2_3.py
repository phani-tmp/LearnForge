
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
                # --- Asset Construction ---
        # 1. Create Turmeric Bowl (Geometric representation)
        bowl_radius = 1.2
        bowl_body = Arc(
            radius=bowl_radius, 
            start_angle=PI, 
            angle=PI, 
            color=WHITE, 
            stroke_width=4
        )
        bowl_top_line = Line(bowl_body.get_left(), bowl_body.get_right(), color=WHITE)
        # The powder (A filled semi-circle inside)
        turmeric_powder = Sector(
            outer_radius=bowl_radius - 0.1, 
            angle=PI, 
            start_angle=PI, 
            color=YELLOW, 
            fill_opacity=1
        ).shift(UP * 0.05) # Shift slightly to align with bowl rim
        turmeric_label = Text("Turmeric (Pasupu)", font_size=24).next_to(bowl_body, DOWN)
        turmeric_group = VGroup(turmeric_powder, bowl_body, bowl_top_line, turmeric_label)
        turmeric_group.move_to(ORIGIN)
        # 2. Create Soap Water Container
        beaker_width = 1.8
        beaker_height = 2.2
        beaker_outline = VGroup(
            Line(UL, DL),
            Line(DL, DR),
            Line(DR, UR)
        ).set_stroke(WHITE, 4)
        beaker_outline.set_width(beaker_width).set_height(beaker_height)
        # Liquid inside
        soap_liquid = Rectangle(
            width=beaker_width - 0.2, 
            height=beaker_height * 0.7, 
            color=TEAL, 
            fill_opacity=0.6, 
            stroke_width=0
        ).move_to(beaker_outline.get_bottom() + UP * (beaker_height * 0.35 + 0.1))
        # Bubbles
        bubbles = VGroup()
        for i in range(5):
            r = 0.1 - (i * 0.01)
            b = Circle(radius=r, color=WHITE, stroke_width=1).set_fill(WHITE, 0.2)
            b.move_to(soap_liquid.get_top() + RIGHT * ((i%3 - 1) * 0.4) + UP * 0.1)
            bubbles.add(b)
        soap_label = Text("Soap Water", font_size=24).next_to(beaker_outline, DOWN)
        soap_group = VGroup(beaker_outline, soap_liquid, bubbles, soap_label)
        # 3. Indicator Text
        indicator_text = Text("Natural Indicator", font_size=36, color=GOLD)
        telugu_sub = Text("(Sahaja Suchika)", font_size=24, color=GREY_B, slant=ITALIC)
        indicator_group = VGroup(indicator_text, telugu_sub).arrange(DOWN)
        # --- Animation Sequence ---
        # Phase 1: Close up of Turmeric (0s - 7s)
        # Narration: "Deeniki karanam 'Pasupu'..."
        self.play(
            FadeIn(turmeric_group, shift=UP),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        # Zoom effect (scale up)
        self.play(
            turmeric_group.animate.scale(1.2),
            run_time=2,
            rate_func=smooth
        )
        self.wait(2)
        # Phase 2: Natural Indicator Label (7s - 14s)
        # Narration: "Pasupu oka 'Sahaja Suchika'..."
        # Move bowl up to make room
        self.play(
            turmeric_group.animate.shift(UP * 1.5),
            run_time=1.5,
            rate_func=smooth
        )
        indicator_group.next_to(turmeric_group, DOWN, buff=0.5)
        self.play(Write(indicator_group), run_time=2)
        # Emphasize color changing property by flashing colors briefly on the text
        self.play(
            indicator_text.animate.set_color(RED),
            rate_func=linear,
            run_time=0.5
        )
        self.play(
            indicator_text.animate.set_color(GOLD),
            rate_func=linear,
            run_time=0.5
        )
        self.wait(2.5)
        # Phase 3: Split Screen Setup (14s - 20s)
        # Narration: "Eeroju manam 'Pasupu inka Sabbu Neellato'..."
        # Clean up text, move turmeric left
        self.play(
            FadeOut(indicator_group),
            turmeric_group.animate.scale(0.8).to_edge(LEFT, buff=1.5).shift(DOWN*1.5), # Reset position
            run_time=2,
            rate_func=smooth
        )
        # Bring in Soap group on Right
        soap_group.scale(0.96).to_edge(RIGHT, buff=1.5)
        self.play(
            Create(soap_group),
            run_time=2,
            rate_func=smooth
        )
        self.wait(2)
        # Phase 4: The Interaction/Arrow (20s - 27.26s)
        # Narration: "...oka prayogam cheddam."
        # Create Arrow
        arrow = Arrow(
            start=soap_group.get_left(), 
            end=turmeric_group.get_right(), 
            color=WHITE, 
            buff=0.2
        )
        self.play(GrowArrow(arrow), run_time=1.5)
        # Visualizing the "Reaction"
        # Extract a drop from soap, move to turmeric, turn turmeric red
        drop = Circle(radius=0.15, color=TEAL, fill_opacity=1)
        drop.move_to(soap_liquid.get_center())
        self.play(
            drop.animate.move_to(turmeric_powder.get_top() + UP*0.5),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            drop.animate.move_to(turmeric_powder.get_center()),
            run_time=0.5,
            rate_func=linear
        )
        # Chemical reaction: Base (Soap) + Turmeric -> Red
        self.play(
            FadeOut(drop),
            turmeric_powder.animate.set_color(RED),
            run_time=1,
            rate_func=smooth
        )
        # Final hold to fill time
        self.wait(2.76)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 27.26
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
