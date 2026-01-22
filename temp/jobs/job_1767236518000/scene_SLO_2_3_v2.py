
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
                The error log indicates a Docker connectivity issue, but analyzing the Python code reveals a likely NameError that would crash the render even if Docker were working. The variable RR_RED is used in Phase 5 but is not a standard Manim color constant (like RED, RED_A, etc.).
        **Fix Applied:**
        1.  Changed RR_RED to RED_E (a standard deep red color in Manim).
        2.  Ensured LIGHT_GREY is LIGHT_GRAY (safer alias).
        Here is the corrected inner code:
                # ---------------------------------------------------------
                # SETUP OBJECTS
                # ---------------------------------------------------------
                # 1. Background & Layout
                # No specific background color requested, default is black.
                # 2. Turmeric Paper (Yellow Rectangle)
                paper = Rectangle(width=5, height=6, fill_color=YELLOW, fill_opacity=1, color=ORANGE, stroke_width=4)
                paper.shift(RIGHT * 2.5)
                paper_label = MathTex(r"\text{Turmeric Paper (Indicator)}", color=YELLOW)
                paper_label.scale(0.7)
                paper_label.next_to(paper, UP)
                # 3. Bowl of Soapy Water
                # Creating a bowl shape using a semi-circle (Arc) and a line
                bowl_radius = 1.2
                bowl_arc = Arc(radius=bowl_radius, start_angle=PI, angle=PI, color=WHITE, stroke_width=4)
                bowl_top = Line(LEFT * bowl_radius, RIGHT * bowl_radius, color=WHITE, stroke_width=4)
                bowl_top.move_to(bowl_arc.get_top())
                # Water content (Filled semi-circle)
                water = Sector(outer_radius=bowl_radius-0.1, start_angle=PI, angle=PI, color=BLUE_A, fill_opacity=0.8)
                water.move_to(bowl_arc.get_center())
                bowl_group = VGroup(water, bowl_arc, bowl_top)
                bowl_group.shift(LEFT * 4 + DOWN * 1.5)
                bowl_label = MathTex(r"\text{Soap Water (Base)}", color=BLUE)
                bowl_label.scale(0.7)
                bowl_label.next_to(bowl_group, DOWN)
                # 4. Paint Brush
                handle = Rectangle(width=0.2, height=2.5, fill_color=interpolate_color(ORANGE, BLACK, 0.5), fill_opacity=1, color=GREY)
                ferrule = Rectangle(width=0.25, height=0.4, fill_color=GREY, fill_opacity=1, color=GREY)
                bristles = Rectangle(width=0.3, height=0.6, fill_color=WHITE, fill_opacity=1, color=LIGHT_GRAY)
                # Align parts
                ferrule.next_to(handle, DOWN, buff=0)
                bristles.next_to(ferrule, DOWN, buff=0)
                # Tip point for tracking
                brush_tip = Vector([0, -0.3, 0]) # Relative offset to the very tip
                brush = VGroup(handle, ferrule, bristles)
                # Center the brush group so we can manipulate it easily
                brush.move_to(ORIGIN)
                brush.shift(LEFT * 4 + UP * 1) # Initial position above bowl
                # ---------------------------------------------------------
                # ANIMATION SEQUENCE
                # ---------------------------------------------------------
                # Phase 1: Intro Scene (2 seconds)
                self.play(
                    FadeIn(paper),
                    Write(paper_label),
                    FadeIn(bowl_group),
                    Write(bowl_label),
                    FadeIn(brush),
                    run_time=2
                )
                self.wait(0.5)
                # Phase 2: Dipping the Brush (3 seconds)
                # Move brush down into water
                dip_target = bowl_group.get_top() + UP * 0.5
                self.play(
                    brush.animate.move_to(dip_target),
                    run_time=1,
                    rate_func=smooth
                )
                # Dip animation (down and up) + Color change
                self.play(
                    brush.animate.shift(DOWN * 0.8),
                    run_time=0.5,
                    rate_func=linear
                )
                # Change bristle color to indicate soapy water
                self.play(
                    bristles.animate.set_fill(BLUE_A),
                    brush.animate.shift(UP * 0.8),
                    run_time=0.5,
                    rate_func=linear
                )
                self.wait(0.5)
                # Phase 3: Moving to Paper (1.5 seconds)
                # Move brush to the starting position on the paper
                # We will draw a flower using a parametric curve
                # Define the flower path (Rose curve: r = cos(k * theta))
                # k=5 creates 5 petals
                def rose_func(t):
                    # Scale factor 1.5, shifted to paper center
                    scale = 1.5
                    center = paper.get_center()
                    theta = t
                    r = scale * np.cos(5 * theta)
                    x = center[0] + r * np.cos(theta)
                    y = center[1] + r * np.sin(theta)
                    return np.array([x, y, 0])
                # Create the visual path object (The "Ink")
                flower_path = ParametricFunction(
                    rose_func, 
                    t_range=[0, PI], 
                    fill_opacity=0, 
                    stroke_color=RED, 
                    stroke_width=6
                )
                # Get start point
                start_point = rose_func(0)
                # Move brush to start
                # Calculate offset to place bristles at the point, not the handle center
                brush_offset = brush.get_center() - bristles.get_bottom()
                self.play(
                    brush.animate.move_to(start_point + brush_offset),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Phase 4: Drawing the Flower (Magic Moment) (8 seconds)
                # As the brush touches paper, bristles turn RED
                self.play(bristles.animate.set_fill(RED), run_time=0.5)
                # Animate drawing
                # We use a ValueTracker to move the brush while Creating the path
                t_tracker = ValueTracker(0)
                # Updater to keep brush at the tip of the drawing
                def update_brush(mob):
                    t = t_tracker.get_value()
                    point = rose_func(t)
                    mob.move_to(point + brush_offset)
                brush.add_updater(update_brush)
                # Narration context: "Notice the yellow turns red!"
                reaction_eq = MathTex(r"\text{Base} + \text{Turmeric} \rightarrow \text{Red}", color=RED)
                reaction_eq.scale(0.8)
                reaction_eq.to_edge(UP)
                self.play(
                    Create(flower_path, rate_func=linear),
                    t_tracker.animate(rate_func=linear).set_value(PI),
                    Write(reaction_eq),
                    run_time=8
                )
                brush.remove_updater(update_brush)
                # Phase 5: Conclusion (2 seconds)
                # Move brush away to reveal full art
                self.play(
                    brush.animate.shift(LEFT * 2 + UP * 1),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Pulse the flower to emphasize the result
                self.play(
                    flower_path.animate.scale(1.1).set_color(RED_E),
                    rate_func=linear,
                    run_time=0.5
                )
                self.play(
                    flower_path.animate.scale(1/1.1),
                    rate_func=linear,
                    run_time=0.5
                )
                self.wait(1)
        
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
