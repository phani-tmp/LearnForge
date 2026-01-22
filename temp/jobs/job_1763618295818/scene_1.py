
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Visualize the concept of Self-", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the text
        sentence_str = "The animal didn't cross the street because it was too tired"
        words = sentence_str.split()
        sentence = VGroup(*[Text(w, font_size=36) for w in words]).arrange(RIGHT, buff=0.15)
        sentence.to_edge(DOWN, buff=2)
        # Define indices
        idx_it = 7      # "it"
        idx_animal = 1  # "animal" (Antecedent)
        idx_street = 5  # "street" (Distractor)
        # 1. Display Sentence
        self.play(Write(sentence), run_time=1.5)
        self.wait(0.5)
        # 2. Focus on the query word "it"
        query_word = sentence[idx_it]
        query_box = SurroundingRectangle(query_word, color=YELLOW, buff=0.05)
        label = Text("Query: 'it'", font_size=24, color=YELLOW).next_to(query_box, UP)
        self.play(
            Create(query_box),
            FadeIn(label),
            query_word.animate.set_color(YELLOW),
            run_time=1
        )
        # 3. Visualize Attention Weights (Arcs)
        arcs = VGroup()
        # Weights: "animal" gets high attention, "street" gets medium, others low
        weights = [0.05] * len(words)
        weights[idx_animal] = 1.0  # High attention
        weights[idx_street] = 0.2  # Low/Medium attention
        for i, word in enumerate(sentence):
            if i == idx_it: continue
            weight = weights[i]
            # Calculate arc properties based on weight
            start = query_word.get_top()
            end = word.get_top()
            # Arc color and thickness based on attention score
            color = interpolate_color(GRAY, TEAL, weight) if weight > 0.1 else GREY_E
            thickness = 1 + (8 * weight)
            opacity = 0.3 + (0.7 * weight)
            arc = ArcBetweenPoints(start, end, angle=PI/2.5)
            arc.set_stroke(color=color, width=thickness, opacity=opacity)
            arcs.add(arc)
        self.play(LaggedStartMap(Create, arcs, lag_ratio=0.1), run_time=2)
        # 4. Resolve Context (Highlight the antecedent)
        antecedent = sentence[idx_animal]
        match_line = Line(query_word.get_bottom(), antecedent.get_bottom(), path_arc=-PI/2)
        match_line.set_color(TEAL)
        self.play(
            antecedent.animate.set_color(TEAL).scale(1.2),
            arcs[idx_animal].animate.set_color(TEAL), # Highlight the specific arc
            FadeOut(label),
            run_time=1.5
        )
        final_text = Text("Context Resolved: it = animal", font_size=32, color=TEAL)
        final_text.to_edge(UP, buff=2)
        self.play(Write(final_text), run_time=1)
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
