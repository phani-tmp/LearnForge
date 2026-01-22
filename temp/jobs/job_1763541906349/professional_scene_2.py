
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Engaging intro
        title = Text("**Objective 2: Illustrate Softmax Normal", font_size=42, color=WHITE, weight=BOLD)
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
        ```python
from manim import *
import numpy as np

class SoftmaxNormalization(Scene):
    def construct(self):
        # 0. Configuration
        self.camera.background_color = "#1E1E1E" # A dark, professional background
        raw_scores = np.array([2.7, 1.5, 0.8, 3.2])
        softmax_weights = np.exp(raw_scores) / np.sum(np.exp(raw_scores))

        # 1. Display Title and Initial Raw Scores
        title = Text("Objective 2: Softmax Normalization", font_size=36).to_edge(UP)
        subtitle = Text("Raw Scores (z)", font_size=28, color=YELLOW).next_to(title, DOWN, buff=0.5)
        
        score_labels = VGroup(*[
            Text(f"z{i+1}", font_size=24) for i in range(len(raw_scores))
        ])
        score_values = VGroup(*[
            DecimalNumber(score, num_decimal_places=2, font_size=36, color=WHITE) for score in raw_scores
        ])
        
        initial_scores_group = VGroup()
        for i in range(len(raw_scores)):
            g = VGroup(score_values[i], score_labels[i]).arrange(DOWN, buff=0.2)
            initial_scores_group.add(g)
            
        initial_scores_group.arrange(RIGHT, buff=1.5).next_to(subtitle, DOWN, buff=0.7)
        original_positions = [g.get_center() for g in initial_scores_group]

        self.play(FadeIn(title), FadeIn(subtitle), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(g, shift=DOWN) for g in initial_scores_group], lag_ratio=0.2), run_time=1.5)
        self.wait(0.5)

        # 2. Gather scores into a central 'Softmax' block
        softmax_box = RoundedRectangle(height=3, width=4, corner_radius=0.2, color=BLUE)
        softmax_text = Text("Softmax", font_size=32).move_to(softmax_box.get_center())
        softmax_block = VGroup(softmax_box, softmax_text)

        self.play(
            FadeOut(subtitle, shift=UP),
            AnimationGroup(*[g.animate.move_to(softmax_block.get_center()) for g in initial_scores_group]),
            run_time=1.5
        )
        self.play(FadeIn(softmax_block, scale=0.5), FadeOut(initial_scores_group, scale=1.5))
        self.wait(0.5)

        # 3. Animate the process inside the Softmax block
        self.play(FadeOut(softmax_text))
        
        # Flash an exponential curve graph
        axes = Axes(
            x_range=[-2, 3, 1], y_range=[0, 10, 2],
            axis_config={"color": BLUE, "include_tip": False},
            x_length=2.5, y_length=2.5,
        ).move_to(softmax_box.get_center())
        exp_graph = axes.plot(lambda x: np.exp(x), color=YELLOW)

        self.play(Create(axes), Create(exp_graph), run_time=1)
        self.play(FadeOut(axes), FadeOut(exp_graph), run_time=0.5)
        
        # Display the softmax formula
        formula = MathTex(r"\alpha_i = \frac{e^{z_i}}{\sum_{j} e^{z_j}}", font_size=48).move_to(softmax_box.get_center())
        self.play(Write(formula))
        self.wait(1.2)
        self.play(FadeOut(formula))

        # 4. Emerge and distribute the resulting attention weights
        weights_subtitle = Text("Attention Weights (α)", font_size=28, color=GREEN).move_to(subtitle.get_center())
        
        weight_values = VGroup(*[
            DecimalNumber(weight, num_decimal_places=2, font_size=36, color=WHITE) for weight in softmax_weights
        ])
        weight_values.move_to(softmax_box.get_center())

        self.play(
            FadeTransform(softmax_box, weights_subtitle),
            LaggedStart(*[FadeIn(val, scale=0.5) for val in weight_values], lag_ratio=0.2)
        )
        self.wait(0.5)

        self.play(
            LaggedStart(*[
                weight_values[i].animate.move_to(original_positions[i] + UP * 0.2)
                for i in range(len(softmax_weights))
            ], lag_ratio=0.2),
            run_time=1.5
        )
        self.wait(0.5)

        # 5. Transform the numerical weights into a bar chart for intuitive visualization
        bar_chart_group = VGroup()
        max_weight = np.max(softmax_weights)
        
        transform_animations = []
        for i in range(len(softmax_weights)):
            bar_height = 2.5 * (softmax_weights[i] / max_weight)
            bar = Rectangle(
                width=0.8, height=bar_height,
                fill_color=interpolate_color(RED, GREEN, softmax_weights[i] / max_weight),
                fill_opacity=0.8, stroke_width=0
            )
            bar.next_to(score_labels[i], UP, buff=0.2)
            
            new_val_pos = bar.get_top() + UP * 0.3
            transform_animations.append(ReplacementTransform(weight_values[i].copy(), bar))
            transform_animations.append(weight_values[i].animate.move_to(new_val_pos).scale(0.8))
            bar_chart_group.add(VGroup(bar, score_labels[i], weight_values[i]))

        self.play(AnimationGroup(*transform_animations, lag_ratio=0.15), run_time=1.5)
        self.wait(0.5)

        # 6. Animate the sum of weights to 1.0 using ValueTracker
        sum_tracker = ValueTracker(0)
        sum_text_val = DecimalNumber(
            sum_tracker.get_value(), num_decimal_places=2, font_size=36, color=YELLOW
        )
        sum_label = Text("Sum = ", font_size=36, color=YELLOW)
        sum_group = VGroup(sum_label, sum_text_val).arrange(RIGHT).next_to(bar_chart_group, DOWN, buff=0.8)
        sum_text_val.add_updater(lambda d: d.set_value(sum_tracker.get_value()))

        self.play(FadeIn(sum_group, shift=UP))
        self.play(sum_tracker.animate.set_value(1.0), run_time=1.5, rate_func=linear)
        self.wait(1)

        # 7. Final fade out of all elements
        self.play(
            FadeOut(title), FadeOut(weights_subtitle),
            FadeOut(bar_chart_group), FadeOut(sum_group),
            run_time=1.0
        )
        self.wait(0.5)
```
        
        # Clean outro
        self.play(
            FadeOut(title),
            *[FadeOut(mob) for mob in self.mobjects if mob != title and mob not in background_circles]
        )
        self.wait(0.5)
