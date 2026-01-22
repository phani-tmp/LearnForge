
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Engaging intro
        title = Text("**Objective 1: Visualize Query-Key Simil", font_size=42, color=WHITE, weight=BOLD)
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

# Define a professional color palette
BLUE_A = "#33A1C9"
BLUE_B = "#0077BE"
YELLOW_A = "#FFD700"
RED_A = "#CD5C5C"
WHITE_A = "#F0F0F0"

class QueryKeySimilarity(Scene):
    def construct(self):
        # 1. Setup Scene: Title and Sentence
        title = Text("Objective 1: Query-Key Similarity Scoring", font_size=36, color=WHITE_A).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(0.2)

        sentence_parts = ["The", "animal", "didn't", "cross", "the", "street", "because", "it", "was", "too", "tired"]
        sentence_scores = [0.12, 0.85, 0.08, 0.15, 0.11, 0.45, 0.21, 0.60, 0.19, 0.25, 0.92]
        
        sentence = VGroup(*[Text(word, font_size=32) for word in sentence_parts]).arrange(RIGHT, buff=0.35)
        sentence.move_to(ORIGIN)

        self.play(FadeOut(title), LaggedStart(*[FadeIn(word, shift=UP*0.5) for word in sentence], lag_ratio=0.1, run_time=1.5))
        self.wait(0.2)

        # 2. Identify Query and Keys
        query_word = sentence[7] # "it"
        query_word_box = SurroundingRectangle(query_word, color=BLUE_A, buff=0.1)
        query_label_text = Text("Query (Q)", font_size=24, color=BLUE_A).next_to(query_word_box, DOWN, buff=0.2)
        
        self.play(Create(query_word_box), Write(query_label_text), run_time=0.7)
        self.wait(0.2)

        # Generate Query shape
        query_shape = Star(n=5, outer_radius=0.3, inner_radius=0.15, color=BLUE_A, fill_opacity=1).move_to(query_word.get_center())
        self.play(FadeTransform(query_word_box.copy(), query_shape), run_time=0.8)
        
        # Generate Key shapes
        key_shapes = VGroup()
        for word in sentence:
            key_shape = Circle(radius=0.2, color=RED_A, fill_opacity=1).move_to(word.get_center())
            key_shapes.add(key_shape)
        
        keys_label_text = Text("Keys (K)", font_size=24, color=RED_A).next_to(sentence, UP, buff=1.0)
        self.play(Write(keys_label_text), run_time=0.5)
        self.play(LaggedStart(*[GrowFromCenter(k) for k in key_shapes], lag_ratio=0.1, run_time=1.0))
        self.wait(0.2)

        # 3. Animate the Scoring Process
        scores_group = VGroup()
        dot_product_label = Text("dot(Q, K)", font_size=20, color=YELLOW_A)
        original_query_pos = query_shape.get_center()

        for i, (word, key_shape, score_val) in enumerate(zip(sentence, key_shapes, sentence_scores)):
            target_pos = key_shape.get_center()
            
            # Move Query to Key
            self.play(query_shape.animate.move_to(target_pos), run_time=0.25)
            
            # Flash, show dot product label, and then the score
            flash_anim = Flash(key_shape, color=YELLOW_A, flash_radius=0.5, line_length=0.2)
            dot_product_label.move_to(key_shape.get_center() + DOWN * 0.5)
            score_text = DecimalNumber(score_val, num_decimal_places=2, font_size=28).next_to(word, UP, buff=0.5)
            
            self.play(
                AnimationGroup(
                    flash_anim,
                    FadeIn(dot_product_label, scale=0.5),
                    lag_ratio=0.5
                ),
                run_time=0.25
            )
            self.play(
                ReplacementTransform(dot_product_label, score_text),
                run_time=0.2
            )
            scores_group.add(score_text)

        # Return Query shape to its origin
        self.play(query_shape.animate.move_to(original_query_pos), run_time=0.4)
        self.wait(0.3)

        # 4. Highlight Relevant Scores
        relevance_label = Text("Higher scores indicate greater relevance", font_size=32, color=YELLOW_A)
        relevance_label.to_edge(DOWN)
        self.play(Write(relevance_label), run_time=0.8)

        highlight_indices = [1, 10] # "animal" and "tired"
        
        highlight_anims = []
        for i in highlight_indices:
            highlight_anims.append(
                scores_group[i].animate.scale(1.5).set_color(YELLOW_A)
            )
            highlight_anims.append(
                Indicate(sentence[i], color=YELLOW_A, scale_factor=1.1)
            )
        self.play(AnimationGroup(*highlight_anims, lag_ratio=0.2, run_time=1.2))
        self.wait(1.5)

        # 5. Fade Out
        all_elements = VGroup(
            sentence, query_word_box, query_label_text, query_shape, 
            keys_label_text, key_shapes, scores_group, relevance_label
        )
        self.play(FadeOut(all_elements, run_time=0.8))
        self.wait(0.5)
```
        
        # Clean outro
        self.play(
            FadeOut(title),
            *[FadeOut(mob) for mob in self.mobjects if mob != title and mob not in background_circles]
        )
        self.wait(0.5)
