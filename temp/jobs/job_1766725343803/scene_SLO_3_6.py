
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
                # Scene 3: Innovative Routing: The Auxiliary-Loss-Free Load Balancing Strategy - Part 6
        # Duration: ~22.75 seconds
        # 1. Setup Objects
        # Create the "Massive Network" grid (representing 671B parameters/experts)
        # We use a dense grid of dots to represent the scale
        rows, cols = 12, 16
        expert_grid = VGroup()
        for i in range(rows):
            for j in range(cols):
                dot = Dot(radius=0.06, color=BLUE_D)
                # Add slight jitter for organic feel
                dot.move_to(np.array([
                    (j - cols / 2) * 0.6,
                    (i - rows / 2) * 0.5,
                    0
                ]))
                expert_grid.add(dot)
        # Start large (zoomed in effect) then scale down
        expert_grid.scale(2.0)
        # 2. Data Flow Elements
        # Create streams of data (small particles) flowing through the grid
        data_particles = VGroup()
        for _ in range(40):
            p = Dot(radius=0.04, color=YELLOW)
            p.move_to(np.array([
                np.random.uniform(-5, 5),
                np.random.uniform(4, 7), # Start above screen
                0
            ]))
            data_particles.add(p)
        # 3. Checklist Elements
        checklist_bg = Rectangle(
            height=4, width=5, 
            fill_color=BLACK, fill_opacity=0.8, 
            stroke_color=WHITE, stroke_width=2
        ).to_edge(RIGHT, buff=0.5)
        check_1 = Tex(r"$\checkmark$ Balanced Load", color=GREEN, font_size=36)
        check_2 = Tex(r"$\checkmark$ No Penalty", color=GREEN, font_size=36)
        check_3 = Tex(r"$\checkmark$ Efficient Training", color=GREEN, font_size=36)
        checklist_group = VGroup(check_1, check_2, check_3).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        checklist_group.move_to(checklist_bg.get_center())
        # 4. Logo Elements
        ds_text = Text("DeepSeek", font_size=72, color=BLUE)
        v3_text = Text("V3", font_size=72, color=YELLOW)
        logo_group = VGroup(ds_text, v3_text).arrange(RIGHT, buff=0.2)
        logo_bg = Rectangle(width=14, height=8, color=BLACK, fill_color=BLACK, fill_opacity=1)
        # ANIMATION SEQUENCE
        # A. Zoom Out and Reveal Network (0s - 4s)
        # Narration: "Finally, to act as a safety net..."
        self.play(
            FadeIn(expert_grid, run_time=1),
            run_time=1
        )
        self.play(
            expert_grid.animate.scale(0.4), # Zoom out effect
            run_time=3,
            rate_func=smooth
        )
        # B. Symmetrical Flow & Safety Net (4s - 10s)
        # Narration: "...they include a very lightweight 'sequence-wise' balance check..."
        # Animate particles flowing down through the grid
        def update_particles(mob, dt):
            for dot in mob:
                dot.shift(DOWN * 3 * dt)
                # Reset if goes below
                if dot.get_y() < -4:
                    dot.set_y(np.random.uniform(4, 6))
                    dot.set_x(np.random.uniform(-4, 4))
                    # Change color to show processing
                    dot.set_color(random.choice([YELLOW, TEAL, WHITE]))
        self.add(data_particles)
        data_particles.add_updater(update_particles)
        # Visualizing the "Safety Net" - A scanning bar
        scan_line = Line(start=LEFT*5, end=RIGHT*5, color=GREEN_E, stroke_width=4, stroke_opacity=0.5)
        scan_line.move_to(UP*3)
        self.play(
            Create(scan_line),
            run_time=1
        )
        self.play(
            scan_line.animate.move_to(DOWN*3),
            run_time=3,
            rate_func=linear
        )
        self.play(FadeOut(scan_line), run_time=0.5)
        self.wait(1.5)
        # C. Checklist Appearance (10s - 18s)
        # Narration: "The result is a model that achieves perfect load balancing..."
        self.play(FadeIn(checklist_bg), run_time=0.5)
        items = [check_1, check_2, check_3]
        for item in items:
            self.play(
                Write(item),
                run_time=1.5  # Slow write for emphasis
            )
            self.wait(0.5)
        # Narration: "...without ever having to sacrifice its intelligence..."
        # Highlight the grid one last time with a pulse
        self.play(
            expert_grid.animate.set_color(TEAL),
            run_time=1
        )
        self.play(
            expert_grid.animate.set_color(BLUE_D),
            run_time=1
        )
        # D. Fade to Logo (18s - 22.75s)
        # Narration: "This is key to how DeepSeek-V3 runs so efficiently."
        # Stop particle updates before fading
        data_particles.remove_updater(update_particles)
        self.play(
            FadeIn(logo_bg), # Cover everything
            run_time=1
        )
        self.play(
            Write(logo_group),
            run_time=2
        )
        self.wait(1.75) # Pad to exact duration
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 22.748
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
