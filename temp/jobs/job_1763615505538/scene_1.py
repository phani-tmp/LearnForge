
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        
        
        # Main Content
        # Create the sentence as individual word objects for manipulation
                text_content = ["The", "animal", "didn't", "cross", "the", "street", "because", "it", "was", "too", "tired."]
                sentence = VGroup(*[Text(word, font_size=32) for word in text_content])
                sentence.arrange(RIGHT, buff=0.12)
                sentence.move_to(ORIGIN).shift(UP * 0.5)
                # Identify key words by index
                # 1: animal, 5: street, 7: it, 10: tired
                w_animal = sentence[1]
                w_street = sentence[5]
                w_it = sentence[7]
                w_tired = sentence[10]
                # 1. Display the sentence
                self.play(Write(sentence), run_time=1.5)
                # 2. Highlight the ambiguous pronoun "it" (The Query)
                focus_box = SurroundingRectangle(w_it, color=YELLOW, buff=0.05)
                self.play(Create(focus_box), run_time=0.5)
                # 3. Highlight the context clue "tired" (The Key)
                self.play(
                    w_tired.animate.set_color(BLUE).set_weight(BOLD),
                    run_time=0.5
                )
                # 4. Draw Attention Arcs
                # Strong connection: it -> animal (because animals get tired)
                arrow_strong = CurvedArrow(
                    w_it.get_bottom() + DOWN*0.1, 
                    w_animal.get_bottom() + DOWN*0.1, 
                    angle=-PI/3, 
                    color=GREEN
                ).set_stroke(width=6)
                # Weak connection: it -> street (streets don't get tired)
                arrow_weak = CurvedArrow(
                    w_it.get_bottom() + DOWN*0.1, 
                    w_street.get_bottom() + DOWN*0.1, 
                    angle=-PI/4, 
                    color=GRAY
                ).set_stroke(width=2, opacity=0.3)
                # Labels representing attention scores
                score_strong = Text("High Attention", font_size=20, color=GREEN).next_to(arrow_strong, DOWN)
                score_weak = Text("Low", font_size=16, color=GRAY).next_to(arrow_weak, DOWN, buff=0).shift(UP*0.2 + RIGHT*0.2)
                self.play(
                    Create(arrow_strong),
                    Create(arrow_weak),
                    run_time=1.5
                )
                self.play(FadeIn(score_strong), FadeIn(score_weak), run_time=0.5)
                # 5. Resolve Ambiguity
                self.play(
                    w_animal.animate.set_color(GREEN).scale(1.2), # Target resolved
                    w_street.animate.set_opacity(0.3),            # Irrelevant option faded
                    run_time=1
                )
                self.wait(2)
        
        
