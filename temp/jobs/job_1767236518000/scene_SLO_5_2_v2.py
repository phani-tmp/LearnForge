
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
                Here is the corrected inner code. I have added import random to ensure the random functions work, and replaced the direct property assignment metal_chunk.height = 0.3 with the correct method metal_chunk.set_height(0.3) (or scale_to_fit_height) to ensure the geometry updates correctly.
                # Inner logic for Scene 5: Properties of Acids
                # Duration: ~20 seconds
                # 1. Setup Test Tubes
                tube_config = {"height": 3.0, "width": 0.6, "corner_radius": 0.3, "stroke_color": WHITE, "stroke_width": 2}
                tubes = VGroup(*[RoundedRectangle(**tube_config) for _ in range(6)])
                tubes.arrange(RIGHT, buff=0.8)
                tubes.shift(DOWN * 0.5)
                # 2. Setup Rack (Visual shelf)
                rack_line = Line(start=tubes.get_left() + LEFT*0.5, end=tubes.get_right() + RIGHT*0.5, color=GREY)
                rack_line.next_to(tubes, DOWN, buff=0)
                rack_legs = VGroup(
                    Line(start=rack_line.get_start(), end=rack_line.get_start() + DOWN, color=GREY),
                    Line(start=rack_line.get_end(), end=rack_line.get_end() + DOWN, color=GREY)
                )
                rack = VGroup(rack_line, rack_legs)
                # 3. Setup Liquid (Lemon Juice)
                liquids = VGroup()
                for tube in tubes:
                    # Create a shape that fits inside the tube
                    liq = RoundedRectangle(height=1.5, width=0.5, corner_radius=0.2)
                    liq.set_stroke(width=0)
                    liq.set_fill(YELLOW, opacity=0.7)
                    liq.move_to(tube.get_bottom() + UP * 0.1, aligned_edge=DOWN) # slightly up to not overlap stroke
                    liquids.add(liq)
                # 4. Setup Metals
                # Colors: Copper(Redish), Zinc(Blue-Grey), Magnesium(White), Iron(Dark Grey)
                metal_colors = [MAROON, BLUE_E, WHITE, GREY, TEAL, GREY_BROWN]
                metal_labels = [r"Cu", r"Zn", r"Mg", r"Fe", r"Al", r"Pb"]
                metals = VGroup()
                labels = VGroup()
                for i, (tube, color, lbl) in enumerate(zip(tubes, metal_colors, metal_labels)):
                    # Create irregular metal chunk using a small polygon
                    metal_chunk = RegularPolygon(n=6, start_angle=0.5, color=color, fill_opacity=1)
                    # Fix: Use set_height instead of direct property assignment
                    metal_chunk.set_height(0.3)
                    # Position initially above the tube
                    metal_chunk.move_to(tube.get_top() + UP * 2)
                    metals.add(metal_chunk)
                    # Create Label
                    text_label = MathTex(lbl).scale(0.8)
                    text_label.next_to(tube, UP, buff=0.5)
                    labels.add(text_label)
                # 5. Setup Bubbles
                # We will create a group of bubbles for the active metals (Indices 1, 2, 3 usually react well with weak acid)
                # Reacting indices: 1 (Zn), 2 (Mg), 3 (Fe), 4 (Al)
                reacting_indices = [1, 2, 3, 4, 5] 
                bubbles = VGroup()
                # Helper to create random bubbles
                for i in reacting_indices:
                    tube_bubbles = VGroup()
                    # Create 15 small circles per tube
                    for _ in range(15):
                        r = random.uniform(0.03, 0.06)
                        b = Circle(radius=r, color=WHITE, stroke_width=1, fill_opacity=0.3)
                        # Random start position within the liquid area
                        # Check bounds carefully to avoid index errors if tubes list is modified
                        if i < len(tubes):
                            start_x = tubes[i].get_center()[0] + random.uniform(-0.2, 0.2)
                            start_y = tubes[i].get_bottom()[1] + random.uniform(0.2, 0.5)
                            b.move_to([start_x, start_y, 0])
                            tube_bubbles.add(b)
                    bubbles.add(tube_bubbles)
                # --- ANIMATION SEQUENCE ---
                # A. Intro: Show Rack and Tubes (2s)
                self.play(
                    Create(tubes),
                    Create(rack),
                    run_time=2,
                    rate_func=linear
                )
                # B. Pour Liquid (3s)
                # Animate liquids growing from bottom
                juice_label = MathTex(r"\text{Lemon Juice (Acid)}").to_edge(UP)
                self.play(
                    LaggedStart(*[GrowFromEdge(liq, DOWN) for liq in liquids], lag_ratio=0.1),
                    Write(juice_label),
                    run_time=3
                )
                # C. Drop Metals (3s)
                # Animate metals falling into tubes and labels appearing
                # Target position is bottom of tube inside liquid
                metal_anims = []
                for i, metal in enumerate(metals):
                    target = liquids[i].get_bottom() + UP * 0.3
                    metal_anims.append(
                        AnimationGroup(
                            metal.animate.move_to(target),
                            FadeIn(labels[i], shift=DOWN),
                        )
                    )
                self.play(
                    LaggedStart(*metal_anims, lag_ratio=0.2),
                    run_time=3,
                    rate_func=smooth
                )
                # D. Reaction Bubbles (12s)
                # We define an updater to make bubbles rise and reset
                # Since we cannot define classes, we use a closure-based updater
                def create_bubble_updater(speed_factor):
                    def updater(mob, dt):
                        mob.shift(UP * dt * speed_factor)
                        # If bubble goes above liquid, reset to bottom (simulating continuous stream)
                        # Using the liquid object's top as threshold (approx y = -0.5 based on setup)
                        if mob.get_y() > -0.5: 
                            mob.set_y(mob.get_y() - 1.2) # Reset down
                            mob.set_opacity(0) # Hide momentarily
                        else:
                            # Fade in as they rise
                            current_opacity = mob.get_fill_opacity()
                            if current_opacity < 0.5:
                                mob.set_opacity(current_opacity + dt)
                    return updater
                # Assign updaters to bubbles
                for tube_group in bubbles:
                    for bubble in tube_group:
                        # Random speed for organic look
                        speed = random.uniform(0.5, 1.0)
                        bubble.add_updater(create_bubble_updater(speed))
                # Add bubbles to scene
                self.add(bubbles)
                # Text for reaction
                reaction_text = MathTex(r"\text{Metal} + \text{Acid} \rightarrow \text{Salt} + H_2 \uparrow").next_to(juice_label, DOWN)
                bubble_label = MathTex(r"\text{Hydrogen Bubbles}").move_to(DOWN * 2.5)
                self.play(
                    Write(reaction_text),
                    FadeIn(bubble_label),
                    run_time=2
                )
                # Let the bubbles rise for the remaining narration time
                self.wait(10)
                # Cleanup updaters to stop animation
                for tube_group in bubbles:
                    for bubble in tube_group:
                        bubble.clear_updaters()
        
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
