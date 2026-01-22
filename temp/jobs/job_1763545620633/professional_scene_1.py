
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Engaging intro
        title = Text("Visualize the core Query-Key-Value calcu", font_size=42, color=WHITE, weight=BOLD)
        title.to_edge(UP)
        
        # Animated background elements
        background_circles = VGroup(*[
            Circle(radius=0.3, color=BLUE_E, fill_opacity=0.1)
            .shift(np.random.uniform(-7, 7, 3))
            for _ in range(8)
        ])
        
        self.add(background_circles)
        self.play(
            LaggedStart(*[FadeIn(circle) for circle in background_circles], lag_ratio=0.2),
            Write(title, run_time=2)
        )
        self.wait(0.5)
        
        # Educational content
                # 1. Setup Title and Layout
        title = Text("Query-Key-Value Attention", font_size=36, color=WHITE).to_edge(UP)
        self.play(Write(title), run_time=1)
        # 2. Define Vectors
        # Query Vector (RED) - The searcher
        q_start = LEFT * 5 + DOWN * 0.5
        q_vec = Arrow(start=q_start, end=q_start + [1, 1.5, 0], color=RED, buff=0)
        q_label = MathTex("Q", color=RED).next_to(q_vec, LEFT)
        # Key Vectors (GREEN) - The database keys to match against
        # K1: Perpendicular (Low score), K2: Aligned (High score), K3: Opposed (Low score)
        k_centers = [LEFT * 1, RIGHT * 1.5, RIGHT * 4]
        k_vecs = VGroup(
        Arrow(start=ORIGIN, end=[1, 0, 0], color=GREEN, buff=0).move_to(k_centers[0]),
        Arrow(start=ORIGIN, end=[1, 1.5, 0], color=GREEN, buff=0).move_to(k_centers[1]), # Aligned with Q
        Arrow(start=ORIGIN, end=[0.5, -1, 0], color=GREEN, buff=0).move_to(k_centers[2])
        )
        k_labels = VGroup(*[MathTex(f"K_{i+1}", color=GREEN).next_to(k, UP) for i, k in enumerate(k_vecs)])
        self.play(
        GrowArrow(q_vec), Write(q_label),
        LaggedStart(*[GrowArrow(k) for k in k_vecs], lag_ratio=0.2),
        Write(k_labels),
        run_time=2
        )
        # 3. The Scan (Dot Product)
        # Draw lines from Q to Ks to visualize comparison
        scan_lines = VGroup()
        for k in k_vecs:
            line = DashedLine(start=q_vec.get_end(), end=k.get_start(), color=YELLOW)
            scan_lines.add(line)
            dot_text = Text("Dot Product Alignment", font_size=24, color=YELLOW).next_to(q_vec, UP, buff=0.5)
            self.play(
            Create(scan_lines),
            FadeIn(dot_text),
            run_time=1.5
            )
            # 4. Attention Scores (Weights)
            # Visualize the result of the dot product as bars (Softmax)
            # Middle one is highest because K2 aligns with Q
            weights = [0.15, 0.75, 0.1]
            bars = VGroup()
        for i, w in enumerate(weights):
            bar = Rectangle(width=0.6, height=w*3, color=YELLOW, fill_opacity=0.8)
            bar.next_to(k_vecs[i], DOWN, buff=0.5)
            bars.add(bar)
            score_labels = VGroup(*[
            Text(f"{w:.2f}", font_size=16).next_to(b, DOWN, buff=0.1) for b, w in zip(bars, weights)
            ])
            self.play(
            FadeOut(scan_lines),
            FadeOut(dot_text),
            LaggedStart(*[GrowFromEdge(b, UP) for b in bars], lag_ratio=0.2),
            Write(score_labels),
            run_time=2
            )
            # 5. Value Vectors (BLUE)
            # These sit below the scores
            v_vecs = VGroup()
        for i, k_pos in enumerate(k_centers):
        # Arbitrary value vectors
            v = Arrow(start=ORIGIN, end=[0, 1, 0], color=BLUE, buff=0).next_to(bars[i], DOWN, buff=1.0)
            v_vecs.add(v)
            v_labels = VGroup(*[MathTex(f"V_{i+1}", color=BLUE).next_to(v, RIGHT) for i, v in enumerate(v_vecs)])
            v_text = Text("Values", font_size=24, color=BLUE).next_to(v_vecs, LEFT)
            self.play(
            FadeIn(v_vecs),
            Write(v_labels),
            Write(v_text),
            run_time=1.5
            )
            # 6. Weighted Aggregation
            # Scale Values by the Scores (Bars)
            weighted_vs = VGroup()
        for i, (v, w) in enumerate(zip(v_vecs, weights)):
        # Create a copy that is scaled by the weight
            new_v = v.copy()
            # Visual scaling logic: High weight = maintain size, Low weight = shrink & fade
            target_scale = 1.2 if w > 0.5 else 0.3
            target_opacity = 1.0 if w > 0.5 else 0.3
            new_v.generate_target()
            new_v.target.scale(target_scale)
            new_v.target.set_opacity(target_opacity)
            weighted_vs.add(new_v)
            scale_text = Text("Weighted Aggregation", font_size=24, color=PURPLE).to_edge(DOWN, buff=1)
            self.play(
            Transform(v_text, scale_text),
            *[MoveToTarget(wv) for wv in weighted_vs],
            FadeOut(bars), FadeOut(score_labels),
            run_time=2
            )
            # 7. Final Summation
            # Move all weighted vectors to a single point to form the output
            output_point = RIGHT * 5 + DOWN * 1
            output_vec = Arrow(start=ORIGIN, end=[0.5, 1.5, 0], color=PURPLE, buff=0, max_stroke_width_to_length_ratio=5).move_to(output_point)
            output_label = Text("Output", font_size=24, color=PURPLE).next_to(output_vec, DOWN)
            self.play(
            ReplacementTransform(weighted_vs, output_vec),
            FadeIn(output_label),
            run_time=2
            )
            self.wait(1)
            
            # Clean outro
            self.play(
                FadeOut(title),
                *[FadeOut(mob) for mob in self.mobjects if mob != title and mob not in background_circles]
            )
            self.wait(0.5)
