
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
                Here is the corrected code. The primary issue in the logic was that self.add(flower_path) was called before Create(flower_path), which can prevent the animation from playing correctly. Additionally, the t_tracker was not being animated in the self.play call, causing the brush to stay stuck at the start position while the line appeared.
                # 1. SETUP OBJECTS
                # ----------------
                # Turmeric Paper (Dry, Yellow)
                paper = Rectangle(height=5, width=4, fill_color=YELLOW, fill_opacity=1, color=GOLD)
                paper.move_to(2 * RIGHT)
                # Paper Texture/Label
                paper_label = MathTex(r"\text{Turmeric Paper}", color=BLACK).scale(0.6)
                paper_label.next_to(paper, UP)
                # Soap Water Cup
                cup_body = Rectangle(width=1.5, height=1.8, fill_color=BLUE_A, fill_opacity=0.4, color=WHITE)
                cup_liquid = Rectangle(width=1.5, height=1.4, fill_color=BLUE_B, fill_opacity=0.6, stroke_width=0)
                cup_liquid.align_to(cup_body, DOWN)
                # Bubbles (Froth)
                bubbles = VGroup()
                for _ in range(8):
                    r = 0.05 + np.random.random() * 0.05
                    b = Circle(radius=r, color=WHITE, fill_opacity=0.5, stroke_width=1)
                    # Random placement on top of liquid
                    x_pos = np.random.uniform(-0.6, 0.6)
                    y_pos = np.random.uniform(-0.1, 0.2)
                    b.move_to(cup_liquid.get_top() + np.array([x_pos, y_pos, 0]))
                    bubbles.add(b)
                cup_group = VGroup(cup_liquid, cup_body, bubbles)
                cup_group.move_to(4 * LEFT + 1.5 * DOWN)
                cup_label = MathTex(r"\text{Soap Water (Base)}").scale(0.6)
                cup_label.next_to(cup_group, DOWN)
                # Paint Brush
                handle = Rectangle(width=0.15, height=2.5, fill_color=MAROON, fill_opacity=1, stroke_width=0)
                ferrule = Rectangle(width=0.2, height=0.4, fill_color=GREY, fill_opacity=1, stroke_width=0)
                ferrule.next_to(handle, DOWN, buff=0)
                bristles = Rectangle(width=0.25, height=0.5, fill_color=WHITE, fill_opacity=1, stroke_width=0) # Starts white/dry
                bristles.next_to(ferrule, DOWN, buff=0)
                brush = VGroup(handle, ferrule, bristles)
                # Position brush initially off-screen or near
                brush.move_to(4 * LEFT + 2 * UP)
                brush.rotate(PI/12)
                # 2. ANIMATION SEQUENCE (Total ~24s)
                # ----------------------------------
                # Phase 1: Scene Setup (0s - 4s)
                self.play(
                    FadeIn(paper),
                    Write(paper_label),
                    FadeIn(cup_group),
                    Write(cup_label),
                    run_time=3,
                    rate_func=linear
                )
                self.wait(1)
                # Phase 2: Dipping Brush (4s - 9s)
                # Move brush to cup
                dip_target = cup_group.get_top() + 0.5 * UP
                self.play(
                    brush.animate.move_to(dip_target).rotate(-PI/12), # Straighten up
                    run_time=2,
                    rate_func=smooth
                )
                # Dip down
                self.play(
                    brush.animate.shift(0.5 * DOWN),
                    run_time=0.5,
                    rate_func=linear
                )
                # Change bristle color to show it's wet (Blueish)
                self.play(
                    bristles.animate.set_fill(BLUE_B),
                    run_time=0.5
                )
                # Move up and towards paper
                self.play(
                    brush.animate.shift(0.5 * UP),
                    run_time=0.5
                )
                self.play(
                    brush.animate.move_to(paper.get_center() + 1.5 * LEFT + 1.5 * UP).rotate(PI/6), # Angle for drawing
                    run_time=1.5,
                    rate_func=smooth
                )
                # Phase 3: Drawing the Flower (9s - 19s)
                # Define the flower shape path
                def rose_curve(t):
                    k = 5
                    r = 1.2 * np.cos(k * t)
                    # Center on paper
                    center = paper.get_center()
                    x = r * np.cos(t) + center[0]
                    y = r * np.sin(t) + center[1]
                    return np.array([x, y, 0])
                flower_path = ParametricFunction(
                    rose_curve, 
                    t_range=[0, PI, 0.01], 
                    color=RED, # Reaction Color
                    stroke_width=6
                )
                # Tracker for brush movement
                t_tracker = ValueTracker(0)
                # Updater to move brush along the curve
                def update_brush(m):
                    t = t_tracker.get_value()
                    target_point = rose_curve(t)
                    m.move_to(target_point)
                    m.shift(1.6 * UL) # Visual offset for handle
                brush.add_updater(update_brush)
                # Animate creation and brush movement synced
                self.play(
                    Create(flower_path),
                    t_tracker.animate.set_value(PI),
                    run_time=10, 
                    rate_func=linear
                )
                brush.remove_updater(update_brush)
                # Phase 4: Reaction Explanation (19s - 24.26s)
                # Move brush away
                self.play(
                    brush.animate.shift(3 * LEFT),
                    run_time=1,
                    rate_func=smooth
                )
                # Chemical Equation
                reaction_text = MathTex(
                    r"\text{Curcumin} + \text{Base} \rightarrow ", r"\text{Red Color}"
                ).scale(0.7)
                reaction_text[1].set_color(RED)
                reaction_text.to_edge(DOWN)
                self.play(
                    Write(reaction_text),
                    run_time=3
                )
                self.wait(1.26)
        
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
