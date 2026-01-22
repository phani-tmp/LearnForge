
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Engaging intro
        title = Text("**Objective 1: Visualize Contextual Word", font_size=42, color=WHITE, weight=BOLD)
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

class AttentionMechanism(Scene):
    def construct(self):
        # Define colors
        QUERY_COLOR = YELLOW
        KEY_COLOR = BLUE
        HIGH_SCORE_COLOR = GREEN
        LOW_SCORE_COLOR = RED
        CONTEXT_COLOR = interpolate_color(QUERY_COLOR, HIGH_SCORE_COLOR, 0.5)

        # --- SCENE 1: Introduction ---
        title = Text("Objective 1: Visualize Contextual Word Weighting", font_size=36)
        self.play(FadeIn(title, shift=UP))
        self.wait(1)
        self.play(FadeOut(title, shift=DOWN))
        self.wait(0.2)

        # Create sentence from individual words
        sentence_parts = ["The", "animal", "didn't", "cross", "the", "street", "because", "it", "was", "too", "tired."]
        sentence = VGroup(*[Text(word, font_size=48) for word in sentence_parts])
        sentence.arrange(RIGHT, buff=0.25).to_edge(UP, buff=2.5)

        self.play(LaggedStart(*[FadeIn(word, shift=UP*0.5) for word in sentence], lag_ratio=0.1))
        self.wait(0.8)

        # --- SCENE 2: Identify Query and Keys ---
        query_word = sentence[7] # "it"
        key_words = VGroup(sentence[1], sentence[5]) # "animal", "street"
        other_words = VGroup(*[word for i, word in enumerate(sentence) if i not in [1, 5, 7]])

        query_label = Text("Query", font_size=32, color=QUERY_COLOR).next_to(query_word, DOWN, buff=0.6)
        keys_label = Text("Keys", font_size=32, color=KEY_COLOR).next_to(VGroup(sentence[1], sentence[5]), DOWN, buff=1.5)

        self.play(
            Indicate(query_word, color=QUERY_COLOR, scale_factor=1.2),
            query_word.animate.set_color(QUERY_COLOR),
            Write(query_label)
        )
        self.wait(0.2)
        self.play(
            LaggedStart(*[w.animate.set_color(KEY_COLOR) for w in key_words], lag_ratio=0.2),
            other_words.animate.set_opacity(0.5),
            Write(keys_label)
        )
        self.wait(0.8)

        # --- SCENE 3: Calculate Attention Scores ---
        animal_word = key_words[0]
        street_word = key_words[1]

        # Lines from Query to Keys
        line_to_animal = Line(query_word.get_bottom(), animal_word.get_bottom(), stroke_width=0, color=HIGH_SCORE_COLOR)
        line_to_street = Line(query_word.get_bottom(), street_word.get_bottom(), stroke_width=0, color=LOW_SCORE_COLOR)

        # Scores
        score_animal_val = 0.85
        score_street_val = 0.05
        score_animal_text = DecimalNumber(0, num_decimal_places=2, font_size=36, color=HIGH_SCORE_COLOR)
        score_street_text = DecimalNumber(0, num_decimal_places=2, font_size=36, color=LOW_SCORE_COLOR)

        score_animal_text.next_to(line_to_animal.get_center(), UP, buff=0.1)
        score_street_text.next_to(line_to_street.get_center(), DOWN, buff=0.1)

        scores_title = Text("Attention Scores", font_size=32).to_edge(DOWN)
        self.play(FadeIn(scores_title, shift=UP))

        # ValueTracker for smooth animation
        vt = ValueTracker(0)

        # Updaters for lines and scores
        line_to_animal.add_updater(
            lambda m: m.set_stroke(width=vt.get_value() * 8, opacity=vt.get_value())
        )
        line_to_street.add_updater(
            lambda m: m.set_stroke(width=vt.get_value() * 3, opacity=vt.get_value())
        )
        score_animal_text.add_updater(
            lambda d: d.set_value(score_animal_val * vt.get_value())
        )
        score_street_text.add_updater(
            lambda d: d.set_value(score_street_val * vt.get_value())
        )

        self.add(line_to_animal, line_to_street, score_animal_text, score_street_text)
        self.play(vt.animate.set_value(1), run_time=2)
        self.wait(0.8)

        # --- SCENE 4: Create Contextual Representation ---
        line_to_animal.clear_updaters()
        line_to_street.clear_updaters()
        score_animal_text.clear_updaters()
        score_street_text.clear_updaters()

        info_flow_label = Text("Information from most relevant word...", font_size=28).next_to(scores_title, UP, buff=0.5)
        self.play(Write(info_flow_label))

        info_dot = Dot(animal_word.get_center(), color=HIGH_SCORE_COLOR, radius=0.15)
        info_dot.set_sheen(0.5, DR)
        
        path = line_to_animal.copy().reverse_points()
        self.play(
            GrowFromCenter(info_dot),
            Flash(animal_word, color=HIGH_SCORE_COLOR, flash_radius=0.8)
        )
        self.play(MoveAlongPath(info_dot, path), run_time=1.5)

        new_query_representation = query_word.copy().set_color(CONTEXT_COLOR)
        context_label = Text("Contextualized 'it'", font_size=32, color=CONTEXT_COLOR)
        context_label.next_to(query_word, DOWN, buff=0.6)

        self.play(
            FadeOut(info_dot),
            Transform(query_word, new_query_representation),
            FadeTransform(query_label, context_label)
        )
        self.wait(1.5)

        # --- SCENE 5: Fade Out ---
        all_elements = VGroup(
            sentence, keys_label, context_label, line_to_animal, line_to_street,
            score_animal_text, score_street_text, scores_title, info_flow_label
        )
        self.play(FadeOut(all_elements, lag_ratio=0.1))
        self.wait(0.5)
```
        
        # Clean outro
        self.play(
            FadeOut(title),
            *[FadeOut(mob) for mob in self.mobjects if mob != title and mob not in background_circles]
        )
        self.wait(0.5)
