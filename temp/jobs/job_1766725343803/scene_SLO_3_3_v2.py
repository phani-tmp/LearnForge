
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
                # Setup
                config.background_color = BLACK
                # 1. Create Experts (The "Brain" Nodes)
                # Three distinct experts to show load balancing
                expert_radius = 0.8
                experts = VGroup(*[
                    Circle(radius=expert_radius, color=BLUE, fill_opacity=0.2, stroke_width=4)
                    for _ in range(3)
                ])
                experts.arrange(RIGHT, buff=2.5).shift(DOWN * 1.5)
                expert_labels = VGroup(*[
                    # Use double braces in f-string to produce LaTeX braces: E_{1}
                    MathTex(f"E_{{{i+1}}}", color=BLUE_A).move_to(e)
                    for i, e in enumerate(experts)
                ])
                expert_group = VGroup(experts, expert_labels)
                # 2. Previous Scene Context: The "Penalty"
                penalty_text = Text("Auxiliary Loss Penalty", color=RED, font_size=36).to_edge(UP, buff=1.0)
                penalty_cross = Cross(penalty_text, stroke_width=6, color=RED)
                penalty_group = VGroup(penalty_text, penalty_cross)
                # Initial Animation: Show Experts and the Problem
                self.play(
                    FadeIn(expert_group, shift=UP),
                    FadeIn(penalty_group, shift=DOWN),
                    run_time=1.5
                )
                self.wait(0.5)
                # 3. Action: Remove Penalty -> Introduce Bias
                # Narration: "DeepSeek-V3 solves this... instead of punishing..."
                bias_title = Text("Dynamic Bias Term", color=YELLOW, font_size=36).move_to(penalty_text)
                self.play(
                    FadeOut(penalty_group, scale=0.5),
                    run_time=1.0
                )
                self.play(
                    Write(bias_title),
                    run_time=1.0
                )
                # 4. Create Bias UI Bars (The "Attractiveness Score")
                # Visualizing a bar chart above each expert
                bars_bg = VGroup()
                bars_fill = VGroup()
                bar_labels = VGroup()
                trackers = []
                bar_width = 0.6
                bar_max_height = 1.5
                for exp in experts:
                    # Tracker for dynamic height (0 to 1)
                    t = ValueTracker(0.5)
                    trackers.append(t)
                    # Background frame
                    bg = Rectangle(width=bar_width, height=bar_max_height, color=GREY, fill_opacity=0.1, stroke_width=2)
                    bg.next_to(exp, UP, buff=0.2)
                    bars_bg.add(bg)
                    # Fill (dynamic)
                    fill = always_redraw(lambda t=t, bg=bg: 
                        Rectangle(
                            width=bar_width, 
                            height=bar_max_height * t.get_value(), 
                            color=YELLOW, 
                            fill_opacity=0.8, 
                            stroke_width=0
                        ).align_to(bg, DOWN)
                    )
                    bars_fill.add(fill)
                    # Label
                    label = MathTex(r"b_i", color=YELLOW, font_size=24).next_to(bg, UP, buff=0.1)
                    bar_labels.add(label)
                # Narration: "Think of this bias as a temporary attractiveness score..."
                self.play(
                    Create(bars_bg),
                    FadeIn(bars_fill),
                    Write(bar_labels),
                    run_time=1.5
                )
                # Equation visualization
                # FIX: tex_to_color_map splitting \text{} commands causes invalid LaTeX.
                # Include the full command in the key to preserve structure.
                equation = MathTex(
                    r"\text{Score} = \text{Affinity} + \text{Bias}",
                    tex_to_color_map={r"\text{Bias}": YELLOW, r"\text{Affinity}": BLUE}
                ).scale(0.8).next_to(bias_title, DOWN, buff=0.5)
                self.play(FadeIn(equation, shift=UP), run_time=1.0)
                # 5. Dynamic Traffic Flow Simulation
                # Narration: "...adjusts in real-time to control the flow..."
                # Helper to create a batch of traffic dots
                def create_traffic_batch(target_index, color=WHITE):
                    dots = VGroup(*[Dot(radius=0.08, color=color) for _ in range(5)])
                    dots.arrange(RIGHT, buff=0.2)
                    dots.move_to(UP * 2) # Start position
                    target = experts[target_index]
                    # Path animation
                    anims = []
                    for dot in dots:
                        # Randomize start slightly
                        dot.shift(RIGHT * np.random.uniform(-0.5, 0.5))
                        anims.append(
                            dot.animate(rate_func=linear, run_time=1.5).move_to(target.get_center()).set_opacity(0)
                        )
                    return dots, anims
                # Sequence 1: Bias shifts to Expert 1
                self.play(
                    trackers[0].animate.set_value(0.9), # High bias
                    trackers[1].animate.set_value(0.2),
                    trackers[2].animate.set_value(0.2),
                    run_time=0.5
                )
                dots1, anims1 = create_traffic_batch(0, color=YELLOW)
                self.add(dots1)
                self.play(*anims1)
                self.remove(dots1)
                # Sequence 2: Bias shifts to Expert 3 (Balancing load)
                self.play(
                    trackers[0].animate.set_value(0.3), # Lower bias
                    trackers[1].animate.set_value(0.3),
                    trackers[2].animate.set_value(0.9), # High bias
                    run_time=0.5
                )
                dots2, anims2 = create_traffic_batch(2, color=YELLOW)
                self.add(dots2)
                self.play(*anims2)
                self.remove(dots2)
                # Sequence 3: Balanced state
                self.play(
                    trackers[0].animate.set_value(0.6),
                    trackers[1].animate.set_value(0.6),
                    trackers[2].animate.set_value(0.6),
                    run_time=0.5
                )
                # Traffic spreads to all
                dots_all = VGroup()
                anims_all = []
                for i in range(3):
                    d, a = create_traffic_batch(i)
                    dots_all.add(d)
                    anims_all.extend(a)
                self.add(dots_all)
                self.play(*anims_all, run_time=1.5)
                self.remove(dots_all)
                # 6. Conclusion
                # Narration: "No Auxiliary Loss = Pure Performance"
                final_text = Text("No Auxiliary Loss = Pure Performance", font_size=42, gradient=(BLUE, YELLOW))
                final_text.move_to(equation)
                self.play(
                    ReplacementTransform(equation, final_text),
                    FadeOut(bias_title),
                    run_time=1.5
                )
                # Flash the experts to signify "Performance"
                self.play(
                    experts.animate.set_color(YELLOW),
                    rate_func=linear,
                    run_time=0.5
                )
                self.play(
                    experts.animate.set_color(BLUE),
                    rate_func=linear,
                    run_time=0.5
                )
                self.wait(2)
        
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
