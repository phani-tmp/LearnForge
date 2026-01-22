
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
                # Scene 5: Balancing the Workload: Auxiliary-Loss-Free Strategy - Part 6
        # 1. SETUP EXPERT GRID (The 64 Experts)
        # Represented as an 8x8 grid of squares on the left side
        expert_size = 0.5
        grid_spacing = 0.1
        experts = VGroup()
        for i in range(8):
            row = VGroup()
            for j in range(8):
                expert = Square(side_length=expert_size)
                expert.set_stroke(width=1, color=BLUE_C)
                expert.set_fill(BLUE_E, opacity=0.5)
                row.add(expert)
            row.arrange(RIGHT, buff=grid_spacing)
            experts.add(row)
        experts.arrange(DOWN, buff=grid_spacing)
        experts.to_edge(LEFT, buff=1.0)
        # Labels for the grid
        grid_label = Text("64 Experts", font_size=24, color=BLUE_A).next_to(experts, UP)
        # 2. SETUP GRAPHS (Right Side)
        # UP Graph: Load Balance (Variance -> 0)
        # DOWN Graph: Model Accuracy (Accuracy -> High)
        axes_config = {
            "x_range": [0, 10, 2],
            "y_range": [0, 1, 0.5],
            "x_length": 5,
            "y_length": 2,
            "axis_config": {"include_tip": False, "color": GREY},
        }
        # Graph 1: Load Variance (Lower is better)
        axes_load = Axes(**axes_config)
        label_load = Text("Load Variance (Balance)", font_size=20).next_to(axes_load, UP)
        graph_group_1 = VGroup(axes_load, label_load).to_edge(UR, buff=1.0).shift(DOWN*0.5)
        # Graph 2: Accuracy (Higher is better)
        axes_acc = Axes(**axes_config)
        label_acc = Text("Model Accuracy", font_size=20).next_to(axes_acc, UP)
        graph_group_2 = VGroup(axes_acc, label_acc).next_to(graph_group_1, DOWN, buff=1.0)
        # Curves (defined but not added yet)
        # Load variance drops to near zero (perfect balance)
        curve_load = axes_load.plot(lambda x: 0.8 * np.exp(-x) + 0.05, color=GREEN) 
        # Accuracy climbs logarithmically
        curve_acc = axes_acc.plot(lambda x: 0.9 * (1 - np.exp(-0.8*x)), color=GOLD)
        # 3. INITIALIZATION ANIMATION (0s - 4s)
        # "This system creates a self-correcting feedback loop."
        self.play(
            FadeIn(experts),
            Write(grid_label),
            FadeIn(graph_group_1),
            FadeIn(graph_group_2),
            run_time=2
        )
        # 4. BIAS ADJUSTMENT VISUALIZATION (4s - 10s)
        # "If an expert is underutilized, its bias goes up..."
        # Highlight a specific expert
        target_expert = experts[3][4] # Select one expert
        highlight_box = SurroundingRectangle(target_expert, color=YELLOW, buff=0.05)
        # Math for Bias increase
        bias_math_up = MathTex(r"b_i \leftarrow b_i + \gamma", color=YELLOW, font_size=32)
        bias_math_up.next_to(experts, RIGHT, buff=0.5).shift(UP*1.5)
        self.play(Create(highlight_box), run_time=0.5)
        self.play(
            target_expert.animate.set_fill(RED, opacity=0.8), # Underutilized indicator
            Write(bias_math_up),
            run_time=1.5
        )
        # "...attracting more work. If overutilized, bias goes down."
        bias_math_down = MathTex(r"b_i \leftarrow b_i - \gamma", color=RED, font_size=32)
        bias_math_down.next_to(bias_math_up, DOWN, buff=0.2)
        self.play(
            target_expert.animate.set_fill(BLUE, opacity=0.8), # Overutilized indicator
            ReplacementTransform(bias_math_up.copy(), bias_math_down), # Transform copy to keep logic flow
            run_time=1.5
        )
        # "Achieves perfect load balancing naturally"
        # Reset expert color and remove math
        self.play(
            target_expert.animate.set_fill(BLUE_E, opacity=0.5),
            FadeOut(highlight_box),
            FadeOut(bias_math_up),
            FadeOut(bias_math_down),
            run_time=1
        )
        # 5. THE DATA RIVER & GRAPH UPDATES (10s - 19s)
        # "Allowing DeepSeek-V3 to focus 100% of its learning power..."
        # Create particles flowing into ALL experts to show perfect distribution
        particles = VGroup()
        particle_anims = []
        # Generate a batch of particles
        for r in range(8):
            for c in range(8):
                # Create a dot
                p = Dot(radius=0.06, color=TEAL_A)
                # Start point (clustered left of grid)
                start_pos = experts.get_left() + LEFT*1.5 + UP*(np.random.random()*4 - 2)
                p.move_to(start_pos)
                # Target specific expert
                target = experts[r][c].get_center()
                # Path: Line to expert
                path = Line(start_pos, target)
                particles.add(p)
                # Animation: Move and Fade
                anim = MoveAlongPath(p, path, rate_func=linear, run_time=3)
                particle_anims.append(anim)
        # Add particles to scene (invisible initially)
        self.add(particles)
        # Animate Graphs and Particles simultaneously
        # Using LaggedStart for particles to make it look like a continuous stream
        self.play(
            LaggedStart(*particle_anims, lag_ratio=0.02),
            Create(curve_load, run_time=6, rate_func=linear),
            Create(curve_acc, run_time=6, rate_func=linear),
            # Pulse the experts to show they are processing
            experts.animate.set_stroke(width=2, color=TEAL).set_fill(TEAL, opacity=0.3),
            run_time=8
        )
        # 6. CONCLUSION (19s - 23.54s)
        # "Result: High Efficiency, No Performance Cost"
        result_text = VGroup(
            Text("Result: High Efficiency", color=GREEN, font_size=36),
            Text("No Performance Cost", color=WHITE, font_size=36)
        ).arrange(DOWN).move_to(experts.get_center())
        # Create a background panel for text to make it pop over the grid
        text_bg = RoundedRectangle(corner_radius=0.2, height=2.5, width=6, fill_color=BLACK, fill_opacity=0.85, stroke_color=WHITE)
        text_bg.move_to(result_text)
        self.play(
            FadeIn(text_bg),
            Write(result_text),
            experts.animate.set_opacity(0.2), # Dim the experts
            run_time=2
        )
        self.wait(2.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 23.54
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
