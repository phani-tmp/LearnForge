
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
                The error IndentationError: unexpected indent is caused by inconsistent indentation in the provided code block. Specifically, the first line starts with 8 spaces, but subsequent lines jump to 16 spaces without a preceding statement (like if or def) that opens a new block.
        Here is the corrected code with normalized indentation (all lines aligned).
                # 1. SETUP: Experts (Lanes) and Router
                # ------------------------------------
                # Create 3 Experts (Lanes)
                expert_box_config = {"height": 2.5, "width": 1.5, "fill_opacity": 0.5, "stroke_width": 2}
                expert_left = Rectangle(color=BLUE, **expert_box_config).move_to(3 * LEFT + 1 * UP)
                expert_center = Rectangle(color=BLUE, **expert_box_config).move_to(ORIGIN + 1 * UP)
                expert_right = Rectangle(color=BLUE, **expert_box_config).move_to(3 * RIGHT + 1 * UP)
                experts = VGroup(expert_left, expert_center, expert_right)
                # Labels for Experts
                label_l = Text("Expert 1", font_size=20).next_to(expert_left, DOWN)
                label_c = Text("Expert 2", font_size=20).next_to(expert_center, DOWN)
                label_r = Text("Expert 3", font_size=20).next_to(expert_right, DOWN)
                labels = VGroup(label_l, label_c, label_r)
                # Scoreboards (Bias Terms)
                # Using MathTex for the bias values
                score_bg_config = {"width": 1.5, "height": 0.8, "color": GREY, "fill_opacity": 0.2}
                sb_l_bg = Rectangle(**score_bg_config).next_to(expert_left, UP, buff=0.1)
                sb_c_bg = Rectangle(**score_bg_config).next_to(expert_center, UP, buff=0.1)
                sb_r_bg = Rectangle(**score_bg_config).next_to(expert_right, UP, buff=0.1)
                sb_bgs = VGroup(sb_l_bg, sb_c_bg, sb_r_bg)
                # Initial Scores (Bias = 1.0)
                score_val_l = MathTex(r"\beta = 1.0", color=GREEN, font_size=28).move_to(sb_l_bg)
                score_val_c = MathTex(r"\beta = 1.5", color=GREEN, font_size=28).move_to(sb_c_bg) # Slightly higher preference initially
                score_val_r = MathTex(r"\beta = 1.0", color=GREEN, font_size=28).move_to(sb_r_bg)
                scores = VGroup(score_val_l, score_val_c, score_val_r)
                # Router (Source)
                router = Triangle(color=WHITE, fill_opacity=1).scale(0.3).rotate(60*DEGREES).move_to(3.5 * DOWN)
                router_label = Text("Router", font_size=24).next_to(router, DOWN)
                # Animation: Setup Scene
                self.play(
                    FadeIn(experts),
                    FadeIn(labels),
                    FadeIn(router),
                    FadeIn(router_label),
                    run_time=1.5
                )
                self.play(
                    Create(sb_bgs),
                    Write(scores),
                    run_time=1.5
                )
                self.wait(0.5)
                # 2. PHASE 1: Traffic flows to Center (Highest Bias)
                # --------------------------------------------------
                # Helper to create traffic dots
                def get_traffic_dot():
                    return Dot(color=YELLOW, radius=0.08).move_to(router.get_center())
                # Create a stream of dots moving to center
                traffic_stream_1 = []
                for i in range(8):
                    d = get_traffic_dot()
                    # Target is random point inside center expert
                    # FIX: Use np.array instead of Vector for coordinate math
                    target = expert_center.get_center() + np.array([np.random.uniform(-0.4, 0.4), np.random.uniform(-1, 1), 0])
                    traffic_stream_1.append(
                        Succession(
                            FadeIn(d, run_time=0.1),
                            MoveAlongPath(d, Line(router.get_center(), target), run_time=1.5, rate_func=linear),
                            FadeOut(d, run_time=0.2)
                        )
                    )
                self.play(
                    LaggedStart(*traffic_stream_1, lag_ratio=0.2),
                    run_time=3.0
                )
                # 3. PHASE 2: Overload & Bias Adjustment
                # --------------------------------------
                # Visual cue: Center expert turns red (Busy)
                self.play(
                    expert_center.animate.set_color(RED).set_opacity(0.6),
                    run_time=0.5
                )
                # Narration visual: "Lowering bias score"
                # Change Beta from 1.5 to 0.1 (making it unattractive)
                new_score_c = MathTex(r"\beta = 0.1", color=RED, font_size=28).move_to(sb_c_bg)
                # Indicate the change
                self.play(
                    Transform(score_val_c, new_score_c),
                    Flash(sb_c_bg, color=RED, flash_radius=1.0),
                    run_time=1.5
                )
                # Slight pause to register the change
                self.wait(0.5)
                # 4. PHASE 3: Traffic Diverts (Load Balancing)
                # --------------------------------------------
                # Create diverted traffic streams
                traffic_diverted = []
                # Generate 12 dots
                for i in range(12):
                    d = get_traffic_dot()
                    # Alternate between Left (Expert 1) and Right (Expert 3)
                    if i % 2 == 0:
                        target_expert = expert_left
                    else:
                        target_expert = expert_right
                    # FIX: Use np.array instead of Vector for coordinate math
                    target_pos = target_expert.get_center() + np.array([np.random.uniform(-0.4, 0.4), np.random.uniform(-1, 1), 0])
                    # Use a curved path (Bezier) to show redirection
                    p0 = router.get_center()
                    p1 = router.get_center() + UP * 2 # Control point
                    p2 = target_pos
                    traffic_diverted.append(
                        Succession(
                            FadeIn(d, run_time=0.1),
                            MoveAlongPath(d, CubicBezier(p0, p0 + UP, p2 + DOWN, p2), run_time=1.8, rate_func=smooth),
                            FadeOut(d, run_time=0.2)
                        )
                    )
                # Animate the diversion
                self.play(
                    LaggedStart(*traffic_diverted, lag_ratio=0.15),
                    run_time=5.0
                )
                # 5. PHASE 4: Conclusion & Text Overlay
                # -------------------------------------
                # Text Overlay
                title_text = Text("Dynamic Bias Adjustment", font_size=48, color=YELLOW).to_edge(UP)
                subtitle_text = Text("Auxiliary-Loss-Free Load Balancing", font_size=32, color=WHITE).next_to(title_text, DOWN)
                text_group = VGroup(title_text, subtitle_text)
                # Create a background for text to ensure visibility
                # FIX: Typo SurroundingRectangleangle -> SurroundingRectangle
                text_bg = SurroundingRectangle(text_group, color=BLACK, fill_opacity=0.8, buff=0.2)
                self.play(
                    FadeIn(text_bg),
                    Write(title_text),
                    run_time=1.5
                )
                self.play(
                    FadeIn(subtitle_text),
                    run_time=1.0
                )
                # Normalize colors slightly to show system is stable
                self.play(
                    expert_center.animate.set_color(BLUE).set_opacity(0.5),
                    score_val_c.animate.set_color(ORANGE), # Stays lower but not critical red
                    run_time=1.5
                )
                # Final wait to reach ~26s total
                self.wait(4)
        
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
